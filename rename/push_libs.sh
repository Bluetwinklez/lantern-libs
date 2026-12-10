#!/bin/sh
# Publish a renamed library tree as a one-commit branch of lantern-libs and record it in revs.json.
# Usage (from this folder's parent): push_libs.sh TREE UPSTREAM_SHA
set -e
tool=$(cd "$(dirname "$0")" && pwd); tree=$1; old=$2
short=$(printf %.8s "$old")
cd "$tree"
git init -q -b "rev-$short"; git config core.autocrlf false; git config core.longpaths true
git add -A -f
git -c user.name=Bluetwinklez -c user.email=144558175+Bluetwinklez@users.noreply.github.com commit -q -m "Lantern libraries: rebranded import of the upstream shared crates ($short)"
git push -q https://github.com/Bluetwinklez/lantern-libs.git "HEAD:refs/heads/rev-$short"
python -I - "$tool/revs.json" "$old" "$(git rev-parse HEAD)" <<'P'
import json, sys, pathlib
p = pathlib.Path(sys.argv[1]); r = json.loads(p.read_text()); r[sys.argv[2]] = sys.argv[3]
p.write_text(json.dumps(r, indent=2) + "\n"); print("revs:", sys.argv[2][:8], "->", sys.argv[3])
P
