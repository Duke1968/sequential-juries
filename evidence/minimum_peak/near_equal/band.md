# All-scale bounds near equal ability

Write $n=2k+1$, $Q=k+1$, $M=\max a_i$. For $a_{\min}\ge M(1-2^{-d})$ **every** optimum places $M$ by or at $Q$ according to the table. The result assumes distinct abilities.

| $n$ | $d$ for by $Q$ | $d$ for exactly $Q$ |
|---|---:|---:|
| 9 | 5 | 7 |
| 11 | 5 | 8 |
| 13 | 6 | 8 |
| 15 | 7 | 9 |
| 17, 19, 21 | $k$ | — |

Fix $t=M^2$ throughout a swap. Denote the current normalized ability by $h=a_i/M$ and absolute public posterior mean divided by $M$ by $x$. With $D(v)=2+tv(h-v)$, integration at signal cut $-x/h$ gives confirmation probability $p=(h+x)D(x)/(4h)$ and confirmation and reversal magnitudes
$$
y=(h+x)/D(x),\qquad z=(h-x)/D(-x).
$$
The initial magnitude is $h_1/2$ by symmetry. A reversal yields $z\le1/2$ and confirmation $y\le(1+x)/2$. Before quota, each run has length at most $k$, so $x\le1-2^{-k}\le h$. At $t>0$ the final bound is strict since confirmation from positive input strictly lowers the midpoint bound. Equality at $t=0$ uses the closure of the active formula.

Let $V=pA+(1-p)B$, where $A,B$ are conditional expected terminal magnitudes after confirmation and reversal, interchanging tally orientation on reversal. At quota use $V=x$. Put $J=(h+x)A'/(4h)$ and $L=(h-x)B'/(4h)$, primes in the child inputs. Then
$$
V_h=\frac{x(t(h^2+x^2)-2)}{4h^2}(A-B)+J(1-txy)+L(1+txz),
$$
$$
V_x=\frac{2+t(h^2-3x^2)}{4h}(A-B)+J(1-t(h-2x)y)-L(1-t(h+2x)z).
$$
With one vote left $V=(h+x^2/h)/2$. Sum reach-weighted $V_h$ by position, using $V_x/2$ for the opening ballot.

[Checker](band.cpp) encloses these derivatives on the full Cartesian band, bisecting only $t\in[0,1]$ with outward integer arithmetic. The signs of the $(x,h,t)$ partials are $(+,-,+)$ for $p$, $(+,+,-)$ for $y$ and $(-,+,+)$ for $z$, allowing zeros. Each accepted box separates the lower derivative at $Q$ strictly above every late upper derivative, or every other upper derivative in the exact-position test. Integrating along the segment swapping $M$ with position $Q$ gives a strict improvement for any excluded position.

Compile with GCC or Clang supporting signed 128-bit arithmetic and checked overflow.

```sh
c++ -std=c++17 -O3 -ftrapv band.cpp -o band
./band extra
```

On this Mac add `-isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"` during compilation. Omit `extra` for just the first four rows. See the [recorded bounds](band.log).
