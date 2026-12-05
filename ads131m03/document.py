import os
import sys
from pathlib import Path
from io import BytesIO
import logging
from typing import Optional

from docling.datamodel.base_models import DocumentStream, InputFormat
from docling.document_converter import DocumentConverter, PdfFormatOption
from docling.datamodel.pipeline_options_vlm_model import ApiVlmOptions, ResponseFormat
from docling.datamodel.pipeline_options import VlmPipelineOptions, ThreadedPdfPipelineOptions
from docling.datamodel.accelerator_options import AcceleratorDevice, AcceleratorOptions
from docling.pipeline.vlm_pipeline import VlmPipeline


def openai_compatible_vlm_options(
    model: str,
    prompt: str,
    format: ResponseFormat,
    hostname_and_port,
    temperature: float = 0.7,
    max_tokens: int = 4096,
    api_key: str = "",
    skip_special_tokens=False,
):
    headers = {}
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"

    options = ApiVlmOptions(
        url=f"http://{hostname_and_port}/chat/completions",  # LM studio defaults to port 1234, VLLM to 8000
        params=dict(
            model=model,
            max_tokens=max_tokens,
            skip_special_tokens=skip_special_tokens,  # needed for VLLM
        ),
        headers=headers,
        prompt=prompt,
        timeout=180,
        scale=2.0,
        temperature=temperature,
        response_format=format,
    )
    return options

def ollama_vlm_options(model: str, prompt: str):
    options = ApiVlmOptions(
        url="http://100.118.90.67:11434/v1/chat/completions",  # the default Ollama endpoint
        params=dict(
            model=model,
        ),
        prompt=prompt,
        timeout=180,
        scale=1.0,
        response_format=ResponseFormat.MARKDOWN,
    )
    return options

print("HERE0")

pipeline_options = openai_compatible_vlm_options(
    model="ibm-granite/granite-docling-258M",
                    prompt="Convert this page to docling.",
    format=ResponseFormat.MARKDOWN,
    hostname_and_port="localhost:8080",
    api_key=os.getenv("OPENAI_API_KEY", ""),
)

print("HERE")

# vlm_options = ApiVlmOptions(
#     url="http://localhost:8080/v1/chat/completions",
#     headers={"Authorization": "Bearer <YOUR_OPENROUTER_API_KEY>"},
#     params={"model": "ibm-granite/granite-docling-258M"},
#     prompt="Convert this page to docling.",
#     timeout=60,
#     # scale=1.0,
# )
# pipeline_options = VlmPipelineOptions(
#     enable_remote_services=True,
#     vlm_options=vlm_options,
# )

# OpenAI-compatible VLM configuration
def create_openai_vlm_options():
    return VlmPipelineOptions(
        enable_remote_services=True,
        vlm_options={
            # OpenAI API endpoint
            "url": "http://localhost:8080/v1/chat/completions",
            
            # Authentication headers for OpenAI
            "headers": {
                "Authorization": f"Bearer {os.getenv('OPENAI_API_KEY', 'your-api-key-here')}",
                "Content-Type": "application/json"
            },
            
            # OpenAI-compatible parameters
            "params": {
                "model": "ibm-granite/granite-docling-258M",  # or gpt-4o, gpt-4-turbo
                "max_tokens": 4096,
                "temperature": 0.1,  # Low temperature for consistent extraction
                "top_p": 1.0,
            },
            
            # Performance settings
            "concurrency": 4,  # Reduced for API rate limits
            "timeout": 180,    # Longer timeout for vision models
            
            # Custom prompt for document conversion
        "prompt": "Convert this page to docling.",
        }
    )

# Alternative: Local OpenAI-compatible server (like Ollama, LM Studio, etc.)
def create_local_openai_vlm_options(base_url="http://localhost:11434/v1", model="llava"):
    return VlmPipelineOptions(
        enable_remote_services=True,
        vlm_options={
            "url": f"{base_url}/chat/completions",
            "headers": {
                "Content-Type": "application/json",
                # No auth needed for local servers usually
            },
            "params": {
                "model": model,  # llava, bakllava, moondream, etc.
                "max_tokens": 4096,
                "temperature": 0.1,
            },
            "concurrency": 2,  # Lower for local processing
            "timeout": 180,    # Longer for local inference
        "prompt": "Convert this page to docling.",
        }
    )

def validate_pdf(pdf_path):
    """Basic PDF validation"""
    try:
        with open(pdf_path, 'rb') as f:
            header = f.read(8)
            if not header.startswith(b'%PDF-'):
                return False, "Not a valid PDF file (missing PDF header)"
            
            # Check if file ends properly
            f.seek(-10, 2)  # Go to end of file
            footer = f.read()
            if b'%%EOF' not in footer:
                return False, "PDF file may be truncated (missing EOF marker)"
                
        return True, "PDF appears valid"
    except Exception as e:
        return False, f"Error validating PDF: {str(e)}"

def process_single_pdf(pdf_path, output_dir="output"):
    """Process a single PDF file with Docling"""
    try:
        print(f"Processing: {pdf_path}")
        
        # Check if PDF file is readable first
        if not os.path.exists(pdf_path):
            raise Exception(f"File does not exist: {pdf_path}")
        
        file_size = os.path.getsize(pdf_path)
        if file_size == 0:
            raise Exception(f"File is empty: {pdf_path}")
        
        print(f"  File size: {file_size:,} bytes")
        
        # Validate PDF before processing
        is_valid, validation_msg = validate_pdf(pdf_path)
        print(f"  PDF validation: {validation_msg}")
        
        if not is_valid:
            raise Exception(f"PDF validation failed: {validation_msg}")
        
        # Configure accelerator options like document.py
        accelerator_options = AcceleratorOptions(
            device=AcceleratorDevice.AUTO,  # Use AUTO like document.py
        )

        # Use standard pipeline options like document.py (no VLM complexity)        
        pipeline_options = ThreadedPdfPipelineOptions(
            ocr_batch_size=128,  # default 4
            layout_batch_size=128,  # default 4
            table_batch_size=8,  # currently not using GPU batching
        )
        
        print("  Using standard OCR processing like document.py...")
        
        with open(pdf_path, mode='rb') as file:
            print(f"  Opened file successfully.")
            
            # Use the same method as document.py
            buf = BytesIO(file.read())  # Read the file content first
            source = DocumentStream(name=str(pdf_path), stream=buf)
            print("  Created DocumentStream successfully.")
            
            converter = DocumentConverter()
            print("  Created DocumentConverter successfully.")
            
            result = converter.convert(source).document
            print("  Converted document successfully.")
        
        # Create output filename
        pdf_name = Path(pdf_path).stem
        output_file = Path(output_dir) / f"{pdf_name}.md"
        
        # Ensure output directory exists
        output_file.parent.mkdir(parents=True, exist_ok=True)
        
        # Write markdown to file
        with open(output_file, 'w', encoding='utf-8') as f:
            # Use the same approach as document.py
            f.write(result.export_to_markdown())
        
        print(f"  ✓ Saved markdown to: {output_file}")
        return True
            
    except Exception as e:
        print(f"  ✗ Error processing {pdf_path}: {str(e)}")
        return False

def get_section_priority(filename: str) -> int:
    """Determine processing priority based on implementation importance.
    Lower numbers = higher priority (processed first)
    """
    filename_lower = filename.lower()
    
    # Priority 1: Essential I/O and Communication (GPIO, UART)
    if any(term in filename_lower for term in ['gpio', 'pin', 'pinmux', 'uart']):
        return 1
    
    # Priority 2: Timing and Clock Management (Critical foundation)
    if any(term in filename_lower for term in ['timer', 'clock', 'prcm', 'pwm', 'rtc']):
        return 2
    
    # Priority 3: Core System (Power, Memory, Interrupts)
    if any(term in filename_lower for term in ['power', 'pmu', 'memory', 'emif', 'ddr', 'interrupt', 'intc']):
        return 3
    
    # Priority 4: Common Communication Protocols
    if any(term in filename_lower for term in ['spi', 'i2c', 'can', 'mcasp', 'adc']):
        return 4
    
    # Priority 5: Advanced Connectivity
    if any(term in filename_lower for term in ['usb', 'ethernet', 'mii', 'rmii', 'mdio']):
        return 5
    
    # Priority 6: Debug and Development Tools
    if any(term in filename_lower for term in ['debug', 'jtag', 'trace', 'emulation']):
        return 6
    
    # Priority 7: DMA and Advanced Features
    if any(term in filename_lower for term in ['dma', 'edma', 'crypto', 'pru', 'icss']):
        return 7
    
    # Priority 8: Displays and Graphics
    if any(term in filename_lower for term in ['lcd', 'display', 'video', 'graphics', 'serial']):
        return 8
    
    # Priority 9: Overview and Specifications (useful but not implementation-critical)
    if any(term in filename_lower for term in ['overview', 'specification', 'chapter_1', 'chapter_2', 'chapter_3']):
        return 9
    
    # Priority 10: Everything else
    return 10

def process_pdf_directory(input_dir, output_dir="markdown_output", prioritize=True):
    """Process all PDF files in a directory, optionally by implementation priority"""
    input_path = Path(input_dir)
    
    if not input_path.exists():
        print(f"Error: Directory '{input_dir}' does not exist")
        return
    
    if not input_path.is_dir():
        print(f"Error: '{input_dir}' is not a directory")
        return
    
    # Find all PDF files
    pdf_files = list(input_path.glob("*.pdf"))
    
    if not pdf_files:
        print(f"No PDF files found in '{input_dir}'")
        return
    
    if prioritize:
        # Sort by implementation importance
        pdf_files.sort(key=lambda f: (get_section_priority(f.name), f.name))
        print(f"Found {len(pdf_files)} PDF files - processing by implementation priority")
        
        # Show priority groupings
        priority_groups = {}
        for pdf_file in pdf_files:
            priority = get_section_priority(pdf_file.name)
            if priority not in priority_groups:
                priority_groups[priority] = []
            priority_groups[priority].append(pdf_file.name)
        
        print("\nProcessing order by priority:")
        priority_names = {
            1: "Essential I/O & Communication",
            2: "Timing & Clock Management", 
            3: "Core System Functions",
            4: "Communication Protocols",
            5: "Advanced Connectivity",
            6: "Debug & Development",
            7: "DMA & Advanced Features",
            8: "Display & Graphics",
            9: "Overview & Specifications",
            10: "Other Sections"
        }
        
        for priority in sorted(priority_groups.keys()):
            print(f"  Priority {priority} ({priority_names.get(priority, 'Other')}): {len(priority_groups[priority])} files")
            for filename in priority_groups[priority][:3]:  # Show first 3
                print(f"    - {filename}")
            if len(priority_groups[priority]) > 3:
                print(f"    ... and {len(priority_groups[priority]) - 3} more")
    else:
        print(f"Found {len(pdf_files)} PDF files - processing in alphabetical order")
    
    print(f"Output will be saved to '{output_dir}/'")
    print()
    
    successful = 0
    failed = 0
    
    for i, pdf_file in enumerate(pdf_files, 1):
        priority = get_section_priority(pdf_file.name) if prioritize else 0
        print(f"[{i}/{len(pdf_files)}] Priority {priority}: {pdf_file.name}")
        
        if process_single_pdf(pdf_file, output_dir):
            successful += 1
        else:
            failed += 1
        print()
    
    print("Summary:")
    print(f"  Successfully processed: {successful} files")
    print(f"  Failed: {failed} files")
    print(f"  Output directory: {output_dir}/")

def main():
    """Main function to handle command line arguments"""
    if len(sys.argv) < 2:
        print("Usage: python document2.py <input_directory> [output_directory] [--no-priority]")
        print("Examples:")
        print("  python document2.py sections/ markdown_output")
        print("  python document2.py sections/ markdown_output --no-priority")
        print("")
        print("Default behavior: Process sections by implementation priority")
        print("--no-priority: Process sections in alphabetical order")
        sys.exit(1)
    
    input_directory = sys.argv[1]
    output_directory = sys.argv[2] if len(sys.argv) > 2 and not sys.argv[2].startswith('--') else "markdown_output"
    
    # Check for priority flag
    prioritize = '--no-priority' not in sys.argv
    
    print("AM335x Documentation Processor with Priority Ordering")
    print("=====================================================")
    if prioritize:
        print("Processing sections by implementation importance...")
    else:
        print("Processing sections in alphabetical order...")
    print()
    
    process_pdf_directory(input_directory, output_directory, prioritize)

if __name__ == "__main__":
    main()