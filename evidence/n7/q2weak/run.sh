#!/bin/sh
set -eu
dir="$(mktemp -d)"
trap 'rm -f "$dir/probe" "$dir/verify" && rmdir "$dir"' EXIT
compile() {
    if [ "$(uname -s)" = Darwin ]; then
        set -- -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1" "$@"
    fi
    "${CXX:-c++}" -O3 -ftrapv -std=c++17 "$@"
}
py="${PYTHON:-python3}"
if ! "$py" -c 'import sympy' 2>/dev/null && [ -x .venv/bin/python3 ]; then
    py=.venv/bin/python3
fi
"$py" -B -m n7.q2weak.pair
compile n7/q2weak/probe.cpp -o "$dir/probe"
"$py" -B -m n7.q2weak.check "$dir/probe"
compile n7/q2weak/verify.cpp -o "$dir/verify"
"$dir/verify"

