#!/bin/sh
set -eu
cd "$(dirname "$0")"
if test "$(uname)" = Darwin; then set -- -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"; else set --;fi
binary="$(mktemp ./.open-XXXXXX)"
trap 'rm -f "$binary"' EXIT
clang++ "$@" -std=c++17 -O3 -ftrapv open.cpp -o "$binary"
"$binary"
"${PYTHON:-python3}" -B - <<'PY'
from fractions import Fraction as Q
C = Q(7,4)
for spec in (
    '.571 .740 .990 .739 .891 .175 .85 .005',
    '.5714 .739 .9999 .7385 .869 .200 .85 .0005',
    '.5714 .781386 .9999 .781293 .93 .175 .795 .0007',
    '.571428 .775915727414 .99999 .775914803707 .923707 .18 .8 .0000067',
):
    p,x,y,b,c,slope,max_r,margin = map(Q, spec.split())
    def k(v,z):
        return (z+v)/(2+p*p*v*(z-v))
    r = k(-k(k(-x/2,y),1),C)/c
    h = k(-k(k(x/2,y),1),C)/c
    floor = Q('.84') if max_r <= Q('.8') else Q('.8')
    if not (0 < C*p < 1 and r < b/c <= Q('.85') and b < x < c < y < 1
            and b/c >= floor and r < max_r and
            r-h-Q('.08')+slope*(p*c)**2 < -margin):
        raise SystemExit('[FAIL] gap diagnostic '+spec)
print('[PASS] four exact counterexamples to stronger opening estimates')
PY
