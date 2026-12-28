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

if [ "${1:-}" = diagnostics ]; then
    compile n7/thirdlate7/probe.cpp -o "$bin/a"
    compile -DHIGH_SIXTH_PAIR n7/q2top/probe.cpp -o "$bin/b"
    "${PYTHON:-python3}" -B -m n7.thirdmiddle7.check "$bin/a" "$bin/b"
elif [ "$#" -eq 0 ]; then
    for f in low high; do
        compile n7/thirdmiddle7/"$f.cpp" -o "$bin/a"
        "$bin/a"
    done
    compile -DLOWER_INPUT n7/thirdmiddle7/high.cpp -o "$bin/b"
    "$bin/b"
else
    case "$1" in
        low|high) compile n7/thirdmiddle7/"$1.cpp" -o "$bin/a" ;;
        extend) compile -DLOWER_INPUT n7/thirdmiddle7/high.cpp -o "$bin/a" ;;
        *) exit 2 ;;
    esac
    shift
    "$bin/a" "$@"
fi
