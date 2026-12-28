#!/bin/sh
set -eu
bin="$(mktemp "${TMPDIR:-/tmp}/second-seven-XXXXXX")"
trap 'rm -f "$bin"' EXIT
set --
if command -v xcrun >/dev/null 2>&1; then
    set -- -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"
fi
"${CXX:-c++}" -std=c++17 -O3 -ftrapv "$@" n7/seven_second/verify.cpp -o "$bin"
"$bin"
"${PYTHON:-python3}" -B -m n7.seven_second.check
"${CXX:-c++}" -std=c++17 -O3 -ftrapv "$@" n7/seven_second/sample.cpp -o "$bin"
"${PYTHON:-python3}" -B -m n7.seven_second.audit "$bin"
