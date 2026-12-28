#!/bin/sh
set -eu
cd "$(dirname "$0")/../.."
bin=$(mktemp -d)
trap 'rm -f "$bin/a" "$bin/b"; rmdir "$bin"' EXIT
compile() {
    if [ "$(uname -s)" = Darwin ] && command -v xcrun >/dev/null 2>&1; then
        set -- "$@" -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"
    fi
    "${CXX:-c++}" -O3 -std=c++17 -ftrapv "$@"
}

case "${1:-all}" in
diagnostics)
    compile n7/v3promote/probe.cpp -o "$bin/a"
    compile n7/pushfive7/probe.cpp -o "$bin/b"
    "${PYTHON:-python3}" -B -m n7.pushfive7.check "$bin/a" "$bin/b" ;;
all)
    compile n7/pushfive7/verify.cpp -o "$bin/a"
    compile n7/pushfive7/combined.cpp -o "$bin/b"
    "$bin/a"
    "$bin/b" ;;
low|high)
    if [ "$1" = low ]; then file=verify; else file=combined; fi
    shift
    compile "n7/pushfive7/$file.cpp" -o "$bin/a"
    "$bin/a" "$@" ;;
*) exit 2 ;;
esac
