#!/bin/bash
# Rebuild everything from the sources and refresh the GitHub Pages folder (docs/).
set -e
C="$(cd "$(dirname "$0")/.." && pwd)"
bash "$C/_parts/assemble.sh" >/dev/null
python3 "$C/site/pocket/check.py"
python3 "$C/site/build.py"
python3 "$C/site/make_offline.py"
mkdir -p "$C/docs"
cp "$C/site/index.html" "$C/site/course.json" "$C/docs/"
cp "$C/AI-FDE-Course.html" "$C/docs/AI-FDE-Course.html"
touch "$C/docs/.nojekyll"
echo "docs/ is ready"
