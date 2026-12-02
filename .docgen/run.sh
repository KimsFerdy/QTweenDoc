#!/bin/sh
# Rebuilds every doc page from the QuickTween source, nodelist.md and cppapi.md + the hand-written content_qt.py.
HERE="$(cd "$(dirname "$0")" && pwd)"
PLUGIN="$HERE/../../QuickTween"
python "$HERE/extract.py" "$PLUGIN/Source" "$HERE/api.json"
python "$HERE/gen_qt.py" "$HERE/.." "$PLUGIN/GIF_LIST.md" "$PLUGIN"
