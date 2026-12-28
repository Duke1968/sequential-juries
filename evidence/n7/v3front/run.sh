#!/bin/sh
set -eu
cd "$(dirname "$0")/../.."
dir=$(mktemp -d)
trap 'rm -f "$dir/active" "$dir/copy" "$dir/probe"; rmdir "$dir"' EXIT
compile() {
    if [ "$(uname -s)" = Darwin ] && command -v xcrun >/dev/null 2>&1; then
        set -- "$@" -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"
    fi
    "${CXX:-c++}" -O3 -std=c++17 -ftrapv "$@"
}
py=${PYTHON:-python3}
if [ -z "${PYTHON:-}" ] && [ -x .venv/bin/python3 ]; then py=.venv/bin/python3; fi
"$py" -B n7/six_midcopy/pair.py
for part in active copy probe; do
    compile "n7/v3front/$part.cpp" -o "$dir/$part"
done
"$dir/active"
"$dir/copy"
"$py" -B n7/v3front/check.py "$dir/probe"
