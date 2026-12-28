# Sole weak voter, maximum third

**Scope.** No analytic or implementation defect found. With ranks 0–6,
$q=1$ means only rank 0 is at most $M/2$. The antecedents
[one weak](../positions/one_weak.md) 8–20, [third pair](third_pair.md),
[last pair](../suffix/README.md) (5–11,24–32) and
[position cut](../third_halves/README.md) give high second and fourth,
$d>e$ in the last pair for full informativeness, and a nonmaximum
above $2M/3$. Sorting the last pair weakly suffices for arbitrary optima.
Fixing rank 0 first or fifth and 6 third leaves $5!/2=60$ words each.
The opener exclusion also covers all 60 reversed last pairs by weak
sorting. The fifth exclusion is for **fully informative** optima only.
Use [copiers](../six_positions/seven.md) (3–18) for existence of another
representative, [all slots](../six_all/slots.md) for inherited ties.
The rank-0-last branch still needs its own comparisons.

## Rank 0 first

In $M$ units put $t=M^2$, $D=2+ts(h-s)$, $K(s,h)=(h+s)/D$,
$P(s,h)=(h+s)D/(4h)$. At magnitude $v<h$ use $s=\pm v$.
Each sign $i$ changes favorite-relative margin $m$ to $1+im$.
At $k+|m|\ge8$ stop. The expected terminal $2v$ gives
$F=4(\rho-1/2)/M$. Summing over signs gives one-step increment
$(h-v)_+^2/h$, and squared-magnitude increment on activity
$$J=HU/B,\qquad X=v^2,\ H=h^2-X,\ U=1-tX,\ R=tH/U,\ B=4-RtX.$$
Differentiation gives $J_h=8hU/B^2$,
$J_v=2vU[R(R-tX)/B^2-(1+R)/B]$ and
$J_t=-2HX(2-R)/B^2$. Here $0\le R\le1$, $B\ge3$.

* [q1third/verify.cpp](../q1third/verify.cpp) 7–46,
  [q2open/verify.cpp](../q2open/verify.cpp) 15–26,
  [old.hpp](../q2open/old.hpp) 8–56. Compute the center by gains.
  For $(x,y,1,w,c,d,e)$ start the second moment at $x^2/4$.
  Both following votes act. Through four use
  $w-1+E[Z^2-(Z-w)_+^2]/w$ for $F-1$, where $Z$ is the third output.
  The correction has partials $-2p,p(2+p)$ for $p=(Z-w)_+/w$.
  A fourth copy can leave a live 3–1 history with $c>Z$.
  The copied continuation uses $Z$ and unit confirmation mass.
* [u7xy](../u7xy/verify.cpp) 5–44 and
  [u3weak](../u3weak/verify.cpp) 18–59. Rival second always acts,
  rival third can copy, fourth is strongest. On copying omit $J$,
  retain the settled or live confirmation branch. At votes five and
  six a copy also permits later activity. Propagate each probability
  derivative times its two child values' difference, plus their weighted
  derivatives. A last gain has partials $-2r,r(2-r)$,
  $r=(1-v/h)_+$. These stay bounded down to zero terminal ability.
  Impossible dissent has vanishing mass at equality, confirmation
  tends to copying. Thus the hull of one-sided derivatives bounds each
  segment by piecewise integration.
* Midpoint ranks $a,b,f,g,h$ of $y,w,c,d,e$ select the four
  permutations in [q1third](../q1third/README.md) 18–28. They stay
  fixed. The old gradient skips slot three, new skips four and sends
  slot seven to $x$. The lower midpoint gap plus each variation's
  lower endpoint must exceed zero. For $x_L\ge3/8,w_L\ge7/8$
  also integrate $(\partial_4 F)_L-(\partial_3 F)_U$ on
  $(1-s,w+s)$, $0\le s\le1-w$. First three magnitudes are at most
  $1/4,5/8,13/16$. Both moving votes act, their partials are independent.
  Positive bracket suffices since $w<1$ even on the top panel.
* Lines 51–88 cover $8x\in[i,i+1]$, $8w\in[j,j+1]$,
  $0\le i<4$, $4\le j<8$, other high slots in $[1/2,1]$,
  $t\in[0,1]$. Retain $d\ge e$ and prune only when all potentially
  largest high upper endpoints are at most $\lfloor2S/3\rfloor$.
  Test from depth three. Adverse variation or weighted width selects
  the split, both children include its checked interior midpoint.

## Rank 0 fifth

For $(x,y,1,w,a,c,e)$ now $a\le1/2<e<c$.
[suffix_all](../suffix_all/README.md) 11–27 requires $15e<7a+8c$
and a positive-mass tied state below $a$ under full informativeness.
Equality in spacing already permits strict improvement. After opening
split put $m=K(-x/2,y)$, $s=K(m,1)$, $d=K(-m,1)$.
Then $d<1/2<s<3/4$. The least tied input is $K(-s,w)$ for
$s<w$ and $K(-d,w)$ otherwise. At equality dissent disappears.
Opening agreement gives ties at least $w/2$. Require $a$ strictly
larger, allowing weak cuts or zero on ambiguous boxes. For
$w\ge7/8$ this implies $a>1/16$.

The exact reuse is [q2_six](q2_six.md) **kernels**, without assuming
the two-weak rank conclusions.

* [Low](../q1fifth/verify.cpp) 4–14 sets mode 1 in
  [q2sixlow](../q2sixlow/verify.cpp) 7–24,30–51,54–99,102–124.
  Three fourth-voter eighths from $1/2$ to $7/8$, split $a$ at $1/16$,
  high $e$ across $[1/2,1]$. Direct bound uses the stopped correction
  in [third_pair](third_pair.md) and rank prefixes 3456, 345621,
  245631, 235641, 346521. Raising incumbent $e$ is safe by last-gain
  monotonicity even past $c$. Rank endpoints use the original $e$.
  Below $1/16$ this test alone is needed. Otherwise the nine fixed
  rivals of [low comparison](../q2sixlow/README.md) 49–62 have
  $L=e,D=a$. The high midpoint sort uses only $x,y,w,c$.
  Incumbent fourth copying forces a fifth copy and decision if live.
  Strongest-third centered rivals require fourth at least $7/8$.
* [High](../q1fifth/high.cpp) 4–33 covers $16x$ from 8 to 16 in
  unit panels and $w\in[7/8,1]$. The spacing cut discards only
  $15e_L\ge7a_U+8c_U$. Propagation retains the weak closure.
  [q2sixhigh](../q2sixhigh/verify.cpp) 61–69 uses
  [increasing openings](../seven_thirdinc/README.md) only where
  $x\ge2/3$ is proved. Lines 146–175 try sorting for
  $c_U\le13/16$, $\theta=tc^2\le3/4$, exchange for
  $w_U>31/32,c_U\le3/4$, then three midpoint rivals. Exchange
  (78–99) uses the through-four secant checked in q2_six and
  differentiates remaining gains from vote four. Third output is
  strictly below $7/8$ in every high-fourth strongest-third use of
  [acb.cpp](../v3third/acb.cpp) 7–45. Omission of a live fourth
  copy there is safe. Strongest-fourth rivals use the clipped tree.

### Why a high last voter is allowed

For the sorting test divide the descending improvement by $M(c-a)/4$.
[q2sixhigh](../q2sixhigh/verify.cpp) 4–52,102–143,
[suffix.hpp](../v3b0/suffix.hpp) 4–15,40–79 and
[v3late](../v3late/README.md) 54–98 give the following transfer.

* Tie with $r\ge a$ uses zero. Below $a$, first improve to
  $(e,c,a)$ by suffix_all, then compare $(c,e,a)$ to that order
  with $b=e/c$, $z=r/e$. Dropping $(c-e)/(c-a)\le1$ from
  $(z^2-4)/16-1/64<0$ weakens the bound. The clipping secants,
  tangent and concavity between consecutive knots use $b\in[1/16,1]$,
  $\theta\le3/4$, including $\theta b^2>1/4$. In particular the
  active $D\ge1/2$ and the normalized clipping excess
  $(K(u,1)-b)_+/(1-b)$ for $0\le u\le b$ is at most
  $(1-\theta u^2)/D(u,1)$ by replacing $b$ with $u$. This avoids
  singular division at the upper face.
* For 3–1, descending weakly beats $(c,a,e)$ by last-pair sorting.
  Compare the latter to the original. With $b=a/c$, signed input
  $u=ir/c$, $i=1$ for trailer favorite, $-1$ for leader favorite,
  on $r<a$ write $k=K(u,1),v=K(u,b)$ at scale $\theta$.
  Probability and bias mass of successive trailer votes increase
  under the exchange [suffix](../suffix/README.md) 76–118.
  If $k\ge b$, sorted output $k\le K(v,1)$ since $k\le1/2$
  for negative input, $v\ge u$ otherwise. Terminal gain cannot fall.
  For $k<b$ the supporting slope at $K(v,1)$ has magnitude at
  most $2(1-K(v,1))$ since $e/c\le1$. Thus the enlarged penalty
  of the conditional verifier suffices. Use the positive part of
  $(6-4iz-2z^2)/16-\theta z/d_i-1/64$, $z=r/a$,
  $d_+=3,d_-=2$. For $r\ge a$ retain zero for trailer or the
  capped leader bound. Concavity before positive part justifies endpoint
  minima. Boxes crossing copying include both bounds or use zero.
  A strict positive lower weighted sum is required.

## Evidence and replay dependency

Run `.venv/bin/python3 -B n7/audit/q1_fifth.py`. Passed 17 identities,
41 exact directional derivatives, 810 conditional comparisons (495
above the quarter restriction) and 120 words. Pointwise tests check
the extension independently. Uniformity still requires fresh traversals.
Both drivers use trapped integer arithmetic with $S=2^{26}$ and
inherited outward operations [early_two](../early_two/verify.cpp)
12–54 as in q2_six. The separate $2^{24}$ scale in the included
opening reversal helper is unused. Products of unscaled
small constants and endpoints fit signed 64 bits. Midpoints, depth
and visit guards fail closed. The [fifth driver](../q1fifth/run.sh)
17–23 rebuilds all three conditional tests before the two covers.
Pending at review time are the central q1third and q1fifth receipts.
Check using `--replay tmp/n7/independent_audit/full01` on the command
above (16 opener panels, six low, eight high, three conditional).
