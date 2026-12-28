# Six observations at quota four, maximum first, fifth or sixth

**No reduction or implementation defect found.** All exclusions are
strict. Their numerical proofs require the four central drivers listed
below. This audit covers the extra restricted second-place exchange
in six_front/active. The remaining second-place proof is separate.

## Dependencies and conventions

In units of $M=a_7$ let $t=M^2$, $D(u,h)=2+tu(h-u)$,
$K(u,h)=(h+u)/D$, $P(u,h)=(h+u)D/(4h)$. For magnitude $v<h$
use signed inputs $u=iv$, $i=\pm1$. Otherwise use unit confirmation
with magnitude $v$ and dummy dissent of probability zero.
From $k$ votes with signed margin $m$ toward the current favorite,
update to $1+im$ and stop once $k+|m|\ge8$ or at six votes.
The expectation of $2v$ at stopping is $4(\rho-1/2)/M$.
Its increment is $g_h(v)=(h-v)_+^2/h$. The front exchange and
direct tests respectively use half and a quarter of this score.

* [single](../single/README.md) 34–64 extends **each** six-list
  maximizer by a sufficiently weak voter. Therefore earlier seven-voter
  ratio exclusions apply even if a six-list maximizer has copies.
  Only [early_lower/first](../early_lower/first.md) 3–5,
  [early_close](../early_close/README.md) 3–11 and
  [late_lower/fifth](../late_lower/fifth.md) 3–5 are needed here.
  They precede the six-list classification.
* For direct tests use [bounds.cpp](../six_positions/bounds.cpp)
  16–48. Sort endpoints separately to enclose order statistics.
  Bound the unstopped score above by upper abilities, lower scale and
  upward rounding of the initial contribution, with downward rounding
  of the incoming magnitude for future gains. Reverse endpoints for
  lower scores. Subtract opposite bounds on omitted gains after
  unanimity at four or a decision at five. A tie after four loses
  nothing. The mixture takes the adverse probability endpoint.
  See [shared arithmetic](six_third.md) for both these kernels and
  the weighted continuation, independently checked there.
* [fifth.cpp](../five_positions/fifth.cpp) 8–53 uses signed fixed
  point $S=2^{24}$ with product extrema, positive denominators and
  negative remainder correction for floor. Ceiling negates floor.
  Active confirmation magnitude increases in $v,h$, decreases in $t$.
  Dissent magnitude decreases in $v$, increases in $h,t$. Dissent
  probability decreases in $v,t$ and increases in $h$. These follow
  by differentiating $K,P$ on the active region. Use corner values
  with zero dissent as a lower endpoint when $v=h$ is possible.
  Direct tests use $2^{26}$ by exact lift where needed. The guard
  against nonpositive denominators, checked interval intersections,
  depth and visit limits, and signed overflow trapping must all
  survive fresh runs. The proofs do not assume floating-point rounding.

## First position

[six_front](../six_front/README.md) 5–13. For $(1,x,z,w,c,d)$,
if $x<1/2$ defer all initial followers of ability at most $1/2$
until the first higher ability comes second. Deletion leaves the
likelihood process unchanged up to the old stop and can only add
observations. Reappend the removed abilities. If no higher follower
exists, moving $x$ ahead of the strongest improves expected magnitude
from $1/2$ to $1/2+x^2/8$. Thus it suffices to exclude $x\ge1/2$.
For the two largest remaining abilities $p>q$ in $M$ units,
optimality implies $p>8/9$. It also implies $q>2/7$, since
$p>8/9$ gives $2/7\le\min(p/2,2/5,2p/7+(1-p)/2)$, a lower
bound for the early_close cutoff after multiplying by $p$.
[direct.hpp](../six_front/direct.hpp) 3–33 counts possible slots by
integer cross-products, contracts a sole candidate for $p$ using
floor, then tries 345621 through four or six, 346521, 245631, 235641.

[verify.cpp](../six_front/verify.cpp) 73–108 and
[ascending.cpp](../six_front/ascending.cpp) 5–67 split the two
orientations of $c,d$ with weak closure. Weights on $(x,t,z,w,c,d)$
are $(2,1,3,3,2,1)$ and children share the midpoint.
For $(1,x)$ versus $(x,1)$ let the agreement probabilities be
$Q,P$, the agreement magnitudes $V,U$ and split magnitudes $f,b$.
Divide new minus old by $\delta=1-x$. The **corrected** opening term
is
$$
 \frac{1/2+x^2/8-x/2-1/(8x)}{\delta}
 =\frac{3-x-1/x}{8}.
$$
It increases, justifying evaluation at the left endpoint in both
drivers. With $A,E$ the respective gains after agreement and split,
the remaining change is
$P\dot A+(1-Q)\dot E+[(Q-P)/\delta](E(b)-A(V))$.
The three opening secants were also checked in
[six_third.py](six_third.py). At $x=1/2$, $1-Q=f=0$.
The initialization $(1-Q)/f=D(-1/2,x)^2/(4x)$ is interpreted
by its continuous extension. At $x=1$ the secants have limits.

Lines 22–71 propagate the old-mass-weighted change. The negative
gain secant averages $(1-v/h)_+$, so use lower magnitudes and
higher ability for its upper bound. If the path weight satisfies
$R\le Jv$, both active children satisfy the same inequality by
$s(3-s)^2\le4$ for $s=v/h$. Probability slopes times mass are
bounded by $3J/4$ even across clipping. For an old copy $v\ge h$
and new activity $v'<h$, use $v(h-v')\le h(v-v')$.
Add the two weighted child changes and probability change times
the new child difference. On copied segments the confirmation slope
is 1, dummy dissent slope 0. The ascending fallback uses
$\delta$ times the bound plus a last-pair reversal under the new
opening. After four votes suppress terminal gain on sign $i$ with
$1+im=3$. Use a zero floor on reversal only at 3–1 by
[two trailer votes](../suffix/README.md) 14–32 or on ties where
$c$ surely copies. Other ties keep the signed change.

## Restricted exchange out of second place

[active.md](../six_front/active.md) 5–9,19–44 and
[active.cpp](../six_front/active.cpp) 5–60. For $(x,1,z,w,c,d)$
assume $K(x/2,1)\le z\le7/8$, $\max(x,z)\ge5/6$ and
$w,c,d\le3/8$. Put $r=\min(x,z), b=\max(x,z)$,
$X=x^2/4,\lambda=(x-r)/(1-z)$. The competing prefix is
$(r,b,1)$. The old third vote acts on both paths, allowing the
active limit at copying equality. New second and third act as well.
Write $M_h(X)=X+(h^2-X)(1-tX)^2/B_h$ on activity,
$B_h=(2-tX)^2-t^2h^2X$. Differencing the expected magnitudes gives
$$
 \frac12\left[1-\frac{M_1(X)}z
 -\frac{M_1(X)-M_b(X)+M_b(X)-M_b(r^2/4)}{1-z}\right].
$$
The two costs inside the quotient after division are
$(1-\lambda)(1+b)L$ and at most
$\lambda(x+z)M_b'(X)/4$, where $L=4(1-tX)^3/(B_1B_b)$.
This uses $1-b=(1-\lambda)(1-z)$ and convexity. At
$T=tX$ the caps $M_1\le X+(1-X)/4$, $L\le(1-T/2)/4$
follow from $B_h\ge4(1-T)(1-T/4)$ and
$(1-T/2)(1-T/4)^2-(1-T)=T^2(10-T)/32$.
The derivative decreases with $k=t(b^2-X)/(1-T)$ at fixed $T$
and equals $(3+T)/4$ at $k=0$. Convexity permits upper input.

For old and new signed inputs $u,v$ and abilities $a,b$,
$$
 \Delta D=t[(u+v)\Delta h+(a+b-2u-2v)\Delta u]/2,\quad
 4P=2+thu+u(2-tu^2)/h.
$$
Use the product difference of $KD=h+u$ and the exact $P$
difference checked by the script. Ability secants are
$\lambda-1,1$, initial input secant $-\lambda/2$.
Intersections with direct differences are valid since $1-z\ge1/8$.
Paired path mass $p=qP(V,z)$ starts the weighted recursion at
$J=qD(V,z)^2/(4z)$, even on zero dissent. Margins are $1,3,-1$
for split, unanimity and agreement followed by dissent.
Lines 64–80 cover $x\le z$ with $x\in[0,1],z\ge\lfloor5S/6\rfloor/S$
and $x\ge z$ with $x=z+\lambda(1-z)$, $\lambda\in[0,1]$ and
$z\ge5/8$ since $K(5/12,1)|_{t=1}=204/323>5/8$.
The activation trim uses the lower endpoint. No tail ordering enters.
See [six_positions](../six_positions/README.md) 27–31 for its limited use.

## Sixth position

[six_late](../six_late/README.md) 16–36 compares $(w,e,1)$ to
$(1,e,w)$ after three votes. Let $A,B,C$ denote the conditional
changes divided by $1-w$ for margins $1,-1,3$. An opening split
can only give $A$. On agreement magnitude $r$, a copying third
gives $C$ alone. Otherwise with third ability $z$ and confirmation
magnitude $h$,
$$
 P(-r,z)/P(r,z)\le(z-r)/(z+r)\le(1-r)/(1+r)
 \le\min(1,(1-h)/h).
$$
Indeed $h\le(1+r)/2$. Thus $A>0,B>-L,C>L\min(1,(1-h)/h)$
suffice. Here $L=1/10$ below $w=1/2$ and $19/100$ above or at it.
Inputs to $A,C$ are at most $7/8$ and to $B$ at most $1/2$.

[sixth.cpp](../six_late/sixth.cpp) 65–189. At vote five let
$F,G,H$ count its gain and the last gain on both signs, dissent
only or confirmation only respectively. The fourth-vote children
for $A,B,C$ are $(G,F),(F,G),(0,H)$. Hence copying at five
leaves the last gain for $F,H$ only. With old terminal ability 1,
$F_1(v)=1-2v+M_e(v^2)$ and on activity
$G_1(v)=P(-v,e)(1+K(-v,e))^2$. This proves the monotone endpoints
in old via [moment](moment.md), including zero increment on copying.

* Use direct differences on fourth copies. On activity the
  magnitude and confirmation probability changes divided by $1-w$
  are $d=2(1-tu^2)/(D(\pm u,w)D(\pm u,1))$ and
  $-Q=-u[2-t(w+u^2)]/(4w)$. Thus for new children $f,g$ add
  $Q(g-f)$ to the fourth-gain secant $\ell_w(u)$, then subtract
  old-probability-weighted continuation losses. Here
  $\ell_w(u)=1-u^2/w$ for $u\le w$ and $(1-u)^2/(1-w)$ otherwise,
  decreasing in $u$ and increasing in $w$, with limit 1 at $(0,0)$.
* Split each loss into a last-ability change at the new input $V$
  using $\ell_w$, and input change from $v$ to $V$ at terminal 1.
  For $F$ the negative slope is bounded by
  $2-(v+V)[(12-4te^2+t^2e^4)/16+9tv^2/32]$.
  The active curvature formula verified independently gives
  $M_e''\ge9t/32$ since $k^3+16-8k\ge9$ for $0\le k\le1$.
  The bracket stays below 1 through $15/16$, so copying portions
  cause no problem. Pure copying uses derivative 1 for $M_e$.
* For $G$ the active negative secant through $\min(V,e)$ is
  exactly [lines 94–101](../six_late/README.md). Both positive
  parts in the subtracted term are justified on activity, in
  particular $2+t(ab-e(a+b)-e^2)\ge2-2te^2$. The clipped remainder
  has zero slope. Below $e_L=1/64$ this branch uses a direct
  bound or fails for subdivision. The large sentinel cannot pass
  the $100S$ guard. For $H$ drop the nonpositive term from
  differentiating the confirmation mass and use $0\le K_v\le1$
  for confirmation. On copying use $2(1-v)$. Mixed boxes retain
  the worse bound.
* Lines 23–60 also use an active $A$ corner
  $u\le1/4,w\ge3/4,e\ge5/8$. Fourth outputs are at most $5/8$
  and $1/2$. Successive confirmations stop, all other fifth outputs
  are at most $3/4$. Thus the live terminal acts even at the
  limiting equality. The script checks both the $Y$ difference and
  the squared-input secant of $M_e$ used for $Z$ in
  [lines 113–142](../six_late/README.md). The remaining mass
  term is $-Q(Y_{\rm old}-Z_{\rm old})$. Interval forward derivatives
  include the quotient rule $(a'-cb')/b$ for $c=a/b$. Integrating
  on the midpoint segment gives the lower score bound.
* Lines 180–210 cover both closed halves of $w$, all $e,t$ and
  the three indicated input ranges. Use the upper target at the
  lower $u$ endpoint for $C$. The upper half supplies the $19/100$
  test at equality. Mixed fourth cells check both restrictions.
  Midpoint weights $(4,3,3,1)$ preserve coverage.

## Fifth position

[fifth.md](../six_late/fifth.md) 5–39 swaps $(w,1,e)$ to $(1,w,e)$.
With agreement and split magnitudes $r,s$ and agreement mass $P$,
$s\le\min(r,1/2)$ and $(1-P)/P\le s/r$ since
$P(u,h)=K(u,h)D(u,h)^2/(4h)$ and the confirmation denominator
is larger. On copying the split weight vanishes. With $I,J$ the
conditional changes after agreement and split, the sweep proves
$rI>\max(0,-sJ)$ for $r\ge3/16$. Below it, $I>\max(0,-J)$
suffices for $w\le3/8$, and $5I>\max(0,-J)$ for $P\ge5/6$.

[fifth.cpp](../six_late/fifth.cpp) 23–166 implements the conditional
changes through three signs as follows.

* Old fourth copying. Unit confirmation sees the same continuation
  in both orders for $A,B$. In $A$, unit dissent allows an extra
  observation before the live last ballot, nonnegative by convexity
  of the one-ballot value. For $B,C$ a new unit dissent requires
  respectively dissent and confirmation by $w$ to keep the last vote
  live. The script checks the resulting signed formulas at copying
  and equality. Mixed fourth intervals take the smaller bound.
* Old fourth active. For $A,B$ compare both scores through five
  with the unit vote alone. This gives the new expected $g_w$
  minus old moment increment. The alternative rearranges
  $(w+M_1/w-1-M_w)/(1-w)$ and subtracts the expected
  $(V-w)_+^2/[w(1-w)]$. The factor
  $(1-a)^3/[4-(4+th^2)a+a^2]^2$ decreases for $0\le a<1$
  by derivative sign $(a+2)(a+th^2-2)$. When $w_U=1$ the
  required $w_L\ge15/16$ guarantees zero correction.
  For $C$ only dissent reaches five. Its extra term is
  $Qg_w(V_-)-p_-[\ell_w(V_-)+(2-v_--V_-)d_-]$.
* The live sixth paths after two signs are $+-,--,-+$ for $A$,
  $+-,--,++$ for $B$, and $-+$ alone for $C$. For old/new
  final inputs $k,K'$ and masses $m,M'$, difference $KD$ and
  $4P$ as checked in the script. Use analytic secants on activity
  for $w_L>1/8$. Otherwise divide directly with $w_U<1$.
  The fifth copy sends confirmation to the unchanged input,
  dissent mass to zero. On a second confirmation sign, the joint
  same-side probability increases by [suffix](../suffix/README.md)
  24–32,63–75, justifying the nonnegative intersection.
* The path correction is
  $\dot m g_e(k)-M'\dot k\,2\int_0^1(1-[(1-s)k+sK']/e)_+\,ds$.
  Each unsigned factor is increasing in $e$ and decreasing in
  either input. If $K'\le k$, checking each slab's two endpoints
  suffices. Below $k$ the undivided difference increases, above
  $k$ its derivative is
  $M'-m+(mk^2-M'K'^2)/e^2$, nonnegative for $M'\ge m$,
  decreasing otherwise. For uncertain ordering line 67 uses
  the lower $e$ for positive terms and upper for negative terms,
  also in the direct bound. At zero ability the gain vanishes.

Lines 170–243 use eight closed $w$ panels, split $(w,t)$ with
weights $(4,1)$, 16 equal $e$ slabs, and $n=32,64,128,256,512$
for successive depth bands. The sparse minima have $7n/8$ input
cells and at most nine used levels. For the integer half-open
index range $[i,h)$ with $h-i>0$, the first and last blocks of
length $2^{\lfloor\log_2(h-i)\rfloor}$ cover it. Their underlying
real cells are closed. The cap at $7/8$ follows from the physical
third-output bound. Equal input and third-ability bins union copying
and activity. Running split losses include the current cell up
through $1/2$. Higher agreement cells need no further splits.
Cells starting at $3/16$ enforce the high-$r$ test, and at
$w=3/8$ the lower panel supplies the stronger low-$r$ test.
The first row only passes for strictly positive $I$ because the
accumulated adverse loss starts at zero.

Finally [residual](../six_positions/fifth.cpp) 2–51 uses
$a_7/a_6<6/5$ after the earlier ratio exclusion. Thus
$r\le3/16,P\le5/6,w\ge3/8$ and the second vote acts.
Both openers are at most $3/8$ since $r\ge\max(x,y)/2$.
The cuts $y\ge3x/4$ and $x/2+y\le(3/16)(2+ty^2/4)$ follow
from $P\ge1/2+x/(4y)$ and the quadratic maximum.
Integer truncation in lower or subtracted bounds only widens.
A sole feasible member of $z,w,e$ for the $5/6$ threshold is
tightened downward to its floor. Compare 345621 and 346521.
For the prefix 34562 any stop through four is unanimous with
output at least $1/2$. Rank 2 is at most $3/8$, so its lost gain
is zero. This justifies the uncorrected five-vote lower bound.
Closed subdivisions use weights $(2,3,5,6,5,1)$.

## Verification

`.venv/bin/python3 -B n7/audit/six_positions.py` passed 22 identities,
134,106 table ranges, 594 sixth-position comparisons, 540 fifth-position
comparisons, 279 copying cases and five exact obstructions to stronger
rules. Point checks are diagnostic. Full01 jobs six_front/run,
six_front/active, six_late/run and six_positions/run were pending
at review. Append `--replay tmp/n7/independent_audit/full01` for
the 19 relevant traversal records. The second-position batch in
the last driver is outside this review.
