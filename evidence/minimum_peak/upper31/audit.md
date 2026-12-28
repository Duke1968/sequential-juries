# Independent checks of the 31-voter comparison

## Second search

[Independent code](independent.cpp) works in the orientation of the current posterior favorite. It uses increasing ability labels, so the sole survivor is $12455555566666666513$ in this encoding. The original [search](cert.cpp) interchanges labels 3 and 4. Both decoded orders coincide.

Let $l$ be the number of ballots left, $a,b$ the respective votes needed by the favorite and other state. Zero quota or exhaustion ends the list. Cap each quota at $l$ before recursion. A quota above $l$ is impossible, and a quota equal to $l$ can only be reached at exhaustion. With $a=b=16$ initially, $l-a,l-b$ after clipping range from 0 to 4. A confirmation gives $(a-1,b)$, a switch gives $(b-1,a)$. The two orientations at zero give equivalent expected payoffs by relabeling.

Bound the expected **deficit** $1-|x_{\rm terminal}|$ from below on mesh $1/2048$ with $0\le x\le1$. At each node minimize over available abilities, allowing adaptive choice. For an active interval the child arguments $(h+x)/2,(h-x)/2$ traverse half a grid cell, so lower chords are affine. Put $H=2048h$. Let $A_i,B_i$ denote twice the confirmation and switch child chord heights at node $i$ in grid ticks. On a cell from $i-1$ to $i$, with fractional coordinate $v$, the chord of the mixture exceeds the mixture of the two child chords by
$$
v(1-v)((A_i-B_i)-(A_{i-1}-B_{i-1}))/(4H).
$$
Subtract the positive part of the numerator difference divided by $16H$ at both endpoints. Round down, clip at zero, and take nodewise minima. The resulting chord is a lower bound by induction. Copy intervals use the confirmation child, and the active boundary gives the same value before corrections. Terminal grids are exact.

The fixed-prefix calculation uses exact posterior magnitudes on mesh $2^{-30}$ and floors the switch mass to $q$ ticks out of $p$ incoming ticks. Credit $p-q-1$ ticks to confirmation, with zero parents discarded. This bounds both masses below. At each prefix sum deficits from actual stops and lower continuation bounds for the live histories. Prune only above $84869487/10^{10}$, comparing integer numerators to the floor of this threshold in score ticks. Every distinct type has its own extension. The number of completions is the sum of child counts with one completion at exhaustion.

The mass unit is $2^{-53}$, the grid tick $2^{-40}$. A grid numerator is at most $16\cdot2048\cdot2^{40}$ before correction. Interpolation uses at most $2^{59}$. The switch mass first divides its 128-bit product by $2^{21}$ before conversion to signed 64-bit, leaving at most $2^{62}$. The cutoff numerator fits in 121 bits. The [transcript](independent.log) gives a single survivor. Compare the [original search](cert.out) using signed means, an upper bound on score and a coarser grid.

## Exact rational derivative

[Python checker](exact.py) uses no grid approximation or floating-point arithmetic. Set $B=2^{30}$, $X=Bx$, $A_i=Bh_i$, $D_i=\prod_{j\ge i}4A_j$. Store $F_i=BD_i V_i$ and $J_i=D_i\partial_x V_i$ for the signed-mean continuation score $V_i$. At a terminal use $|X|D_i,\operatorname{sgn}(X)D_i$. On copies multiply each child result by $4A_i$. For $A=A_i$, $u=A+X$, $v=A-X$, direct differentiation gives
$$
F_i=2uF_++2vF_-,\qquad
J_i=2(F_+-F_-)+uJ_++vJ_-.
$$
For a unit voter the derivative with respect to its own ability, multiplied by $A D_i$, is
$$
A(uJ_+-vJ_-)-2X(F_+-F_-).
$$
Multiply by the incoming mass numerator in denominator $D_0/D_i$ and sum at that position. Each reached threshold and each terminal zero test is strict. The [exact result](exact.log) gives a score above $9915130514/10^{10}$ and a derivative advantage above $1/8192$. This independently confirms the [rounded derivative calculation](gradient.out).

## Reproduction

Run in this directory with Python 3 and a C++17 compiler supporting signed 128-bit integers. On the development Mac the compiler also needs the include option shown in the repository verification script.

~~~sh
c++ -O3 -std=c++17 -ftrapv cert.cpp -o cert
c++ -O3 -std=c++17 -ftrapv gradient.cpp -o gradient
c++ -O3 -std=c++17 -ftrapv independent.cpp -o independent
./cert && ./gradient && ./independent && python3 -B exact.py
~~~
