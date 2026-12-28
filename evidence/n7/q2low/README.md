# A weak opener and two high voters after the fourth, for $w\le13/16$

Write $M=a_7$, $t=M^2$ and measure abilities in units of $M$.
Consider
$$
 A=(x,y,1,w,c,d,e),\qquad
 0<x,e\le1/2<y,w,c,d,\quad w\le13/16.
$$
**The order $A$ is strictly suboptimal.** This excludes 48 rank words
on this band at $q=2$, including both orders of $x,e$ and all copier cases.
If $\max(y,w,c,d)\le2/3$ use the [position theorem](../third_halves/README.md).
Below use score $(\rho-1/2)/M$, with subscripts $4$ for stopping at
four votes and using the posterior favorite if undecided.

## Two changes of prefix

Put $s=\min(y,w)$, $h=\max(y,w)$, $D=\max(c,d)$ and $C=\min(c,d)$.
Test the orders
$$
 B=(x,s,h,1,D,C,e),\qquad F=(D,s,h,1,C,x,e).
$$
Bound $B_4-A_4$ by the [common-prefix calculation](../q4thirddirect/README.md#cancelling-the-common-leading-terms).
It uses $x/2\le1/4$, $y,w\ge1/2$, and no suffix restriction. It
includes the fourth copying correction of $A$. When $y\ge w$
throughout a box take the better of this bound and the insertion
bound in the same proof. Votes two and three in $B,F$ are active
because the incoming magnitude at two is at most $D/2\le s$ and
the outgoing magnitude at most $s\le h$.

Let $m_j=(12-4tj^2+t^2j^4)/16$. As in
[raising the first ability](../late_high/README.md#raising-the-first-ability),
$$
 F_4-B_4\ \ge\ m_s m_h(D^2-x^2)/16.
$$
Indeed the squared magnitude after two increases in increasing convex
order, with mean rise at least $m_s(D^2-x^2)/4$. Subtracting the
linear function of slope $m_h$ from the third voter`s second moment
leaves an increasing convex function of the squared input. With the
strongest fourth, the score is one quarter of one plus the expected
squared magnitude after three.

## Remaining gains

Use the [stopped recursion](../q4thirddirect/README.md#stopped-tails-and-replay)
to add all live gains after four. If the fourth voter copies, confirmation
leaves the incoming magnitude unchanged. Later stronger voters can still
observe. The same rule applies when the sixth voter copies in $F$ with
$x<e$.

* On $c>d$ raise the tail of $A$ to its upper endpoints by
  [sorted monotonicity](../sorted_three/README.md). On $c<d$ raise
  just $e$ by monotonicity of the last gain.
* Lower the sorted tail $D,C,e$ of $B$ to its lower endpoints.
  Keep interval arguments $C,x,e$ for $F$.

Require strict improvement, allowing omission of nonnegative future
gains of the rival. For an additional test compare an
[unstopped upper bound less first-decision losses](../third_pair/README.md#remaining-boxes)
for $A$ to rank prefixes $3456,345621,245631,235641,346521$.
Use the same raised endpoints for $A$ and sort the original ability
interval endpoints separately for the rivals. Every completion adds
nonnegative gains.

## Certificate

Run `sh n7/q2low/run.sh` at the root. Optionally append $j,m$ as
two arguments, $8\le j\le12$ and $m=0,1$. The [verifier](verify.cpp)
uses $j\le16w\le j+1$, with $m=0$ for $c\ge d$ and $m=1$ for $c\le d$.
Start $x,e\in[0,1/2]$, $y,c,d\in[1/2,1]$, $t\in[0,1]$. Intersect
with the stated order and apply the position cutoff. From depth six
try the comparisons. Otherwise bisect a longest weighted side in
$(x,y,w,c,d,e,t)$ with weights $(9,9,9,5,4,1,2)$. All cuts share
endpoints. Outward intervals use the $2^{-26}$ grid with signed
overflow traps. Unresolved guard exits fail.

The ten products took 27,212,852 visits at maximum depth 37.
[Independent joint-likelihood diagnostics](check.py) checked 1,440
score and gain bounds over 240 rational profiles, including fourth
copying thresholds and profiles with $x<e$.
