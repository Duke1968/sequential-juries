# Range of the uncapped weighted secant

The [probability secant](../six_front/verify.cpp#L63) computes a product before capping. With $S=2^{24}$, old mass in $[0,1]$, and positive lower ability tick $m$, its largest raw product is bounded by
$$S\left\lceil3S^2/(4m)\right\rceil.$$
The threshold for this bound to fit signed 64 bits is $m=385$. A zero lower bound bypasses division. The [opening argument](front_peer.md) uses the stronger threshold 1,024.

For the other listed calls a first tiny positive endpoint needs a midpoint on a zero-based side of width at most 769 ticks. Every competing side then has weighted width at most 769 times the selected weight. A split can at most halve width, rounded down, within each independent group below. Count the required halvings and add the triggering split. [Exact counts and depth checks](secant_mesh.py) use full01 records. Missing jobs leave the conclusion conditional.

| Source and candidate | Competing groups | First possible depth ≥ | Required depth ≤ |
|---|---|---:|---:|
| [Active](../six_front/active.cpp), fourth or fifth | $s,t$, two tail coordinates | 55 | 34 |
| [Two strong](../six_sec_order/verify.cpp), fifth | $x,z,t$ | 45 | 34 |
| [Increasing](../six_fourinc/verify.cpp), third | $x,z,T$ | 44 | 34 |
| [Middle](../six_midcopy/active.cpp), fifth | $j,t,\{c,d\}$ | 43 | 36 |
| [Weak opener](../six_weakop/swap.cpp), fifth | $z,t,c$ | 43 | 30 |
| [Increasing third](../six_third_inc/verify.cpp), fourth or fifth | $x,r,t$ | 44 | 36 |
| [First–last](../six_thirdx/verify.cpp), chart 0 | $y,w,t$ | 44 | 41 |
| Chart 4 | $y,w,t$ | 42 | 32 |
| Chart 5, small $x_L$ | $y,w,t$ | 44 | 43 |
| Chart 5, large $x_L$ | $y,c,t$ and first $x$ split | 44 | 43 |
| [Higher](../six_thirdx/higher.cpp), fifth | $y,w,t$ | 43 | 41 |
| [Late](../seven_latest/secant.cpp), fifth | $u,b,c,T$ | 57 | 46 |

## Intersections

* Middle uses the smaller width of $c,d$ before the first positive cut. Both lower ends remain zero on a path to tiny $c_L$. The high threshold would exclude it. Increasing third takes minima and maxima of the pair's endpoints. Neither alters $x,r,t$.
* On charts 1–3, $c\ge x\ge1/4$. In the higher charts a tiny endpoint can propagate from $d$ through $x$. Up to that split, $x_L=0$ and $y,w$ keep their independent grids.
* In charts 0, 4 and 5 count $x,y$ together for $y$ and $d,w$ for $w$. An order cut $a\le b$ preserves at least half the upper variable's width when splitting $a$ since $a_U\le b_U$. The lower variable has the symmetric property. Chart 0 needs $x_L=0$ up to the split. In chart 4 only $d$ can lower $w_U$.
* In chart 5, $c_L=0$ and $c\le x\le d\le w$. If $x_L\le1/2$, propagating $x_L$ cannot raise $w_L$. Otherwise $c_U\le x_U$ costs no more than starting $c$ at width $1/2$ and halving only on its own splits. The first $x$ split gives $x_L\le1/2$ and leaves $y_L\ge\lfloor2S/3\rfloor/S$ unchanged. It counts separately.

These bounds concern the specified product only. Check the other arithmetic using the individual source reviews and signed traps.
