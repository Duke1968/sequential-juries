#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
bin=$(mktemp "${TMPDIR:-/tmp}/thirdx.XXXXXXXX")
trap 'rm -f "$bin"' EXIT
flags=(-std=c++17 -O3 -ftrapv)
if [[ $(uname -s) == Darwin ]]; then
    flags+=(-isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1")
fi
source=verify.cpp
if [[ ${1:-} == higher ]]; then
    source=higher.cpp
    shift
fi
"${CXX:-c++}" "${flags[@]}" "$source" -o "$bin"
if [[ $# == 0 ]]; then
    if [[ $source == verify.cpp ]]; then
        python3 -B check.py
        "$bin"
        "${CXX:-c++}" "${flags[@]}" higher.cpp -o "$bin"
    fi
    python3 -B higher.py
    "$bin"
else
    for i in "$@"; do "$bin" "$i"; done
fi
