"""
document.py — PDF to Markdown converter using Docling.

Designed for use by AI agents and humans alike:
  - Structured JSON output (--json) for machine-readable results
  - Accepts a single PDF file or a directory of PDFs
  - All configuration via CLI arguments or environment variables
  - No side effects on import; safe to use as a module
  - Clean exit codes: 0 = all succeeded, 1 = partial failure, 2 = all failed / bad args
  - Dry-run mode (--dry-run) to preview processing order without converting

Usage examples:
  python document.py file.pdf
  python document.py sections/ --output-dir out/ --json
  python document.py sections/ --output-dir out/ --no-priority --quiet
  python document.py file.pdf --endpoint localhost:8080 --model ibm-granite/granite-docling-258M
"""

import argparse
import json
import logging
import os
import sys
from io import BytesIO
from pathlib import Path
from typing import Optional

# ---------------------------------------------------------------------------
# Optional heavy imports — fail with a clear message if Docling is missing
# ---------------------------------------------------------------------------
try:
    from docling.datamodel.base_models import DocumentStream, InputFormat
    from docling.datamodel.pipeline_options import ThreadedPdfPipelineOptions
    from docling.datamodel.accelerator_options import AcceleratorDevice, AcceleratorOptions
    from docling.document_converter import DocumentConverter, PdfFormatOption
    from docling.datamodel.pipeline_options_vlm_model import ApiVlmOptions, ResponseFormat
    from docling.datamodel.pipeline_options import VlmPipelineOptions
    from docling.pipeline.vlm_pipeline import VlmPipeline
    DOCLING_AVAILABLE = True
except ImportError as _docling_import_error:
    DOCLING_AVAILABLE = False
    _docling_import_error_msg = str(_docling_import_error)

try:
    from docling.transforms.translator import DocTranslator, TranslationOptions
    DOCLING_TRANSLATE_AVAILABLE = True
except ImportError:
    DOCLING_TRANSLATE_AVAILABLE = False

log = logging.getLogger(__name__)


# ---------------------------------------------------------------------------
# VLM / pipeline configuration helpers
# ---------------------------------------------------------------------------

def build_vlm_options(
    endpoint: str,
    model: str,
    api_key: str = "",
    temperature: float = 0.7,
    max_tokens: int = 4096,
) -> "ApiVlmOptions":
    """Return ApiVlmOptions for an OpenAI-compatible endpoint."""
    headers = {}
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"

    return ApiVlmOptions(
        url=f"http://{endpoint}/v1/chat/completions",
        params=dict(
            model=model,
            max_tokens=max_tokens,
        ),
        headers=headers,
        prompt="Convert this page to docling.",
        timeout=180,
        scale=2.0,
        temperature=temperature,
        response_format=ResponseFormat.MARKDOWN,
    )


def build_pipeline_options(
    endpoint: Optional[str] = None,
    model: Optional[str] = None,
    api_key: str = "",
) -> "ThreadedPdfPipelineOptions | VlmPipelineOptions":
    """
    Return pipeline options.
    If --endpoint and --model are provided, use VLM pipeline.
    Otherwise fall back to the standard OCR pipeline.
    """
    if endpoint and model:
        vlm_opts = build_vlm_options(endpoint, model, api_key)
        return VlmPipelineOptions(
            enable_remote_services=True,
            vlm_options=vlm_opts,
        )

    return ThreadedPdfPipelineOptions(
        ocr_batch_size=128,
        layout_batch_size=128,
        table_batch_size=8,
    )


# ---------------------------------------------------------------------------
# Translation helpers
# ---------------------------------------------------------------------------

def translate_document(doc, target_lang: str):
    """
    Translate a Docling document to *target_lang* using Docling's DocTranslator.
    Returns the translated document, or raises if translation is unavailable.
    """
    if not DOCLING_TRANSLATE_AVAILABLE:
        raise RuntimeError(
            "Docling translation not available. "
            "Install with: pip install 'docling[translate]'"
        )
    translator = DocTranslator(
        options=TranslationOptions(to_language=target_lang)
    )
    return translator.translate(doc)


# ---------------------------------------------------------------------------
# PDF validation
# ---------------------------------------------------------------------------

def validate_pdf(pdf_path: Path) -> tuple[bool, str]:
    """Lightweight structural check — does not parse the full document."""
    try:
        with open(pdf_path, "rb") as f:
            header = f.read(8)
            if not header.startswith(b"%PDF-"):
                return False, "missing PDF header"
            f.seek(-10, 2)
            if b"%%EOF" not in f.read():
                return False, "missing EOF marker (file may be truncated)"
        return True, "ok"
    except OSError as exc:
        return False, str(exc)


# ---------------------------------------------------------------------------
# Priority ordering (content-independent heuristic on filename)
# ---------------------------------------------------------------------------

_PRIORITY_MAP: list[tuple[int, list[str], str]] = [
    (1, ["gpio", "pin", "pinmux", "uart"],                         "Essential I/O & Communication"),
    (2, ["timer", "clock", "prcm", "pwm", "rtc"],                  "Timing & Clock Management"),
    (3, ["power", "pmu", "memory", "emif", "ddr", "interrupt"],    "Core System Functions"),
    (4, ["spi", "i2c", "can", "mcasp", "adc"],                     "Communication Protocols"),
    (5, ["usb", "ethernet", "mii", "rmii", "mdio"],                "Advanced Connectivity"),
    (6, ["debug", "jtag", "trace", "emulation"],                   "Debug & Development"),
    (7, ["dma", "edma", "crypto", "pru", "icss"],                  "DMA & Advanced Features"),
    (8, ["lcd", "display", "video", "graphics"],                   "Display & Graphics"),
    (9, ["overview", "specification", "chapter_1", "chapter_2"],   "Overview & Specifications"),
]


def get_section_priority(filename: str) -> tuple[int, str]:
    """Return (priority_number, category_name) for a filename."""
    name = filename.lower()
    for priority, keywords, label in _PRIORITY_MAP:
        if any(kw in name for kw in keywords):
            return priority, label
    return 10, "Other"


# ---------------------------------------------------------------------------
# Core conversion logic
# ---------------------------------------------------------------------------

def convert_pdf(
    pdf_path: Path,
    output_dir: Path,
    pipeline_opts=None,
    dry_run: bool = False,
    translate_to: Optional[str] = None,
) -> dict:
    """
    Convert a single PDF to Markdown, with optional translation.

    Returns a result dict:
      {
        "file": str,          # absolute path of the input PDF
        "output": str | null, # absolute path of the written .md file, or null
        "success": bool,
        "error": str | null,
        "dry_run": bool,
        "translated": bool,   # True if translation was applied
      }
    """
    result = {
        "file": str(pdf_path.resolve()),
        "output": None,
        "success": False,
        "error": None,
        "dry_run": dry_run,
        "translated": False,
    }

    # --- existence / size checks ---
    if not pdf_path.exists():
        result["error"] = "file does not exist"
        return result
    if pdf_path.stat().st_size == 0:
        result["error"] = "file is empty"
        return result

    valid, msg = validate_pdf(pdf_path)
    if not valid:
        result["error"] = f"PDF validation failed: {msg}"
        return result

    output_path = output_dir / f"{pdf_path.stem}.md"
    result["output"] = str(output_path.resolve())

    if dry_run:
        result["success"] = True
        return result

    if not DOCLING_AVAILABLE:
        result["error"] = f"Docling not installed: {_docling_import_error_msg}"
        return result

    try:
        output_dir.mkdir(parents=True, exist_ok=True)

        converter_kwargs = {}
        if pipeline_opts is not None:
            if isinstance(pipeline_opts, VlmPipelineOptions):
                converter_kwargs["format_options"] = {
                    InputFormat.PDF: PdfFormatOption(
                        pipeline_cls=VlmPipeline,
                        pipeline_options=pipeline_opts,
                    )
                }
            else:
                converter_kwargs["format_options"] = {
                    InputFormat.PDF: PdfFormatOption(pipeline_options=pipeline_opts)
                }

        with open(pdf_path, "rb") as fh:
            buf = BytesIO(fh.read())

        source = DocumentStream(name=str(pdf_path), stream=buf)
        converter = DocumentConverter(**converter_kwargs)
        doc = converter.convert(source).document

        if translate_to:
            doc = translate_document(doc, translate_to)
            result["translated"] = True

        output_path.write_text(doc.export_to_markdown(), encoding="utf-8")
        result["success"] = True

    except Exception as exc:  # noqa: BLE001
        result["error"] = str(exc)

    return result


# ---------------------------------------------------------------------------
# Directory processing
# ---------------------------------------------------------------------------

def collect_pdfs(input_dir: Path, prioritize: bool) -> list[Path]:
    """Return PDF files in *input_dir*, optionally sorted by section priority."""
    pdfs = sorted(input_dir.glob("*.pdf"), key=lambda p: p.name)
    if prioritize:
        pdfs.sort(key=lambda p: (get_section_priority(p.name)[0], p.name))
    return pdfs


def process_directory(
    input_dir: Path,
    output_dir: Path,
    pipeline_opts=None,
    prioritize: bool = True,
    dry_run: bool = False,
    quiet: bool = False,
    as_json: bool = False,
    translate_to: Optional[str] = None,
) -> list[dict]:
    """Process every PDF in *input_dir*. Returns a list of per-file result dicts."""
    if not input_dir.is_dir():
        _emit_error(f"Not a directory: {input_dir}", as_json)
        sys.exit(2)

    pdfs = collect_pdfs(input_dir, prioritize)

    if not pdfs:
        _emit_error(f"No PDF files found in: {input_dir}", as_json)
        sys.exit(2)

    if not quiet and not as_json:
        print(f"Found {len(pdfs)} PDF(s) in '{input_dir}'")
        print(f"Output directory: '{output_dir}'")
        if prioritize:
            print("Processing order: by implementation priority")
        if dry_run:
            print("Dry-run mode: no files will be written\n")

    results = []
    for i, pdf in enumerate(pdfs, 1):
        priority, category = get_section_priority(pdf.name)
        res = convert_pdf(pdf, output_dir, pipeline_opts, dry_run, translate_to)
        res["priority"] = priority
        res["category"] = category
        res["index"] = i
        res["total"] = len(pdfs)
        results.append(res)

        if as_json:
            # Emit one JSON line per file (streaming, easy to parse)
            print(json.dumps(res), flush=True)
        elif not quiet:
            status = "DRY-RUN" if dry_run else ("OK" if res["success"] else "FAIL")
            print(f"[{i}/{len(pdfs)}] [{status}] {pdf.name}")
            if not res["success"] and res["error"]:
                print(f"  error: {res['error']}")

    return results


# ---------------------------------------------------------------------------
# Output helpers
# ---------------------------------------------------------------------------

def _emit_error(message: str, as_json: bool) -> None:
    if as_json:
        print(json.dumps({"error": message, "success": False}))
    else:
        print(f"Error: {message}", file=sys.stderr)


def print_summary(results: list[dict], as_json: bool, quiet: bool) -> None:
    """Print a final summary of the conversion run."""
    succeeded = sum(1 for r in results if r["success"])
    failed = len(results) - succeeded

    summary = {
        "total": len(results),
        "succeeded": succeeded,
        "failed": failed,
        "results": results,
    }

    if as_json:
        print(json.dumps({"summary": summary}))
    elif not quiet:
        print(f"\nSummary: {succeeded}/{len(results)} succeeded", end="")
        if failed:
            print(f", {failed} failed")
            for r in results:
                if not r["success"]:
                    print(f"  FAIL: {r['file']}  ({r.get('error', 'unknown error')})")
        else:
            print()


# ---------------------------------------------------------------------------
# CLI entry point
# ---------------------------------------------------------------------------

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="document.py",
        description="Convert PDF files to Markdown using Docling.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Convert a single file
  python document.py reference/chip.pdf

  # Convert a directory, save to docs/
  python document.py sections/ --output-dir docs/

  # Machine-readable JSON output (one line per file + summary)
  python document.py sections/ --json

  # Preview processing order without converting
  python document.py sections/ --dry-run

  # Use a local VLM endpoint instead of the default OCR pipeline
  python document.py sections/ --endpoint localhost:8080 --model ibm-granite/granite-docling-258M

Environment variables:
  OPENAI_API_KEY   Bearer token forwarded to the VLM endpoint (if --endpoint is used)
        """,
    )

    parser.add_argument(
        "input",
        metavar="INPUT",
        help="Path to a PDF file or a directory containing PDF files.",
    )
    parser.add_argument(
        "--output-dir", "-o",
        metavar="DIR",
        default="markdown_output",
        help="Directory where .md files are written (default: markdown_output/).",
    )
    parser.add_argument(
        "--endpoint",
        metavar="HOST:PORT",
        default=None,
        help="OpenAI-compatible VLM endpoint, e.g. localhost:8080. "
             "When omitted, the standard OCR pipeline is used.",
    )
    parser.add_argument(
        "--model",
        metavar="MODEL_ID",
        default=None,
        help="Model identifier to pass to --endpoint.",
    )
    parser.add_argument(
        "--api-key",
        metavar="KEY",
        default=None,
        help="API key for --endpoint. Defaults to $OPENAI_API_KEY.",
    )
    parser.add_argument(
        "--no-priority",
        dest="prioritize",
        action="store_false",
        default=True,
        help="Process directory PDFs in alphabetical order instead of priority order.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        default=False,
        help="Validate inputs and show what would be processed; do not write files.",
    )
    parser.add_argument(
        "--json",
        dest="as_json",
        action="store_true",
        default=False,
        help="Emit newline-delimited JSON (one object per file, then a summary object). "
             "Suppresses all other output.",
    )
    parser.add_argument(
        "--quiet", "-q",
        action="store_true",
        default=False,
        help="Suppress informational output (errors still go to stderr).",
    )
    parser.add_argument(
        "--translate",
        metavar="LANG",
        default=None,
        dest="translate_to",
        help="Translate output to this language (e.g. 'en', 'de', 'fr'). "
             "Uses Docling's built-in translator (MarianMT via HuggingFace). "
             "Requires: pip install 'docling[translate]'",
    )

    return parser


def main(argv: Optional[list[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    # JSON mode implies quiet (no mixed output)
    quiet = args.quiet or args.as_json

    logging.basicConfig(
        level=logging.WARNING,
        format="%(levelname)s: %(message)s",
    )

    # Resolve API key
    api_key = args.api_key or os.getenv("OPENAI_API_KEY", "")

    # Build pipeline options (None → default OCR)
    pipeline_opts = None
    if args.endpoint or args.model:
        if not (args.endpoint and args.model):
            _emit_error("--endpoint and --model must be used together.", args.as_json)
            return 2
        if not DOCLING_AVAILABLE:
            _emit_error(f"Docling not installed: {_docling_import_error_msg}", args.as_json)
            return 2
        pipeline_opts = build_pipeline_options(args.endpoint, args.model, api_key)

    input_path = Path(args.input)
    output_dir = Path(args.output_dir)

    # Validate translate option
    if args.translate_to and not DOCLING_TRANSLATE_AVAILABLE:
        _emit_error(
            "Docling translation not available. Install with: pip install 'docling[translate]'",
            args.as_json,
        )
        return 2

    # --- single file ---
    if input_path.is_file():
        res = convert_pdf(input_path, output_dir, pipeline_opts, args.dry_run, args.translate_to)
        if args.as_json:
            print(json.dumps(res))
        elif not quiet:
            status = "DRY-RUN" if args.dry_run else ("OK" if res["success"] else "FAIL")
            label = f" → {args.translate_to}" if res.get("translated") else ""
            print(f"[{status}]{label} {input_path.name}")
            if not res["success"]:
                print(f"  error: {res['error']}", file=sys.stderr)
        return 0 if res["success"] else 2

    # --- directory ---
    if input_path.is_dir():
        results = process_directory(
            input_path,
            output_dir,
            pipeline_opts,
            prioritize=args.prioritize,
            dry_run=args.dry_run,
            quiet=quiet,
            as_json=args.as_json,
            translate_to=args.translate_to,
        )
        print_summary(results, args.as_json, quiet)

        failed = sum(1 for r in results if not r["success"])
        if failed == 0:
            return 0
        if failed == len(results):
            return 2
        return 1

    _emit_error(f"Input path not found: {input_path}", args.as_json)
    return 2


if __name__ == "__main__":
    sys.exit(main())
