# Maximum third in a six-list with quota four

**Conclusion conditional on fresh traversals.** No defect found in
six_weakop, six_third_inc or six_thirdw. For $(x,y,1,w,c,d)$ normalized
by $M$, a maximizing list must have $x<y$, $y>2/3$ and either
$w>1/2$ or $w$ copying at every live input. These are necessary conditions,
including ties. The final exclusion of fourth-position copying needs
[six_wtail/copy](../six_wtail/copy.md) separately.

## Dependency order

* Only the antecedents of [six_positions](../six_positions/README.md)
  17,35 are needed. If $2y\le x$, delete this deterministic vote.
  Gains up to the old stopping time are unchanged and new gains
  nonnegative. Any better five-list on the retained voters could append
  $y$, contradicting maximality. Thus the shortened list would maximize
  with maximum second, impossible by [five_positions](../five_positions/README.md).
  This works for arbitrary five retained abilities by relabeling.
* Append a sufficiently weak ability via [single](../single/README.md)
  34–64. The prefix in [threshold](../positions/threshold.md) 5–9
  requires maximum fourth when $M/a_6\ge13/8$. Hence
  $\max(x,y,w,c,d)>8/13$. No six-list representative theorem is used.
* Apply weakop then third_inc. The thirdw proof only needs the first
  two antecedents, [moments](moment.md), [ordered moments](ordered_moment.md)
  and the five-list result for deletion. In particular its orientation
  test does not depend on third_inc. The appearance of the fourth-opening
  proof below concerns a standalone algebraic lemma, not its interval cover.
* [six_positions](../six_positions/README.md) 35–37, [transfer](../six_positions/transfer.md)
  9–11 and [six_thirdx](../six_thirdx/README.md) 3–5 use these conclusions.
  The 120 rank words with maximum third become 60 after increasing the
  opening. The bound on $y$ gives $M/a_6<3/2$. An informative fourth
  voter must exceed $1/2$. The remaining 60 words still require tail
  and first-voter comparisons.

## Arithmetic shared by the three proofs

Write $t=M^2$, $D(v,h)=2+tv(h-v)$,
$P(v,h)=(h+v)D/(4h)$, $K(v,h)=(h+v)/D$ on signed active
input. Both signs agree with the integrated likelihoods. At magnitude
$u\ge h$, use unit confirmation, unchanged magnitude and a zero-mass
dissent. With signed vote margin $m$ toward the posterior favorite and
$k$ votes cast, stop at $k+|m|\ge8$ or $k=6$. Sign $i$ sends
$m$ to $1+im$. The expected terminal magnitude has one-vote gain
$(h-u)_+^2/(2h)$. Direct and insertion tests use half these units.

* [bounds.cpp](../six_positions/bounds.cpp) 16–48,
  [early_two](../early_two/verify.cpp) 16–35 and
  [direct bounds](../six_positions/bounds.md). At $S=2^{26}$ take
  monotone unstopped upper scores at upper abilities and lower $t$,
  rounding $x/4$ up and the input $x/2$ for future gains down.
  Reverse endpoints for lower scores. Subtract opposite bounds on
  missed gains. Four unanimous votes lose both later gains. A tie
  after four loses none. At vote five a decision loses the last gain.
  At each mixture use the probability endpoint adverse to the bound.
  Sorting lower and upper endpoints separately encloses the ranks.
  Four-vote lower bounds need no correction. Common rivals are
  345621,245631,235641, with 346521 also in third_inc.
* [fifth.cpp](../five_positions/fifth.cpp) 8–47,
  [six_front](../six_front/verify.cpp) 22–71. Secants use
  $S=2^{24}$, signed floor by subtracting one on negative remainder
  and ceiling by negation. Products use all corners and quotients the
  sign-dependent denominator endpoints. Denominators must be positive.
  The magnitude gain's negative secant is the average of
  $(1-v/h)_+$ on the segment. It decreases in either input and
  increases in $h$, including the crossing formula with nested outward
  division. At both copies recurse on confirmation alone. Otherwise
  clip both inputs at $h$. The active output secant from differencing
  $KD$ is combined with slope 1 on copied confirmation and 0 on
  dummy dissent. Only intersect with direct differences for positive
  lower step.
* The weighted recursion carries old mass $R\le Ju$ for old input
  $u$. Child mass divided by active output is $R D^2/(4h)\le J$,
  since for $s=u/h$ we have $D\le3-s$ and
  $4-s(3-s)^2=(1-s)^2(4-s)$. Copied paths preserve the bound.
  The active confirmation slope is at most $3/(4h)$. Crossing from
  old $u\ge h$ to new $v<h$ still gives weighted slope at most
  $3J/4$ because $u(h-v)\le h(u-v)$. Thus no singularity remains at
  zero ability. The weighted change in expected future gain is the
  sum of two weighted child changes plus weighted probability change
  times the **new** child difference. At equality only confirmation
  carries positive mass.
* The positive-grid kernels use guarded products of quantities
  bounded by small multiples of $S$ (even $64S^2<2^{63}$).
  Signed interval expressions, including narrow divisors, also require
  successful trapped runs. All three drivers compile with
  $-O3$ and signed overflow trapping. Bisections share their midpoint.
  A failed progress, depth, count or division guard terminates the run.

## Weak opening

[README](../six_weakop/README.md) 3–17. Assume both openers at most
$2/3$. Magnitudes immediately before and after the strongest are
respectively at most $1/2$ and at least $1/4$. Thus for
$b=\max(w,c,d)\le1/4$ the tail copies even at equality. Prepending
$w$ increases the expected squared input to the strongest by Jensen
and strict increase of the one-ballot moment maps $H_x,H_y$, since the
initial square rises from 0 to $w^2/4$. No earlier stop is possible.
The strongest's expected magnitude is half of one plus this square.

[direct.cpp](../six_weakop/direct.cpp) 3–58 and
[mid.cpp](../six_weakop/mid.cpp) 3–9 impose $2y\ge x$ with downward
rounding of $x/2$. For $1/4\le b\le8/13$ some opener exceeds $8/13$.
With $L,H$ below and above its floored cutoff, the charts
$(H,L\cup H),(L,H)$ cover this case. For $b\ge8/13$ change the split
to $5/8$ and include $(L,L)$. Each of the three now has two charts,
$w\le13/16$ or $w\ge13/16,d\ge7/8$. Only a sole possible maximal
tail slot is tightened. All upper caps round up. Weights are
$(4,5,6,4,3,1)$ on $(x,y,w,c,d,t)$.

[swap.cpp](../six_weakop/swap.cpp) 5–45,48–93 covers
$w=z\ge13/16,d\le7/8$. Both switched votes act in both orders since
even the intervening magnitude is at most $3/4$. At input $a$ put
$X=a^2$, $T=tX$, $B_h=(2-T)^2-t^2Xh^2$,
$H_h=X+(h^2-X)(1-T)^2/B_h$. With step $\delta=1-z$,
$$
 H_1-H_z=(1-z^2)L,\quad L=4(1-T)^3/(B_1B_z).
$$
The through-four gain per step is
$(1-H_1/z-(1+z)L)/2$. The caps follow from
$B_h-4(1-T)(1-T/4)=T(1-th^2)\ge0$ and
$(1-T/2)(1-T/4)^2-(1-T)=T^2(10-T)/32\ge0$.

For signed input $u$, third output and probability secants are
$-2(1-tu^2)/(D(u,1)D(u,z))$ and $u(2-tu^2-tz)/(4z)$.
For fourth signed inputs $u,v$ difference $KD=h+u$ and
$4P=2+thu+(2u-tu^3)/h$. Since
$\Delta D=t[\bar u\delta+(\bar h-2\bar u)\Delta u]$ this gives
[secants](../six_weakop/secants.md) 7–25 including its signs.
Skip margin 4. At a crossing of $c$ with $c_L>0$, intersect
the weighted bound with the active product-rule derivative and
copied secant hull. On a copy $m=2$ stops, whereas $m=0,-2$
retain the last gain. On an active vote suppress that gain exactly
at $1+im=3$.

Split case $G_0$ uses $a\in[0,5/16]\cup[5/16,1/3]$,
agreement $G_2$ alone through $15/32$. For larger agreement
$u=x/2$ gives $u+y\ge15/16$, hence $u\ge13/48,y\ge29/48$.
Then $D(-u,y)\in[5/3,2]$, split magnitude in
$[13/96,19/80]\subset[1/8,1/4]$, and split mass at least
$(13/29)(5/12)>2/11$. Thus split-to-agreement ratio exceeds
$2/9$. The joint test covers the whole split interval by at most
four bisection levels, requiring $G_0>\lceil-9G_{2,L}/2\rceil$
in grid units when $G_{2,L}\le0$. Otherwise the earlier positive
$G_0$ bound suffices. The exact negative $G_2$ example in
[exchange](../six_weakop/exchange.md) 20–28 confirms the need
for combining histories. Weights are $(5,6,2,3,3)$.

## Increasing first pair

[verify.cpp](../six_third_inc/verify.cpp) 3–56,58–110.
For $y=rx$, $1/2<r<1$ and $x>2/3$ use the larger domain
$x\ge3/5$, $T=tx^2$, step $1-r$. Exact subtraction gives
the displayed $L,DD,DV$ in lines 33–35. All are positive since
$T,r\le1$. For $u=r^2$ define
$J=(H_1(u/4)-H_r(1/4))/(1-u)$ at scale $T$.
Independent homogenization of
$(64J-4+T[1+(1-T)u])/T^2$ gives 25 positive numerator
and 20 positive denominator coefficients. Thus the pair moment
secant is at least
$F=x^2(1+r)(1-T[1+(1-T)r^2]/4)/16$ as in
[six_fourinc](../six_fourinc/moment.md) 3–22, including the
continuous limits. The bracket decreases in $T,r$. Through three
use $F/2$.

For the fourth test take old pair outputs $u_\pm$, new $v_\pm$,
old agreement probability $Q$, slopes $s,f$ of $H_1$ at the old
agreement and split squares. Convexity and $v_-\le x/2\le u_+$
bound the cost of transferring mass to the split by slope $s$.
This yields $s F-(s-f)(1-Q)(v_-^2-u_-^2)/(1-r)$ for the
third moment secant. Lines 23–26 use monotonicity of the derivative
in $tX$ and antitonicity in $t(1-X)/(1-tX)$, independently
differentiated as in [interval](../six_sec_order/interval.md) 11–15.
For actual third output $a$ subtract the change of
$E(a-w)_+^2$ then divide by $2w$. Difference masses against
the new square and the square against old mass. Clip at $w$ for
the fourth output and add the excess secant on confirmation only.
The initialization $R D^2/(4w)$ bounds child mass/output even
on copying, where $D=2$ on confirmation. Remaining gains use the
weighted recursion above.

If $c_U\le d_L$, the reversal fallback multiplies the bound by
$1-r$ and adds the last-pair change under the new opening.
It floors this latter change at zero only at 3–1 by
[two trailer votes](../suffix/README.md) 14–32, or on ties
where the weaker voter copies. Other ties retain signed differences.
Lines 113–174 lift endpoints by four for direct tests, split each
quarter of $w$ by the two orientations of $c,d$, and use weights
$(4,3,1,2,2,1)$ on $(x,r,t,w,c,d)$. Fourth tests need $w_L\ge1/4$.
Positive secants suffice on boxes touching $r=1$ by strict rank.

## Weak fourth voter

[verify.cpp](../six_thirdw/verify.cpp) 126–205. With $2y>x$ the
minimum third output is $s=K(-K(x/2,y),1)\ge1/8$, attained
with positive probability. Hence $w$ copies everywhere iff $w\le s$.
The certificate covers $s\le w\le1/2$, using a lower bound on
$s$ from upper agreement and lower $t$. Both orientations of $x,y$
are covered below and above $\max(x,y)=1/2$. The $8/13$ lower
cut applies to $x,y,c,d$ and rounds down. Weights are
$(4,5,5,4,3,1)$. In the decreasing orientation the $2y\ge x$
trim uses original endpoints, so a possible missed tightening
cannot remove any valid point.

* Lines 5–43,152–164. Pair orientation credit is
  $3(x^2-y^2)_+/256$. Insert $h$ equal to the largest or median
  tail ability. Put $a=\min(x,y),b=\max(x,y)$,
  $A=\min(a,h),Q=\max(a,h)$. Relative to $a^2/4$ the first
  two votes $A,Q$ improve the incoming mean square by at least
  $[h^2-(1-m_Q)A^2]/4\ge m_Qh^2/4$.
  Jensen for $H_b$ and sorting the triple before the strongest
  give the extra factor $m_b/4$, with
  $m_h=3/4-th^2/4+t^2h^4/16$ decreasing in $th^2$.
  Both residual voters are tried in decreasing order. Dropping
  nonnegative confirmation gains is safe. After third margin
  $3,-1,1$ the fourth dissent margins are $-2,2,0$ respectively.
* Lines 44–66. Old third confirmation forces $w$ to copy.
  This ends unanimity or leaves margin 2. On dissent take the
  smaller upper bound from full recursion and unstopped gains
  less the missed last gain after reaching margin 2 and confirming.
  The required fourth sign is dissent after initial agreement,
  confirmation after initial split.
* Lines 67–122. When $c_L\ge1/2$ and $2x_L\ge w_U$ prepend $w$.
  By [ordered moments](ordered_moment.md) for $y,1$ and Jensen,
  the new square through four exceeds the old through three by
  at least $m_1m_ym_x w^2/4$. Old fourth increments only after
  dissent and by at most $(w^2-v^2)_+/4$. Multiply score by $4c$.
  For fourth output $Z$ start from $c^2+E Z^2$, subtract
  $(Z-c)^2$ on decisions and $(Z-c)_+^2$ otherwise, then add
  $4c$ times the live last gain. Only confirmations can incur a
  loss since the other outputs are at most $1/2$. The old bound
  uses nearest endpoint distance for lost gains at decision,
  new uses farthest. Margins $2,-2$ suppress opposite signs.

At $w\le s$ deletion can lose nothing. Put
$U=K(x/2,y), V=K(-x/2,y),q=K(U,1),b_-=K(-V,1)$.
The copy stops unanimity and suppresses $d$ after an initial split
and a confirmation by $c$. Thus deletion is neutral exactly when
$c\le q$ and $d$ does not exceed the confirmation magnitude of
$c$ at $b_-$, taking $b_-$ itself on copying. At a maximum,
the remaining five-list must maximize and hence be 34652,35642
or 45632 after relabeling, by [five_last](../five_last/README.md)
3–8. To conclude $w,d$ are the two weakest as in
[prepend](../six_positions/prepend.md) 11–16 one also uses
rank separation: $x,y,1$ are informative and $c$ is informative
since $c\le s$ would force $d<c$ to copy too, leaving only three
informative voters. The ordering within the deleted list alone
does not locate $w$.

## Evidence

Run `.venv/bin/python3 -B n7/audit/six_third.py --symbols tmp/n7/independent_audit/sym01`.
Passed 20 identities, 45 positive coefficients, 216 exact profiles,
120 rank words and both symbolic transcript checks. The latter
pin the two original logs separately because sym01 lacks log hashes.
The two-ballot convexity tensor has its own independent verifier
in [ordered_moment](ordered_moment.md).

Pending at review time are the three full01 jobs. Append
`--replay tmp/n7/independent_audit/full01` to check source, drivers,
logs and all 24 traversal records. The point checks do not establish
the uniform inequalities without those jobs.
