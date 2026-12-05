#!/bin/sh
# Called as: ./your_docker.sh run <image> <command> [args...]
# BUILDLAB_BUILD_ONLY=1 checks for syntax errors and exits.
set -e
dir=$(dirname "$0")
if [ -n "$BUILDLAB_BUILD_ONLY" ]; then
  exec python3 -c 'import ast, sys; ast.parse(open(sys.argv[1]).read(), sys.argv[1]); print("syntax OK")' "$dir/app/main.py"
fi
exec python3 "$dir/app/main.py" "$@"
