# Decreasing opening, strongest third, all abilities above half

Let $M=a_7$ and $t=M^2$. Divide abilities and posterior biases by $M$.
No strict profile has a maximizing order
$$
 A=(x,y,1,w,c,d,e),\qquad
 1/2<\min(x,y,w,c,d,e),\qquad x>y,\quad d>e.
$$
This excludes 180 rank words, including $c<e$. The 180 words with
$d<e$ follow by [last-pair sorting](../suffix/README.md), since a tie
for optimality would also make the descending representative optimal.

**Informativeness.** With every ability above $1/2$, all seven positions
are informative in every order. Indeed the first absolute bias is at
most $1/2$. If $v\le1/2<h$, a dissent has positive probability and
leaves magnitude
$$
 K_t(-v,h)=\frac{h-v}{2-tv(h+v)}\le h/2\le1/2,
$$
since $th(h+v)\le2$. Thus the alternating history has positive mass,
survives through six votes and lets the next voter use information at
each step.

Consequently the [position cut](../third_halves/README.md) requires
$\max(x,w,c,d)>2/3$, since $y<x$ and $e<d$.
The [opening theorem](../seven_thirdinc/README.md) excludes
$x\ge2/3,\ w\ge7/8$. In its $c<e<d$ case, the required spacing
$15e<7c+8d$ follows from the [suffix theorem](../suffix_all/README.md).
The remaining proof is computer assisted.

## Two comparisons

Use $F=4(\rho-1/2)/M$. Each accepted box has a fixed strict improvement.

**Opening reversal.** Put $r=y/x\in(1/2,1)$ and apply
[the opening estimate](../v3third/README.md), implemented by
[qopen::inc](../q2open/verify.cpp), to
$(x,r,w,c,d,e,t)$. Require a positive lower bound on
$$
 \frac{F(y,x,1,w,c,d,e)-F(A)}{2(1-r)} .
$$
Both second voters are active, as is the strongest voter. The estimate
through four uses just these four ballots. At four, and on every later
ballot, the [weighted path calculation](../seven_first/paths.md)
uses the actual remaining abilities, allowing any $c,d,e\le1$.
A fourth copy can leave later gains, included by continuing along the
corresponding confirmation with unchanged bias until majority. Thus
the earlier [proof with a weak final voter](../q1down/README.md)
continues to apply for the reversal.

**Centered comparison.** Sort the six nonmaximal roles $x,y,w,c,d,e$
by their midpoint values into $a,b,f,g,h,j$, breaking ties by position.
Try
$$
 (g,h,j,1,f,b,a),\quad(f,h,j,1,g,b,a),\quad
 (f,g,j,1,h,b,a),\quad(g,h,j,1,b,f,a).
$$
Rank only at the midpoint, retaining every original role in the
comparison, including the last. Choose the rival with the largest
positive midpoint lower bound on the score difference. The full
[score and derivative calculations](../q1third/README.md#fixed-rivals-and-score-enclosures)
apply unchanged. The old second voter faces $x/2<y$ and the third is
strongest. In every rival the first two are high, the third may copy
away from the midpoint and the strongest acts fourth. The stopped
recursion allows any later activity after a copied ballot. In
particular it does not require the last ability to be weak.

For $D=F_{\rm rival}-F(A)$ on a box $B$ with midpoint $p$ rounded
down, require
$$
 D(p)_L+\sum_i \inf\big((\partial_iD)(B)(B_i-p_i)\big)>0.
$$
Match the rival partials to the original roles $(x,y,w,c,d,e,t)$,
permuting all six ability derivatives back before subtraction.
The rival stays fixed on the entire box. Continuity at clipping and
the hull of feasible branch derivatives justify the bound by integration
over each segment from $p$.

## Coverage

The [driver](verify.cpp) covers $x,w$ in closed eighths with lower
endpoints $i/8,j/8$, $4\le i,j\le7$. Start the other four abilities
in $[1/2,1]$ and $t$ in $[0,1]$. Intersect with the endpoint consequences
of $x\ge y$, $d\ge e$ and the two initial cuts. When $w_L\ge7/8$,
the upper cutoff on $x$ rounds $2/3$ upwards. The opening theorem
discards two whole panels before the first visit is counted.

Try reversal from depth twelve and the centered comparison from depth
five. Subdivide at a shared integer midpoint using the largest adverse
derivative term if available, otherwise a longest side weighted by
$(7,8,6,6,5,4,4)$. Use outward rounding at scale $2^{26}$ and convert
to the $2^{24}$ grid with outward rounding for reversal. Signed overflow
traps and unresolved-box guards terminate unsuccessful runs.

| $i$ | $j=4$ | $j=5$ | $j=6$ | $j=7$ |
|---:|---:|---:|---:|---:|
| 4 | 61509 | 66980 | 157725 | 452053 |
| 5 | 412052 | 345046 | 758439 | 620721 |
| 6 | 614521 | 487893 | 1508253 | 0 |
| 7 | 616643 | 422911 | 995401 | 0 |

All 16 panels passed in 7520147 visits with maximum depth 29.
Reversal accepted 443261 boxes and centered comparisons accepted 3314040.

Run `sh n7/q0down/run.sh` from the workspace root. Append `i j` for
one panel. The [independent checks](check.py) compare against exact
conditional likelihoods on all 180 descending-pair words and 16
fourth- or fifth-copy thresholds, including 196 opening secants and
392 directional slopes. These diagnostics supplement the exhaustive
interval proof.
