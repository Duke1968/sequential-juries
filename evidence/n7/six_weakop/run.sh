#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
bin=$(mktemp "${TMPDIR:-/tmp}/sixweak.XXXXXXXX")
trap 'rm -f "$bin"' EXIT
compiler=${CXX:-c++}
flags=(-std=c++17 -O3 -ftrapv)
if [[ $(uname -s) == Darwin ]]; then
    flags+=(-isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1")
fi
if [[ $# == 0 ]]; then
    "${PYTHON:-python3}" -B ident.py
    "${PYTHON:-python3}" -B check.py
    set -- swap direct mid
fi
for target in "$@"; do
    "$compiler" "${flags[@]}" "$target.cpp" -o "$bin"
    "$bin"
done
