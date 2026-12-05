#!/usr/bin/env bash
# Batch PDF → Markdown conversion for all unconverted BOM components.
# Runs sequentially; logs progress to convert_all.log in this directory.
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
DATASHEETS="$(dirname "$SCRIPT_DIR")/Datasheets"
LOG="$SCRIPT_DIR/convert_all.log"
PYTHON="$HOME/.venv/bin/python"

log() { echo "[$(date '+%H:%M:%S')] $*" | tee -a "$LOG"; }

log "=== Starting batch conversion ==="

convert() {
    local pdf="$1"
    local outdir="$2"
    local name
    name="$(basename "$pdf")"
    log "Converting: $name → $outdir"
    mkdir -p "$outdir"

    # Try direct conversion first; if it fails, repair via qpdf and retry
    if ! "$PYTHON" "$SCRIPT_DIR/document.py" "$pdf" --output-dir "$outdir" --quiet 2>/dev/null; then
        log "  ! Retrying $name after qpdf repair..."
        local repaired="/tmp/docling_repair_$$_${name}"
        if qpdf --linearize "$pdf" "$repaired" 2>/dev/null; then
            if "$PYTHON" "$SCRIPT_DIR/document.py" "$repaired" --output-dir "$outdir" --quiet; then
                # Rename output to match original PDF stem
                local stem="${name%.pdf}"
                local repaired_stem
                repaired_stem="$(basename "$repaired" .pdf)"
                if [[ -f "$outdir/${repaired_stem}.md" ]]; then
                    mv "$outdir/${repaired_stem}.md" "$outdir/${stem}.md"
                fi
                log "  ✓ $name (repaired)"
            else
                log "  ✗ FAILED: $name (even after repair)"
            fi
            rm -f "$repaired"
        else
            log "  ✗ FAILED: $name (qpdf repair also failed)"
        fi
    else
        log "  ✓ $name"
    fi
}

convert "$DATASHEETS/lsm6dsox.pdf"                       "$SCRIPT_DIR/lsm6dso/reference"
convert "$DATASHEETS/C356849.pdf"                        "$SCRIPT_DIR/e73-2g4m08s1c/reference"
convert "$DATASHEETS/esp32-wroom-32e_datasheet.pdf"      "$SCRIPT_DIR/esp32/reference"
convert "$DATASHEETS/gd25lq32e_datasheet.pdf"            "$SCRIPT_DIR/gd25lq32/reference"
convert "$DATASHEETS/stm32l431_datasheet.pdf"            "$SCRIPT_DIR/stm32l431/reference"
convert "$DATASHEETS/xc8111_datasheet.pdf"               "$SCRIPT_DIR/xc8111/reference"
convert "$DATASHEETS/tps7a20_datasheet.pdf"              "$SCRIPT_DIR/tps7a20/reference"
convert "$DATASHEETS/tps7a20l.pdf"                       "$SCRIPT_DIR/tps7a20/reference"
convert "$DATASHEETS/um6k33n_datasheet.pdf"              "$SCRIPT_DIR/um6k33n/reference"
convert "$DATASHEETS/fc135_32768khz_datasheet.pdf"       "$SCRIPT_DIR/fc135/reference"
convert "$SCRIPT_DIR/tps62743/tps62743_datasheet.pdf"    "$SCRIPT_DIR/tps62743/reference"
convert "$SCRIPT_DIR/sx2m8192/sx2m8192_datasheet.pdf"    "$SCRIPT_DIR/sx2m8192/reference"

log "=== Batch conversion complete ==="
