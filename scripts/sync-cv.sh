#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SITE_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
TARGET_CV="$SITE_DIR/content/pdf/isaac_brito_morales_academic_cv.pdf"
CAREER_ROOT="${CV_CAREER_ROOT:-/Users/ibrito/Developer/career-materials}"
VERIFIER="$CAREER_ROOT/cv/public_cv.py"
BUNDLED_PYTHON="/Users/ibrito/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3"

if [[ -n "${CV_SOURCE+x}" ]]; then
  echo "CV sync stopped: CV_SOURCE is retired. Set CV_CAREER_ROOT to the private checkout." >&2
  exit 1
fi

if [[ ! -f "$VERIFIER" ]]; then
  echo "CV sync stopped: public CV workflow not found at $VERIFIER" >&2
  exit 1
fi

if [[ -x "$BUNDLED_PYTHON" ]]; then
  PYTHON_BIN="${PYTHON_BIN:-$BUNDLED_PYTHON}"
else
  PYTHON_BIN="${PYTHON_BIN:-python3}"
fi

# Stage the approved PDF so a failed phone check cannot replace the live copy.
STAGED_CV="$(mktemp "${TARGET_CV}.pending.XXXXXX")"
trap 'rm -f -- "$STAGED_CV"' EXIT

"$PYTHON_BIN" -B "$VERIFIER" sync "$STAGED_CV"
"$PYTHON_BIN" -B "$SCRIPT_DIR/check-cv-phones.py" "$STAGED_CV"
chmod 0644 "$STAGED_CV"
mv -f -- "$STAGED_CV" "$TARGET_CV"
