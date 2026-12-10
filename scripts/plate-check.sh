#!/usr/bin/env bash
# Modified from upstream by Bluetwinklez (renamed for Lantern); see NOTICE.
# Separate every plate-test scene with Ghostscript (local only, never CI) and judge the plates.
# With --flatten, also flatten each scene with lantern-prepress's flattener and judge that page.
# Ghostscript is `gs` on PATH, or LANTERN_PLATE_TEST_GS.
set -euo pipefail
root=$(cd "$(dirname "$0")/.." && pwd)
fonts="${XDG_CACHE_HOME:-$HOME/.cache}/lantern-pdfkit-test-fonts"
if [[ -z "${LANTERN_PDF_TEST_FONT_DIR:-}" && -f "$fonts/Inter-Regular.ttf" ]]; then
  export LANTERN_PDF_TEST_FONT_DIR="$fonts"
fi
cd "$root"
case "${1:-}" in
  "")
    cargo test -p lantern-plate-test -- integration::ghostscript --ignored --nocapture
    echo "report: ${CARGO_TARGET_DIR:-target}/plate-test/report.md"
    ;;
  --flatten)
    cargo test -p lantern-prepress --features flatten -- integration::flatten_plates --ignored --nocapture
    echo "report: ${CARGO_TARGET_DIR:-target}/plate-test/flattened/report.md"
    ;;
  *)
    echo "usage: $0 [--flatten]" >&2
    exit 2
    ;;
esac
