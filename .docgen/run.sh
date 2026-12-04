#!/bin/sh
# Rebuilds every doc page from the QuickTween source, nodelist.md and cppapi.md + the hand-written content_qt.py.
# Node pictures: clean crops live in nodes-clean/, badge_nodes.py stamps FREE/PREMIUM from QuickTween/Lite/FreeNodes.txt.
HERE="$(cd "$(dirname "$0")" && pwd)"
PLUGIN="$HERE/../../QuickTween"
python "$HERE/extract.py" "$PLUGIN/Source" "$HERE/api.json"
python "$HERE/badge_nodes.py" "$HERE/nodes-clean" "$HERE/../docs-assets/nodes" "$PLUGIN/Lite/FreeNodes.txt" "$HERE/api.json" "$PLUGIN/_icon" "$HERE/../docs-assets/badges"
python "$HERE/gen_qt.py" "$HERE/.." "$PLUGIN/GIF_LIST.md" "$PLUGIN"
