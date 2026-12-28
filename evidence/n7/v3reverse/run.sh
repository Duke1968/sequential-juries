#!/bin/sh
set -eu
cd "$(dirname "$0")/../.."
build=$(mktemp -d)
trap 'rm -f "$build/probe" "$build/sort" "$build/center"; rmdir "$build"' EXIT
compile_v3reverse(){
    if [ "$(uname -s)" = Darwin ] && command -v xcrun >/dev/null 2>&1; then
        set -- "$@" -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"
    fi
    "${CXX:-c++}" -O3 -std=c++17 -ftrapv "$@"
}
case ${1:-all} in
  all)
    sh n7/v3reverse/run.sh diagnostics
    sh n7/v3reverse/run.sh sort
    sh n7/v3reverse/run.sh center
    ;;
  diagnostics)
    compile_v3reverse n7/v3reverse/probe.cpp -o "$build/probe"
    "${PYTHON:-python3}" -B -m n7.v3reverse.check "$build/probe"
    ;;
  sort|center)
    test=$1
    shift
    compile_v3reverse n7/v3reverse/"$test".cpp -o "$build/$test"
    "$build/$test" "$@"
    ;;
  *) exit 1 ;;
esac
