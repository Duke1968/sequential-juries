# Strongest third with exactly two weak voters and a weak opener

The rank split and three comparator constructions are valid. The adjacent swap of votes three and four for weak $e$ and $w\ge13/16$ uses a polynomial inequality, two conditional interval traversals and no monotonicity assumption on the two high suffix voters. Traversal status is separated below.

## Scope

Write $M=a_7$, $t=M^2$ and scale magnitudes and abilities by $M$. The numbering here and in [two_weak](../positions/two_weak.md#strongest-third) starts at 0. Assume its earlier [opening restrictions](../positions/openings_seven.md) and [runner-up cut](../third_halves/README.md). Among all-informative optima write $A=(x,y,1,w,c,d,e)$, $x\le1/2<y,w$, $d>e$ by last-pair sorting. Of the two remaining possibilities:

* $e\le1/2<c,d$ gives $2\cdot4!=48$ orders, half in each $c,d$ order. [q2low](../q2low/README.md) and [q2weak](../q2weak/README.md) overlap at $w=13/16$. Their tests do not require universal informativeness.
* $c\le1/2<e<d$ gives 24 orders, 12 with $x>c$. [q2last](../q2last/README.md) requires $c$ informative on some positive-mass live history. The [suffix necessity](../suffix_all/README.md) then requires $15e<7c+8d$ and a positive-mass tie below $c$ after four. Equality in the spacing restriction already loses strictly. For $w\ge7/8$, after opening disagreement the magnitude is at most $1/2$, hence at most $3/4$ after three. The tie requires fourth dissent, leaving at least $(w-3/4)/2$. After opening agreement it requires fourth confirmation following third dissent, leaving at least $w/2$. Thus $c>(w-3/4)/2\ge1/16$. Always-copying voters require [six-list reduction](../six_positions/seven.md) and its [insertion rules](../six_all/slots.md) in the global assembly.

The scan of all $7!$ words in [q2_start.py](q2_start.py) uses these rank constraints only. Threshold ability $1/2$ belongs to the weak group. Closed high intervals also include it as an enclosure. For the runner-up test the maximum among $y,w,c,d$ (or $y,w,d$ for weak $c$) must exceed $2/3$. Rejecting when every upper endpoint is at most $\lfloor2S/3\rfloor$ is safe. Both q2last trims, lines 5–16, enforce $d\ge e$, update the upper bound on $e$ by a ceiling and the lower bounds on $d,c$ by integer division in the spacing inequality. Truncation of a negative lower bound cannot exclude a nonnegative point. The high band adds the tie bound by rounding down.

## Two direct comparisons

Use $s=\min(y,w)$, $h=\max(y,w)$. In [q2last/low.cpp](../q2last/low.cpp) lines 16–46 and [q2low/verify.cpp](../q2low/verify.cpp) lines 13–42 use the following rivals.

| Case | $B$ | $F$ | Additional |
| --- | --- | --- | --- |
| weak $c$ | $x,s,h,1,d,e,c$ | $d,s,h,1,e,\max(x,c),\min(x,c)$ | $x,y,1,w,d,e,c$ |
| weak $e$, $D=\max(c,d), C=\min(c,d)$ | $x,s,h,1,D,C,e$ | $D,s,h,1,C,x,e$ | — |

Set $D=d$ in the first row. In units $(\rho-1/2)/M$ let $Z$ be the magnitude after $(x,y,1)$. With $\Psi(i,j)$ the expected square after $(x,i,j)$,
$$
4(B_4-A_4)=1+\Psi(s,h)-w-\big(\Psi(y,1)-E(Z-w)_+^2\big)/w .
$$
All transitions through three in these two orders are active. The last positive part corrects the fourth copy. The cancellation, rounding and optional Jensen insertion when $y_{\rm lo}\ge w_{\rm hi}$ are exactly the common [through-four bound](q4_thirdA.md#through-four-votes) in q4thirddirect/verify.cpp lines 14–43 and 73–85. Those estimates require $x/2\le1/4$ and $s\ge1/2$.

For $F$, $D/2\le s\le h$. With signed input $v$ define
$$
L_j(v)=2+tv(j-v),\quad K_j(v)=(j+v)/L_j(v),\quad P_j(v)=(j+v)L_j(v)/(4j).
$$
These give magnitude and probability for the corresponding sign. For squared input $X$ write $H_j(X)$ for the next second moment. On $X\le j^2$, putting $V=tX$, $k_j=t(j^2-X)/(1-V)$, $D_j=4-Vk_j$, we have
$$
J_j=H_j(X)-X=(j^2-X)(1-V)/D_j,\qquad
H_j'(X)\ge H_j'(0)=m_j=(12-4tj^2+t^2j^4)/16.
$$
Indeed the [moment formula](../moment/README.md) gives $H_j''\ge0$. When the opener $x$ rises to $D$, the two endpoints $K_s(\pm x/2)^2$ move outwards. For dissent the derivative sign follows from $2-2ts^2+t(s-x/2)^2\ge0$. The mean rises by at least $m_s(D^2-x^2)/4$. The chord of any increasing convex function on the new interval dominates the old values and has nonnegative slope. Apply this to $H_h(X)-m_hX$ and use a strongest fourth to get
$$
F_4-B_4\ge m_s m_h(D^2-x^2)/16.
$$
The code uses the upper endpoint of $tj^2$ in the decreasing polynomial, floors its square and floors each positive product. Sorted lower limits in $B$ and the first-row $F$ are ordered since the input order constraints are propagated before testing.

The [stopped tail recursion](q4_thirdA.md#live-tails-and-arithmetic) in q4thirddirect/verify.cpp lines 44–72 adds live gains with favorite lead $m\mapsto1\pm m$, stopping at $k+|m|\ge8$ after $k$ votes. Copy advances the count with unchanged magnitude. A stronger sixth after fifth copy or $e>x$ after sixth copy can still contribute. [Sorted-triple monotonicity](q4_44.md) permits endpoint substitution on sorted tails, including raising $c,d,e$ in the second row when $c\ge d$. Otherwise raise only $e$ in $A$ and retain intervals for $C,x,e$ in $F$. Dropping future gains of a rival is safe. Equality never certifies a win.

The fallback [unstopped bound and decision loss](q4_weakthird.md#stopping-units-and-rounding) uses $x_{\rm hi}/4$ rounded up plus the decreasing future gain at $\lfloor x_{\rm hi}/2\rfloor,t_{\rm lo}$ and upper suffix endpoints. Subtract a lower bound for gains lost at quota with the same raised arguments. Rival lower bounds use sorted original lower and upper order statistics separately and prefixes $3456,345621,245631,235641,346521$. Their uncounted continuations have nonnegative gains.

## Weak fifth, high fourth

In [q2last/high.cpp](../q2last/high.cpp) lines 17–55 use units $4(\rho-1/2)/M-1$. Along $(x,y,1-u,w+u,c,d,e)$, $0\le u\le1-w$, inputs to votes three and four are bounded by $5/8$ and $13/16$, below $7/8$. The through-four score with fourth ability $W$ is
$$
 W-1+\frac{x^2/4+J_y(x^2/4)+E J_{1-u}(Z_2^2)}{W}.
$$
Here $J_j(X)$ uses the preceding definition and $Z_2$ is magnitude after two. [Old](../v3third/acb.cpp) lines 7–52 adds these increments and the stopped tail, with the fourth-copy clause unreachable. Taking both middle abilities independently in $[w_{\rm lo},1]$ gives an enclosure of the exchange segment. If the fourth partial exceeds the third throughout, the integral of their difference is positive since $w<1$.

Otherwise freeze six rival permutations at the floored box center. Take $i,j,k,l$ the labels of $y,w,d,e$ in center order, breaking ties by index. Let $s,h$ order $y,w$ at the center. Put $(a,b)=(x,c)$ if $x_{\rm mid}>c_{\rm mid}$ and $x_{\rm lo}\ge1/32$, else $(c,x)$. In each row insert 1 fourth into
$$
(j,k,l,i,a,b), (i,k,l,j,a,b), (i,j,l,k,a,b),
(d,s,h,e,a,b), (x,s,h,d,e,c), (x,s,h,c,d,e).
$$
These are valid throughout the box regardless of any changes of rank. Vote two is active up to equality as its ability is at least $1/2$. [Tree](../u7xy/verify.cpp) lines 5–46 uses $W=1$, handles a copied third by zero increment and advances to fourth. Both fifth and sixth have strictly positive lower endpoints, at least $1/32$.

For the interval gradient of $pX+(1-p)Y$ use $p'(X-Y)+pX'+(1-p)Y'$. The checker differentiates $P,K,J$ afresh. For instance
$$
(J_{j,j},J_{j,X},J_{j,t})=
\left(\frac{8j(1-V)}{D_j^2},
(1-V)\left[\frac{k_j(k_j-V)}{D_j^2}-\frac{1+k_j}{D_j}\right],
\frac{-2(j^2-X)X(2-k_j)}{D_j^2}\right)
$$
where the first entry varies ability. [Engine](../u3weak/verify.cpp) lines 10–60 starts with the fourth transition, then includes live gains $(j-v)_+^2/j$ with partials $-2f,f(2-f)$ in input and ability for $f=(1-v/j)_+$. The terminal $f$ is bounded in $[0,1]$ even at zero ability by [t4zc](../t4zc/verify.cpp) lines 24–29. Early zero requires the input to be at least every remaining ability or quota already reached. Otherwise copy recurses even after the fifth. On a crossing, intersect active coordinates with $v\le j$ and take the hull with confirmation at unchanged magnitude. Vanishing dissent mass ensures continuity on seams. Along a segment there are finitely many rational pieces or a piece of exact equality where the copy formula applies. Endpoint bounds suffice by continuity.

For score difference $G$ about center $p$ in box $Q$ the acceptance condition is
$$
 G(p)_{\rm lo}+\sum_i\big[(Q_i-p_i)\partial_i G(Q)\big]_{\rm lo}>0.
$$
The original coordinates are slots $0,1,3,4,5,e,t$. Reindex fresh slots $0,1,2,4,5,e$ through each permutation, with $t$ separate. The redundant Tree entry for slot 3 is ignored because that ability stays 1. Every component is initialized. The largest adverse term may influence the split but never supplies evidence of improvement.

## Weak last, high fourth

Condition after two on favorite lead $m=0$ or $2$. The magnitude $a$ is at most $1/2$ for a split, and lies in $[1/4,K_1(1/4)]\subset[1/4,5/8]$ for agreement. Intersect the latter upper bound using the box's lower $t$. Compare $(w,1,c,d,e)$ to $(1,w,c,d,e)$ in units $4(\rho-1/2)/M$, dividing changes by $\delta=1-w>0$. With $w\ge13/16$ both positions are active through equality. The same fixed alternative wins after either opening, so no adaptation is assumed.

### Through five

For $X=a^2$, $V=tX$ and $L=4(1-V)/(D_1D_w)$ the through-four secant is
$$
G_4=1-H_1(X)/w-(1+w)L,\qquad J_1-J_w=(1-w^2)L.
$$
It is concave in $w$ since $(1+w)/D_w$ is convex. It increases weakly in $t$ since $J_{1,t}\le0$ and
$$
 (\log L)_t=\frac{X}{1-V}\left[-1+(2-V)\sum_{j=1,w} k_j/D_j\right]\le0.
$$
Put $r=k_1+k_w$. Then $(1-V)r\ge2V$ follows from $1+w^2\ge4X$. Convexity of $(k-V)/(4-kV)$ and $D_1D_w\ge16-4Vr$ give
$$
 -L_X/t=\frac4{D_1D_w}\left[1-\sum_{j=1,w}(k_j-V)/D_j\right]
 \le \frac{1-(r-2V)/4}{4-Vr}\le1/4.
$$
At $t=0$, $L_X=0$. Since $H_1'\ge9/16$, $G_{4,X}<0$. Thus [q2weak/verify.cpp](../q2weak/verify.cpp) lines 54–65 may take $X_{\rm hi},t_{\rm lo}$ and the worse $w$ endpoint. $H_1\le(1+3X)/4$ also follows from monotonicity in $t$.

For successive signs $i,j$ relative to the current favorite, let $p,p'$ be the old and new path masses and $r,s$ the magnitudes after four (reuse $r$). The lead is $g=1+j(1+im)$. A full lead 4 is terminal. On every other path add the fifth gain $p(c-r)_+^2/c$ in differences. Denote a divided change by a dot. The checker derives $\dot K,\dot P$ for both steps using difference of products and the positive mean of denominators. For example, at the first step,
$$
 \dot K=-2(1-tX)/(L_1(ia)L_w(ia)),\qquad
 \dot P=ia(2-tX-tw)/(4w).
$$
The two equivalent product formulas $\dot p\,u+p'\dot u$ and $\dot p\,u'+p\dot u$ can be intersected. For clipping to $c$ the secant is between 0 and the raw secant, with exact choice on either side. The difference of squares then gives the gain rate in lines 88–96. Direct interval differences divided by $\delta$ are used only if its lower bound is positive. The algebraic formulas remain bounded through $w=1$.

Alternatively pretend the fifth always earns the *unclipped* quadratic, even when stopped. The total through five becomes $c+E[r^2]/c$. With $J(a;h,k)$ now denoting the two-step expected square, one needs
$$
 \frac{16(J(a;w,1)-J(a;1,w))}{1-w^2}\ge
 F=1-t[2-t+(10-4t)X]/4.
$$
$F$ decreases in $t,X$. For $g=4$ subtract the change of $p(r-c)^2/c$, and on other confirmations subtract that of $p(r-c)_+^2/c$. A dissent ends at magnitude at most $w/2$ or $1/2$, never above $c$. Thus lines 82–106 take the maximum of two valid lower bounds.

[Independent polynomial check](q2_start.py) builds each branch from $P_h(\pm a)H_k(K_h(\pm a)^2)$ in an integer polynomial ring, with no imports from the original proof. If $J(a;w,1)=n/m$ and $J(a;1,w)=p/q$ with positive denominators, exact division gives
$$
 \frac{64(nq-pm)-(1-w^2)4Fmq}{w(1-w^2)}
$$
as a polynomial in $a^2,w^2,t$. The degree tuple is $(17,6,18)$. Positivity of the denominators follows from $tK^2<1$, $D_j\ge3$ at both steps. On each axis $[l/d,h/d]$ of degree $N$, the independent affine Bernstein conversion sends exponent $k$ to index $j$ with weight
$$
 d^{N-k}\sum_{r=0}^{\min(k,j)}\binom{k}{r}(h-l)^r l^{k-r}\binom{N-r}{j-r}.
$$
This multiplies the Bernstein coefficient by $\binom Nj d^N>0$. On the smaller-$w$ rectangle this only evaluates a polynomial continuation, since the second step may copy. The extended rectangle used here keeps both steps active. Both the [original](../six_midcopy/pair.py) domain $[0,1/4]\times[1/4,1]\times[0,1]$ and the [extended](../q2weak/pair.py) domain $[0,25/64]\times[169/256,1]\times[0,1]$ have 2,250 positive and 144 zero entries, none negative. Of the dense zeros, 126 have third index 0 and 18 have second index 6 and third index 1. The sparse implementation omits zeros. Nonnegativity suffices.

### Remaining gains

In [tail](../q2weak/verify.cpp) lines 28–53, $u=\min(r,c)$ and $v=\min(s,c)$. Confirmation gives $\max(r,K_c(u))$ or $\max(s,K_c(v))$. On a copy seam its divided change lies in $\dot r\,{\rm hull}(1,\kappa)$ where $\kappa$ is the secant of $K_c$ on $u,v$. This follows by splitting the segment at $c$. Dissent uses $K_c(-u)$ and $K_c(-v)$ with zero mass at and beyond the boundary. Keep both fifth signs $k$ for $g=0$, only $k=-g/2$ for $|g|=2$, none for $g=4$. Afterward $f=1+kg$ is $\pm1$. If the old input already exceeds $d\ge e$, dropping the new continuation gives a valid zero lower bound.

At sixth input $x$, $\sigma=-f$ reaches a tie. Define $g_j(x)=(j-x)_+^2/j$, $K=K_d(\sigma x)$. For $0\le x<d$ the last-two gain is
$$
 J_\sigma(x)=g_d(x)+P_d(\sigma x)g_e(K),
$$
zero on $x\ge d$. To verify convexity directly, put $A=d+\sigma x$, $D=L_d(\sigma x)$. When the second term is active it equals
$$
 eAD/(4d)-A^2/(2d)+A^3/(4deD).
$$
$(AD)''=-6\sigma tx$ and $(A^3/D)''=(A/D)(6-6z+2z^2+2tA^2/D)$ for $z=\sigma A D'/D$. Thus $J_\sigma''\ge(1-3\sigma tex/2)/d\ge1/(4d)$ using $e\le1/2$. The join at $K=e$ is smooth. At $x=d$ the left derivative is 0 for confirmation and $-e(1-td^2)/(2d)$ for dissent, both at most the right derivative 0. Consequently $J_\sigma$ is convex and nonincreasing, including equality cases.

Write $m_0,m_1$ for old/new path masses after five, $\mu=(m_1-m_0)/\delta$ and $B=m_1\dot x$. The tangent bound for the divided gain is $\mu J_\sigma+B J_\sigma'$, nonnegative if $\mu\ge0,B\le0$. In [pair_floor](../q2weak/verify.cpp) lines 8–27 intersect with $x\le d$ and include 0 if copy is possible. Set
$$
 A=d\mu,\quad u=1-x/d,\quad q=K/d,\quad b=(1-K/e)_+,\quad B_0=(1-2dq)_+.
$$
The base contributes $u(Au-2B)$. The extra is $C(e/d)b^2-Fb$ where
$$
 C=A P_d(\sigma x)+\sigma B(2+td^2-3tx^2)/4,\qquad
 F=2B P_d(\sigma x)\frac{dK}{dx}.
$$
Here $0\le b\le B_0$. If $C_L\le0$, substitute $C_L, F_U, e/d\le1/(2d)$ and use the smaller endpoint of the concave quadratic. For $C_L>0$, $F_U\le0$ use zero. Otherwise the lower bound is
$$
 \max(-F_U B_0,-F_U^2/(4C_Lq+F_U)).
$$
Indeed for $0<b<1$ substitute $e/d=q/(1-b)$. Minimizing over $b$ gives the negative square with denominator $F_U+2C_Lq+2\sqrt{C_Lq(F_U+C_Lq)}\ge F_U+4C_Lq$. At $q=0$ or $b=0$ the bound is immediate. Thus no gridding in $e$ is needed. In particular $c<d$ can leave an informative sixth after fifth copy.

## Traversal and evidence

* [q2last low](../q2last/low.cpp), [high](../q2last/high.cpp) and [q2low](../q2low/verify.cpp) use boxes $(x,y,w,c,d,e,t)$ with weak range $[0,1/2]$, high range $[1/2,1]$, $t\in[0,1]$ and $w\in[j/16,(j+1)/16]$. The first uses $8\le j\le13$, the second $14,15$, the third $8\le j\le12$ and modes 0 ($c\ge d$) and 1 ($c\le d$). Tests begin at depth 6. Weight vectors are $(9,9,8,5,4,1,2)$ for q2last and $(9,9,9,5,4,1,2)$ for q2low. Depth over 65, visits over 35 million (9.5 million in the high band), or an unsplittable unresolved box are fatal.
* [q2weak](../q2weak/verify.cpp) lines 111–143 uses $(a,w,c,d,t)$ as above with $w\in[13/16,1]$, $c,d\in[1/2,1]$, $t\in[0,1]$. Weights $(5,4,5,3,2)$, fatal depth 65 and visit cap 30 million per lead. Each accepted box needs a strictly positive lower bound. Both children include the splitting point throughout all three drivers.
* The direct and gradient branches inherit $S=2^{26}$ from [early_two](../early_two/verify.cpp) through [six_positions](../six_positions/bounds.cpp). Nonnegative floor/ceil and signed floor/ceil handle adverse endpoints separately. Confirmation probability increases with input and $t$, decreases with ability, and is 1 on copy. Confirmation magnitude increases with input and ability and decreases in $t$. Dissent magnitude varies oppositely in input and $t$, increases in ability. These signs justify endpoint evaluations and $p\in[0,1]$ in the directed affine mixes. q2weak inherits $S=2^{24}$ from [five_positions](../five_positions/fifth.cpp). Signed division subtracts one from truncation exactly on negative nonzero remainder, ceiling negates floor, and interval products use all four corners. All divisions require positive denominators. The rational limit at $t=0$ is harmless. At $t=1$ the potentially singular opposite vote with input and ability 1 has zero mass, and the branches here have earlier active inputs strictly below 1. Signed products, including the squared force bound, rely on the drivers' `-ftrapv` and successful completion. No floating-point pruning.
* Both gates passed before this audit. `.venv/bin/python3 -B n7/audit/q2_start.py tmp/n7/independent_audit q2last` checked 37 baseline files against archive SHA-256 `a37a164e21a633b945c9f61adcefcc2aa332a54b7d58e2369035610402a52244`, matched the fresh driver, log hashes and eight exact panel counts. The central q2last replay used 3,992,161 visits at depth up to 33 on slabs 8–13, 534,172 at depth up to 34 on 14–15. Independent probes against rational state likelihoods passed 144 direct boxes (32 fourth thresholds), 98 gradient and secant tests and 186 conditional comparisons (48 constructed fifth and 42 sixth thresholds). These are diagnostics in addition to the analytic and polynomial checks.
* Repeating the command without the trailing `q2last` validated all three fresh transcripts. The ten lower-band panels used 27,212,852 visits at maximum depth 37. The two upper leads used 1,679,663 and 7,943,199 visits at maximum depths 28 and 34. All three source and log hashes matched their receipts.
