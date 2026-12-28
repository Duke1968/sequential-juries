# Intermediate fifth voter in the four-order reductions

[Independent checker](ratio_b.py) passed with
`.venv/bin/python3 -B n7/audit/ratio_b.py`.
It verifies the secants, signs and rank masks, probes 972 first–sixth
costs and 131 opening rows using local compiled functions, and checks
280 conditional minima against independent exact absolute-sign trees.
Two latter cases needed an interior stationary comparison.
The continuous estimates require the full interval traversals.

## Use and proof order

Write $p=a_6,\ C=a_7/p,\ t=p^2$, with abilities in units of $p$.
For $C\ge2$ use [the earlier reduction](first_sixth.md), including
[first_b](../first_b/README.md), [high](../first_b/high.md) and
[low_b](../low_b/README.md) on $[2,5/2]$.
For $C\in[7/4,2]$ or $[13/8,7/4]$ the ordered prefix, exclusion of
small $y$ outside the uniform tie, two-suffix reduction, and
first_d and second_d exchanges for the relevant range precede the
applications in [four §1](../four/README.md) and
[four_close](../four_close/README.md).

* For $x,y,1,C$ and remaining $a<b<c$, a winning $cba$ requires
  $x>b$. For $bca$ first require $y>c$. Write $r_0$ for the
  minimum tied magnitude. If $b\le r_0$, [suffix](suffix_base.md)
  makes $cba$ at least as good. For $b>r_0$ and $x<b$ the strict
  first–sixth exchange below applies, even when $x<a$.
  Hence all winning prefixes have $b<x<y$.
* This leaves 3456, 2456 and 2356. The first keeps both suffixes.
  At 2356 the second exchange excludes $bca$. At 2456,
  $b<x<c<y$. If $b>r_0$, the high exchange excludes $bca$ for
  $b/c\ge17/20$, and the low comparison excludes it for
  $b/c\le17/20$. Thus a tied win there requires $b$ to copy at
  all ties. Additional equality tests at 3–1 and 2–2 still apply.
  No choice of order depends on the realized history.

## First–sixth comparison

[Below](../first_b_below/README.md) and [close](../first_b_close/README.md)
both replace $x,y,1,C,b,c,a$ by $c,y,1,C,b,x,a$. Set
$X=x/c,\ \delta=c-x,\ \beta=b/c,\ T=tc^2$. Use the scaled score
$4C[(\rho-1/2)/p-C/4]$, dividing changes by $c\delta$.
Through four the score is the squared moment entering $C$. For
the opening variable in $[x,c]$, voter two's confirmation probability
and larger magnitude increase. In differentiating the mean of the
unit moment replace the secant and upper slope by the lower endpoint
slope, leaving its negative coefficient unchanged. [Moment](moment.md)
therefore gives improvement at least
$(1+X)(3-ty^2)(3-t)/64$. Below uses the weaker $(1+X)(3-t)^2/64$.

For signs $I,j,e$ at votes two through four, the absolute signs are
$I,Ij,Ije$. Omit only the stopped all-positive history, except that
below/high can also drop $j=e=+$, since
$K(1/2,7/4)\ge(7/4+1/2)/(2+(16/49)(3/4))>1$.
On ties retain both fifth signs, then sixth dissent. On 3–1 retain
only the trailer, then confirmation. Thus the retained sixth sign
is $i=-eI$ and if $i=+$ the fifth sign is $j$ for fourth dissent,
minus for fourth confirmation. Explicit tally enumeration checks
the masks including impossible paths.

For the suffix use **old minus new**. The script checks the $K,P$
secants and the derivative bounds. With $u$ entering vote four,
$k=K(eu,C)$, $W=CP(eu,C)=kD(eu,C)^2/4$, the product rule gives
$F=(p_0W-p_1W_1)/\delta$ as implemented. For $q=\min(k,b)$ the
slope $\theta$ of clipping gives
$(b-k)_+-(b-k_1)_+=\delta\theta\Delta k$. Thus the signed fifth
loss uses $F(b-k)_+^2+p_1W_1\theta\Delta k[(b-k)_++(b-k_1)_+]$
divided by $bc$. A confirming fifth magnitude must restore $k-q$.
A dissent at $k\ge b$ has zero old mass. At $k\ge c$ all old
gains vanish, so zero suffices. At uncertain cutoffs include zero.

Using the old and new fifth outputs $r,s$ and weights $m,n$
of below §2, $n=m-(1-X)f$. Set $z=r/c,\ w=\min(1,s/x)$,
$\eta=(xw-r)/\delta\le\gamma=(s-r)/\delta$.
The sixth identity gives the bound
$m[1-zw+\gamma(2-z-w)]+fX(1-w)^2$ since $2-z-w\ge0$.
For the retained probability difference $L$ in below §3 substitute
$\gamma$ for $\eta$ for dissent. Its coefficient has sign
$2+T(1-z^2)-Tw(z+Xw)>0$. For confirmation equality holds on
activity, while on a copy $L\le0$.

The old sixth magnitude $h$ is at least the matched new $g$ at
positive new weight. On an informative new vote the ability
derivative minus the adverse prior change gives the positive bound
$2(1-T)/(2+T/4)^2-\lambda|\gamma|$. Here
$|\gamma|\le\lambda^2/4$ by two opening slopes, the fourth
slope at most $1/2$, and the fifth clipped update, which is
1-Lipschitz. Use $\lambda=13/16$ close, since the negative-prior
derivative is at most $1/D\le169/210$ and the positive-prior
one at most $(1+t)/2$. Below can use $3/4$ or $7/8$. The exact
active output secant in below §3 improves this bound.
On new copying, a retained dissent has zero weight. With retained
confirmation and $e=-$, $I=+$ and fifth sign $j$ give $s\le r$.
For $e=+$ the fifth sign is minus, so $s\le b/2\le c/2\le h$.

Consequently any positive seventh loss increases with $a$, by
factoring out the old gain and using the decreasing ratio
$(a-g)/(a-h)$ for $a>h$. Raising $a$ to $b$ and expanding the
new square retains the nonpositive quadratic correction in below
§3. A new copying confirmation uses zero output improvement.
The standalone bound dropping the new gain is used only if
$X_{\rm hi}<1$. Cases $r\ge c$ give zero upper bound for the
remaining loss.

**Below/high alternative.** [first_d_below §1](../first_d_below/README.md)
supplies convexity of $H(v)+tv^2/10$ independently of the sixth
voter. In its curvature routine lines 72–90, the checked identity
for $J''$ and $(P K)''=1/2$ give the three signed terms. Possible
inactivity includes zero and the first derivative joins zero.
The root covers $v\le3/4,\ t\le16/49,\ C\in[7/4,2],\ b\ge7/16$.
The tangent at the larger opening magnitude gets at least the
smaller of its own weighted movement and the movement of mean
magnitude, since the lower tangent slope lies between zero and
the upper one. Subtracting the quadratic gives the base
$(1+X)(3-t)(3-1.4t)/64$ in [high.cpp](../first_b_below/high.cpp)
152–167. The derivative sum differentiates $J$ with its signed
argument, and taking the positive part uses convex evenness.
This alternative compares only the losses through six and seven.

**Close/high refinement.** [high.cpp](../first_b_close/high.cpp)
133–163 uses one partition of $a/c$ at $4\beta/5$ for every
history. The lower side charges positive combined losses.
On the upper side the signed seventh numerator is bounded by
$UH^2-V(2H+F)$ with $V,F\ge0$. This is convex for $U\ge0$ and
decreasing for $U\le0$. When $4\beta/5>h/c$ and both endpoint
upper bounds are negative, dividing their maximum by $\beta$
bounds the signed loss above. The code preserves a signed sum
only on certain old activity, otherwise includes zero. It adds
the common fifth bound to the worse total across both sides.

The three ordinary roots use $X,y,\beta,c,t,C$ with $c\le y$,
$X\le\beta$ or $17/20\le\beta\le X$, clipping $\beta c>r_0$.
Both $b,c$ exceed $1/2$ below and $7/16$ close. Close/high
rescales by $c$, so the second, third and fourth abilities are
$Y=y/c,Z=1/c,D=C/c$. The old sixth ability is one.
The moment factors become $3-TY^2,3-TZ^2$, preserving both
derivative bounds by rescaling. Lines 165–205 cover
$1\le Y\le Z\le16/7,\ 13Z/8\le D\le7Z/4$ in five adjacent
$D$ panels times two $\beta$ panels sharing the rounded .90 cut.
The lower .85 cut rounds down. All four programs tighten $T$
or $t$ by the squared fourth ability.

## Low comparison, including the opening calculations

Use [below/open](../low_b_below/open.md) and
[close](../low_b_close/README.md). Let
$v=K(x/2,y),\ m=K(-x/2,y)$ and
$u=K(v,1),\ s=K(m,1),\ d=K(-m,1)$.
After $+++-,+--+,+-+-$ the magnitudes $h_0,r_0,R_0$ are
$K(-u,C),K(-s,C),K(-d,C)$. They are ordered since $d\le s<u$.
The remaining tie $++--$ has magnitude at least $C/2>b$ below.
Close, $\eta=K(-v,1)\ge1/(8-21t/4)$ gives
$1-3/(40\eta)\ge2/5+63t/160>51t/40\ge17t(13/8-\eta)/20$,
so $K(\eta,C)>17/20>b$. On all 3–1 histories descending
dominates. Hence only the first trailer-favored history and
the two potentially active ties are needed. For strictness
assume $r_0<b$ and scale to $h,r,R$ by dividing by $c$.

[Below/open.cpp](../low_b_below/open.cpp) runs three distinct
tests before the conditional grid in [run.sh](../low_b_below/run.sh).
For mass ratios $q,q'$ and the two lower magnitude bounds it
fixes $C=7/4$. Indeed $K(-w,C)$ increases in $C$. The verified
log derivative of $P(-w,C)/P(-u,C)$ for $w\le u$ is nonpositive
because $D(-w,C)\ge(1-w/C)(2+w/C)$ and
$tC^2(2+tuw)\le2+uw/C^2$. Lowering $C$ also preserves
$r_0<\min(x,.85y)$. Replacing $c$ by $y$ on the magnitude side
and $T$ by $t$ in all targets is conservative. The mass tests
cross multiply a strictly positive denominator. The fixed-$C$
branch cannot inadvertently replace a gap test. General $C$
starts with positive width and every bisection is interior.

Both gap tests retain variable $C$. Three $K$ secants multiply
to $(r_0-h_0)/x$, and two times $2m$ give $R_0-r_0$.
Take the better of these and direct subtraction.
For $\beta\ge.80$ use $x/c\ge.80$ and $c\ge\max(x,r_0/.85)$.
For $\beta\ge.84,r\le.795$ use $x/c\ge.84$ and
$\max(x,r_0/.795)\le c\le\min(y,x/.84)$.
For $c(g-ntc^2)$ decreasing on the feasible range use the
lower endpoint. The two sufficient derivative tests are
$123T_{\min}\ge16$ and $54T_{\min}\ge8$. Otherwise use an
upper $c$ and lower $T$. These produce the .205 and .18 gaps
without strengthening the slopes at a seam.

[Close/open.cpp](../low_b_close/open.cpp) uses all four rows of
§2 directly at variable $C$. It intersects the analogous
$c$ brackets, applies the upper scale for masses and magnitudes
and the lower scale for the gap tests. For each gap $g-nT$
the switch is $3nT_{\min}\ge g$. Its row with $\beta\ge.80$
inherits the first row's $R-r$ bound. Lines 33–52 in
[close/tied.cpp](../low_b_close/tied.cpp) match the coefficients
in thousandths and apply conditional rows only at the lower
$\beta$ and upper $r$ thresholds valid throughout each cell.

### Conditional gain and extrema

[Below/tied.cpp](../low_b_below/tied.cpp) lines 56–109 are also
used by close. For $w<\beta$ the first-gain difference is
$(1-\beta)(1-w^2/\beta)/4$. At a trailer-favored 3–1 keep
only confirmation then confirmation to reach seven. At a tie
keep both signs then dissent. If the second voter copies and
the seventh acts, it copies too since its ability is below both
previous abilities. Thus the code may discard the inactive
contribution. At an uncertain crossing omit a positive seventh
term and bound a negative term by active upper mass and lower
magnitude. At $w\ge\beta$ use zero as tie lower bound.

Sort at most four signed knots. The scaled numerator for the
piece $P A+Q+Z/A$ is evaluated by exact integer products and
floor even for negative $Z$. Zero is a valid initial candidate.
Positive knots come only from certain activity, with upper
posterior strictly positive. Negative knots come from $\beta,1$
and the second prior is at most $\beta\le.85+2^{-24}$,
so its lower magnitude is positive. Duplicate knots only add
zero-length positive cells. An interior minimum requires $P,Z>0$
and corresponds to $Q+2\sqrt{PZ}$. The floating square root
merely seeds a lower bound whose square is checked exactly in
signed 128-bit arithmetic. With scale $S=2^{24}$, absolute
$P\le4S$, $Z\le4S^3$ in magnitude, and $PZ\le16S^4$.
On each interval all active knots are at most the argument, so
$|Z/A|\le4S^2$ and the signed 64-bit conversion fits.

The below grid covers $\beta\ge.53$, since smaller $\beta$
contradicts $r<\beta$. Close starts at .45 by its analogous
bound. Both grids end above or at .85. Each uses closed cells
from $7/16$ below or $3/8$ close through $\beta_{\rm hi}$.
For an $r$ cell the prefix minimum covers every $h\le r-d_h$.
The below index cannot be negative because $.53-.08>7/16$,
and close skips impossible $h$. Suffix minima start at the
lower bound on $R$ with a final zero sentinel. The minimum for
the $r$ cell itself supplies the first tie. Thus the two
nonpositive terms can be multiplied by upper probability ratios.
Independent minima in terminal ability are conservative.
The strict weighted test proves a strict win at $r_0<b$.

## Arithmetic and replay status

All use signed $2^{-24}$ intervals, negative-remainder floors,
negated ceilings, guards on positive divisors, and signed overflow
traps. For monotone endpoints first move the input at actual
ability and scale, then the other parameters. A crossed active
corner gives zero as dissent lower bound. The two formulas for
$z,w$ are intersected, using upper one at a vanishing denominator
for a clipped fraction. A zero denominator in clipping itself
allows any secant since the argument difference is zero.
Unresolved boxes split into closed halves. Failed guards and
exhausted search limits abort.

The central full01 logs show first_d_below curvature 7804 leaves,
first_b_below 5806072 and 80625747, low_b_below/open conditional
25790, fixed 10081 and general 38205, then low_b_below/tied 6538
boxes and 8670040 cells. The close replays remained outstanding
at this source review. The script reads only local bound functions
for its probes, with in-memory instrumentation to expose comparison
costs. Its checks do not certify unvisited boxes.
