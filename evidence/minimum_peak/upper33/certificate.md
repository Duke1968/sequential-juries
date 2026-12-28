# Exhausting the type orders

Use the [reduced problem](README.md). Put $S=2^{55}$. A tick is $1/S$ in normalized score. Compare the deficit (one minus the score), so smaller is better.

## All but 22 words

Allow all ballots to be observed. The signed mean is a martingale, so this can only reduce the expected deficit. For each fixed suffix the unstopped score as a function of signed starting bias is even and convex. It starts as $|x|$. On $|x|\le h$ the one-ballot operator sends an even convex $f$ to
$$
\frac{y f(y)+z f(z)}{h},\qquad
y=(h+x)/2,\quad z=(h-x)/2 .
$$
This is convex because $v f(v)$ is convex on $v\ge0$. It dominates $f$ by Jensen, meets $f$ at the endpoints and equals $f$ outside, giving convexity on the full domain. The unstopped deficit is consequently concave on $[0,1]$.

[grid.cpp](grid.cpp) uses nodes $x_i=1-(1-i/2048)^2$. The terminal deficit $1-x_i$ is exact. Prepending a ballot interpolates child deficits by chords on this grid, multiplies by branch probabilities and rounds each summand down in ticks. Each operation preserves a lower bound. Integer coordinate units are $1/2048^2$. The largest numerator is bounded by $2^{55}\cdot 2^{13}\cdot2^{23}<2^{92}$.

Group suffixes by high count and subset of the five lettered voters. Store suffixes of [the exceptions](exceptions.txt) separately. For all other suffixes, discard a vector if a retained vector is no larger at every node. Prepending any common prefix preserves this comparison between computed bounds. A suffix outside the reserved list cannot grow into an exception. The rule forbidding $d$ before an unused $a$ removes exactly the duplicate labeling. Induction now covers every nonexceptional order.

## The remaining words

[tree.py](tree.py) evaluates the 22 exceptions directly with majority stopping. Write $B=64\cdot2^{21}$, $X=Bx$, $A=Bh$ and $D_i=\prod_{j\ge i}4A_j$. Each midpoint is integral on this scale. At each node store $F=BD_i V$ and $J=D_i V_x$ for the conditional value $V$. At an active vote let $u=A+X$, $v=A-X$. Then
$$
F=2uF_++2vF_-,\qquad J=2(F_+-F_-)+uJ_++vJ_- .
$$
The local ability derivative multiplied by $A D_i$ is
$$
A(uJ_+-vJ_-)-2X(F_+-F_-).
$$
Accumulate it with incoming integer path weights obtained by multiplying earlier $2u,2v$ or $4A$ on copies. Division by $A D_0$ recovers the derivative. Only the target word needs differentiability. All its active or copying branches are strict, checked on every reached node, and terminal signs are nonzero.

## Integer gap

| Check | Result |
|---|---:|
| Target deficit, rounded up in ticks | 228115430492773 |
| Every nonexceptional deficit, lower bound | 228122625731578 |
| Minimum excess among 21 other exceptions, rounded down in ticks | 11923585459 |
| Late derivative minus best early derivative, rounded down in billionths | 363375 |

Both deficit differences exceed $2^{31}$ ticks. The derivative difference exceeds $2^{-12}$. [Continue to the strict profile](transfer.md).
