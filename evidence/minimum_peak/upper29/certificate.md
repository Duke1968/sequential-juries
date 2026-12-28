# Reproducing the 29-voter comparison

## First integer search

The [signed-mean search](cert.cpp) uses the [31-voter algorithm](../upper31/certificate.md#integer-bellman-upper-bound) with the following substitutions.

| Quantity | Value |
|---|---|
| Effective length, quota | $19,15$ |
| Type numerators, denominator | $(6,13,28,62,64),64$ |
| Multiplicities | $2,2,1,3,11$ |
| Inventory codes | $3\cdot3\cdot2\cdot4\cdot12=864$ |
| Signed grid, mass, score ticks | $2^{-6},2^{-52},2^{-38}$ |
| Survivor | $1234455555555555421$ |

The difference between length and quota stays four, so the clipped tally coordinates start at three as before. The posterior mesh $2^{-30}$ is exact since $6+19\le30$. Interpolation uses signed 128-bit products for the wider cells. The remaining integer bounds for the signed algorithm hold unchanged. The [recorded lower score](cert.log) exceeds the largest pruned upper bound by at least $160/10^{11}$.

## Independent search and exact derivatives

The [second algorithm](../upper31/audit.md) uses the same input with type numerators multiplied by 16 over denominator 1024. Its mesh stays $1/2048$, the initial tally quotas are 15, the posterior denominator is $2^{30}$ and the mass and deficit ticks are $2^{-53},2^{-40}$. Compare [source](independent.cpp) with [output](independent.log). It evaluates lower bounds on expected deficit. All rival deficits exceed $120281430/10^{10}$, even after relaxing the continuation order to allow history dependence at each pruned prefix.

The [exact recursion](../upper31/audit.md#exact-rational-derivative) with [these inputs](exact.py) proves a score above $9879718571/10^{10}$ and a derivative advantage above $1/16384$. All active/copy decisions and terminal signs have strictly positive clearance. The [derivative difference](exact.log) rounded down in billionths is 82455. The two exact inequalities alone give the required comparison when combined with the independent search. A [rounded derivative check](gradient.cpp) gives [consistent results](gradient.log). Its less precise margin is unnecessary for the proof.

## Reproduction

Run in this directory with Python 3 and C++17 supporting signed 128-bit integers. On the development Mac add the SDK include option used by the [replay script](../replay.py).

~~~sh
c++ -std=c++17 -O3 -ftrapv cert.cpp -o cert
c++ -std=c++17 -O3 -ftrapv independent.cpp -o independent
c++ -std=c++17 -O3 -ftrapv gradient.cpp -o gradient
./cert && ./independent && python3 -B exact.py && ./gradient
~~~
