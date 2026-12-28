# Strongest fourth under six observations

## Applicability and dependencies

For six distinct positive abilities normalize by $M$ (the strongest), set $t=M^2$, and stop at four votes for either side or after six. Score the posterior favorite at stopping. Digits 1 through 6 are the ranks within this list. The [independent checks](six_four.py) reduce the 120 words $xyz6cd$ to 60 by retaining $c>d$, 30 by $x<y$, then 10 by $y<z$. A last-pair reversal of any surviving winner must be tested for equality. The further tests $z>c$ and $x>d$ would leave 345621, 245631, 235641. Those tests are **separate** [six_zd](../six_zd/README.md), [six_zc](../six_zc/README.md), [six_xd](../six_xd/README.md) obligations.

* [six_last](../six_last/README.md) uses the signed consecutive-vote comparison of [suffix](../suffix/README.md), the observation formulas and its own interval tests. [six_inc](../six_inc/README.md) and the [upper extension](../six_inc/high.md) use the observation lemma and opening moments. Below I rederive the needed convexity and curvature, including the corrected Jensen step. The [remaining opening exchange](../six_fourinc/README.md) uses stopped enclosures and its own algebra.
* [six_midcopy](../six_midcopy/README.md) needs additional antecedents. Its $8/13$ shortcut must use [weak extension](../single/README.md#proof) and the **prefix** conclusion of [four_close](../four_close/README.md). Indeed append a sufficiently weak positive voter to each maximizing six-list. Slot 6 always works. If $\max(y,c)\le8/13$ with $x<y$, $z<y$, $d<c$, this seven-list has ratio at least $13/8$, hence first three increasing, impossible. Invoking the final six-list selector here would be circular. The [active comparison](../six_midcopy/active.md) uses the same shortcut.
* The copying test also needs [five_positions](../five_positions/README.md#second-position), [five_pair](../five_pair/README.md), [five_last](../five_last/README.md), [moment](../moment/README.md), and, importantly, [six_weakop](../six_weakop/README.md), [six_thirdw](../six_thirdw/README.md) and its [ordered moment](../six_thirdw/convexity.md). These strongest-third inputs precede this strongest-fourth conclusion. Neither the selection algorithm for six nor the final eight-order result enters any comparison.

Define $D(v,h)=2+tv(h-v)$, $K(v,h)=(h+v)/D(v,h)$, $P(v,h)=(h+v)D(v,h)/(4h)$ for a vote toward signed input $v$ on activity. At magnitude $v\ge h$ use confirmation with probability one and unchanged magnitude. The dissent path has zero probability at equality. Write $T_h$ for the conditional expectation operator on magnitude, and $g_h(v)=(h-v)_+^2/h$. The natural score $4(\rho-1/2)/M$ is twice expected magnitude, so a live ballot adds $g_h$. The operator preserves even convexity and strict increase on positive inputs. For supporting lines of slopes $\alpha_+\ge\alpha_-\ge0$ and intercepts $\gamma_+\le\gamma_-$ at the two outputs, the weighted curvature times $2h$ is $\alpha_++\alpha_-+3tv(\gamma_--\gamma_+)$. At zero use a common support and the strict increase of the mean magnitude. At the copy threshold Jensen joins the active continuation from above. These observations also justify omitting nonnegative future gains.

## Reversing an increasing final pair

Here **only**, write $c<d$. Divide the change of the natural score by $d-c$. Let $H(r)$ be this change at a 3–1 tally for bias $r$ toward the trailer, and $T(r)$ the change on a tie for absolute bias $r$. $H$ is four times the difference of the two-success bias masses divided by $d-c$, nonnegative and strict exactly on $-d<r<c$. One can use the [direct derivation](v3_bounds.md#three-against-one) without the seventh gain, with scale $L=td^2<1$. Its positivity of the active bias difference uses only $L\le1$, as does the increasing derivative of the clipped numerator. For $r\ge c$ on a tie the weaker vote copies before $d$, so sorting cannot hurt. It helps exactly when $r<d$ and $K(-r,d)<c$, by the extra observation on dissent.

With $a=c/d$, $b=r/d$ use $L$ in $K,P,D$. For $0\le b<a$ direct expansion gives
$$
 T(db)=H(db)+H(-db)-(1-b^2/a).
$$
[Lines 54–81](../six_last/verify.cpp) compute lower bounds on $H$. The unclipped form is
$$
 H_0(b)=\frac{(1-Lb^2)^2[(1+a^2)(2-Lb^2)+2a(1-Lb^2)-(1+a)b(2-Lb^2-La)-2b^2]}
 {4aD(b,1)D(b,a)} .
$$
Subtract $P(b,1)(K(b,1)-a)_+^2/[a(1-a)]$. The bracket decreases for $b\ge0$ by $3b^2\le2b(1+a)$, the ratios $(1-Lb^2)/D(b,h)$ decrease and the loss increases. Thus $H$ is nonincreasing on the positive half-line. In particular $H\le(1+a+a^2)/(8a)<.40$ there for $a\ge.72$.

The checker verifies that on clipping the corrected expression equals $(a-b)U(b)/[4aD(b,a)(1-a)]$, with U at lines 59–62. The code caps $a$ at the upper endpoint of the posterior on that piece, takes a hull on overlap, and falls back to zero if a potentially singular upper endpoint reaches 1. For $a\le b<1$, $H(-db)=[(1-b)^2+P(-b,1)g_a(K(-b,1))]/(1-a)$ since only the stronger-first order can win both ballots. The lower endpoint in hm uses $1-a_L$, and zero is valid on overlap with $b\ge1$.

### Four histories and equality

Use $p,q,R,S$ for strongest confirmation and dissent probabilities and magnitudes. After two let $v,u$ be the agreement and split magnitudes, with agreement probability $P$. At three let $A,B$ be the respective confirmation probabilities. Denote the third outputs by $m,h$ from $v$, $\ell,s$ from $u$, confirmation first. The contributions conditioned on these four branches are
$$
 q(m)H(S(m)),\quad C(h)=q(h)H(-S(h))+p(h)T(R(h)),\quad
 J(\ell),\quad J(s),\quad J(v)=p(v)H(-R(v))+q(v)T(S(v)).
$$
For example, after the split the favorite leads by one after either third vote, so a strongest dissent gives a tie. Always $m$ is largest, $h\le s\le1/2$, $\ell\le R(1/2)\le3/4$. The least live magnitude is $S(m)$ on $+++-$ with positive probability. If $c\le S(m)$ all terms are nonnegative. Equality holds precisely when every positive-mass leader-favored 3–1 history has magnitude at least $d$ and every positive-mass tie of magnitude $r<d$ satisfies $K(-r,d)\ge c$. The trailer-favored 3–1 has $r=S(m)\ge c$. Thus fifth informativeness anywhere implies strictness. To finish the other case let $c>S(m)$, $H_*=H(S(m))>0$.

The four masses $PA,P(1-A),(1-P)B,(1-P)(1-B)$ times the corresponding $q$ define $w_m,w_h,w_\ell,w_s$. Then $w_m\ge w_h$, $w_m\ge w_\ell\ge w_s$. Indeed at active input $v$, ability $z$, outputs $k\ge j$, the martingale identity gives $P_+k^3-P_-j^3\ge vk^2\ge v^3$. In $P_+q(k)-P_-q(j)$ this yields $v(1-z)(2-tz-tv^2)/(4z)\ge0$. For the cross comparison apply the same fact at vote two, then use increasing $P(v,z)q(K(v,z))/q(v)$ at $v\ge u$. [Lines 200–221](../six_last/verify.cpp) test this derivative multiplied by $zq(v)^2$ with $A=zP(v,z)$, $B=A'$, $C=K'(v,z)$, $f=-q'(v)$, $g=-q'(K)$. The expression is $(Bq+Af)q(K)-AgCq$. The active box is $0\le v\le z$, $v\le3/4$, $z,t\le1$. The copy piece is constant one and matches.

### Scalar bounds and combinations

Negative tied differences require $c>1/8$ since $S(3/4)\ge1/8$ and $R\ge1/2$. So $d,a\ge1/8$ suffice. [Lines 83–153](../six_last/verify.cpp) divide J by $q$ and C by $p$. The three requested bounds are $J/q\ge-\alpha H(S)$, $C/p\ge\lambda q/p$, and $C/p\ge-\alpha(q/p)H(S)$, selected by 1, −1 and −2. Allowances $\alpha$ round down, required $\lambda$ rounds up. The negative C case additionally proves $S<c$ before using the positive H branch. If the tie can copy, require the non-tie terms alone suffice there. For active ties the code tries the unanimous-path identity first and can omit a nonnegative H term. Put
$$
 F_j=(j^2-b^2)(1-Lb^2)^2/[D(b,j)D(-b,j)].
$$
Through the last two votes the gain difference gives $(1-a)T=\sum_\pm P(\pm b,1)g_a(K(\pm b,1))-F_a$. Dropping confirmation gives the next test. If $K(b,1)\ge a$ and other terms are nonnegative, cancelling $a-b$ gives the test $\alpha U(b)D(-b,a)\ge4a(a+b)(1-Lb^2)^2$ even after dropping both gains. Otherwise multiply by $a$, expand the positive-part square as full square minus clipped loss and use
$$
 (F_1-F_a)/(1-a^2)=4(1-Lb^2)^3/[D(b,1)D(-b,1)D(b,a)D(-b,a)].
$$
This yields lines 116–129 including both losses. On a loss restrict $a$ to at most that posterior's upper endpoint. Zero denominators cannot authorize success. Boxes potentially too close to 1 return for subdivision. The only input cap used is $v\le R(1/2)$.

The four 17-entry nondecreasing rows at lines 247–254 agree with the [displayed bounds](../six_last/README.md#3-combining-the-bounds). For $d\le.8$ their $(a,d)$ rectangles in thousandths are $[125,1000]\times[125,570]$, $[125,720]\times[570,800]$, $[720,1000]\times[570,600]$, $[720,1000]\times[600,800]$. Each row certifies J from .24 through .75 at the same cut points used by slope. Up to .24 all use zero. C is nonnegative through $d=.88$ (automatic below $1/2$), and on rows 3 and 4 the bounds $.11q,.24q$ for $h\ge.15,.08$ allow credit $\gamma=.27,.60$ times $qH_*$. The remaining sufficient inequality is
$$
 w_m+\gamma w_h>\alpha(\ell)w_\ell+\alpha(s)w_s .
$$
If the two costs sum to less than one this follows directly. Else lines 164–198 take upper cost steps, guaranteed lower credit, and both endpoints of the affine mixture in B over $(x/2,y,z,t)$, copying when necessary. Strict positivity is required.

For $d\ge.8$, $J(s)\ge0$ and $J(\ell)\ge-.99q(\ell)H(S(\ell))$. If $C(h)\ge0$ use $w_m\ge w_\ell$. Otherwise lines 239–244 require $d>.88$, $a>.72$, $h>.38$, and give the −.99 bound for C. Here $z>v\ge u$ and
$$
 \ell+h\le\ell+s=\frac{4z(1-tu^2)}{4(1-tu^2)-t^2u^2(z^2-u^2)}\le16/15,
$$
since $u\le1/2$. Thus $\ell<.687$ and the additional J test gives nonnegativity. Use $w_m\ge w_h$. In either case the .99 leaves strict improvement. All decimal cuts above denote exact rational numbers.

## Sorting the first pair when the late abilities are bounded

Return to $0<d<c<1$ and $0<y<x<1$. Compare $(y,x,z,1,c,d)$ against $(x,y,z,1,c,d)$. This section covers $c\le1/2$ or $c>1/2$, $d\le K(1/2,c)$ with either $2y^2\le x^2$ or $d\le3x/2$. The unequal-opening alternative is redundant in the later domain split.

### Continuations and corrected Jensen bound

Write $V=T_cT_d(2|\cdot|)$. On $0\le v<c$ define
$$
 W(v)=2v+g_c(v)+P(v,c)g_d(K(v,c)),\quad
 M(v)=2v+g_c(v)+P(-v,c)g_d(K(-v,c)).
$$
Here M with argument denotes a continuation. Both extend by $2v$ above $c$. On $v\ge1/2$, $M(v)=V(v)$ under the cap on $d$. The split continuation after two is $E=T_zT_1V$ because the only early stop suppressing voter six requires unanimous positions 3–5 with output at least $d$. E is even convex and strictly increasing on positive inputs.

An independent check of the more delicate agreement continuation follows. On nonnegative inputs $M''\ge1/c$ before copy. Indeed in the mixed case with $s=K(-v,c)<d$ the second derivative is
$$
 \frac{2-(1-s/d)[1-3tv(d+s)/2]+sB^2/(2d)}c,\quad
 B=\frac{2+t(v^2-2vc-c^2)}{D(-v,c)}.
$$
This joins smoothly at $s=d$ and has an upward derivative jump to 2 at $v=c$. Also $M'(0+)\ge-(2+tc^2)/16\ge-3/16$ by $g_d(c/2)\le c/4$. Following two agreements and third dissent, the trailer-favored continuation at $u$ is $N(u)=T_1M(u)$ using the even extension, since $M=V$ after fourth confirmation. Both output arguments of the active fourth are nonnegative. The two supporting lines on that half-axis give curvature at least half the sum of their slopes since intercepts are ordered. The larger output is at least $1/2$, giving slope at least $1/2-3/16$, the smaller slope at least $-3/16$. Thus N is convex. At zero the slope from the right is nonnegative by symmetry and convexity at the common output. At $u=1$ the branch joins $V$ convexly because $M(1)-M'_-(1)=0\le M(0)$. This avoids assuming monotonicity of M.

For three agreements use
$$
 A_3(u)=2u+P(-u,1)B(K(-u,1)),\qquad
 B(v)=P(v,c)[4K(v,c)+g_d(K(v,c))]
$$
with $B(v)=4v$ above $c$. A support of $4r+g_d(r)$ has slope $\alpha\ge2$ and intercept $0\le\gamma\le d$. On activity $2cB''\ge\alpha-3tv\gamma\ge0$, since for $r<d$ one has $\alpha=2+2r/d\ge2+2v$, and otherwise $\gamma=0$. The join at $c$ is smooth, B has slopes at least 1 from $(PK)'$, and tangent intercepts are nonnegative by convexity and its linear tail. Thus $A_3''\ge1/2$ on $u<1$, by $P(-u,1)K(-u,1)=(1-u)^2/4$ and convexity of $P(-u,1)$. It joins $2u$ from above. At zero $A_3(0)\le N(0)$. The slope there is 0 for $c\le1/2$, and otherwise
$$
 -\frac{c-1/2}{4c}[(2+t)(c-1/2)-(2-t)]\ge-1/16 .
$$
The cap on $d$ makes the last gain and its derivative vanish in this evaluation.

For $v<z$ let $p_v=P(v,z)$, $q_v=1-p_v$, $r_v=K(v,z)$, $s_v=K(-v,z)$. The agreement value $A(v)=p_v A_3(r_v)+q_vN(s_v)$ joins $A_3(v)$ at $z$ with no downward slope jump by $A_3(z)-zA'_{3,-}(z)\le N(0)$. For supporting slopes $\alpha,\beta$ at the two outputs,
$2z A''\ge\alpha+(1-3tv s_v)\beta\ge\alpha$ by the intercept bounds and $s_v\le1/(2+v)$. Since $r_v\ge z/2$, $A+D$ is convex for $D(v)=(z-v)_+^2/(64z)$ if $z<1/4$ and $c>(6-t)/(4+2t)$, zero otherwise.

Let agreement probabilities and magnitudes in increasing and decreasing order be $P,U$ and $Q,V_*$, split magnitudes $b,f$. Put $\Delta=Q-P$, $a=(QV_*-PU)/\Delta$, $R=(1-Q)/\Delta$. Convexity of $A+D$ at this mixture and $U\ge V_*$ bound the score improvement divided by $\Delta$ below by
$$
 E(b)-A(a)-D(a)+R[E(b)-E(f)].
$$
If $D(a)>0$, the normalized magnitude on third and fourth confirmation is at most $5/8$, and $c>5/6$. The suppressed fifth gain is at least $(5/6-5/8)^2/4>1/256\ge D(a)$ after weighting. Thus $A(a)+D(a)\le E(a)$, and the same correction fits the upper relaxation below. For $y\le x/2$, including equality, $Q=1$, $V_*=x/2$, $PU<x/2$, and $PU+(1-P)b=x/2+y^2/(8x)>x/2$ give $0<a<b$. Strictness follows.

### Opening weights and propagation

For $X=y/x>1/2$, $T=tx^2$, define $E_0=8-T(1+X^2)$, $F_0=8-TX(2+X)$, $D_0=8-T(2X+1)$. Direct subtraction gives
$$
 \Delta=(1-X^2)E_0/(32X),\quad R=(2X-1)D_0/[(1-X^2)E_0],
\quad (a,b,f)/x=\left(\frac{2(X^2+X+1)}{(1+X)E_0},\frac{2(2-X)}{F_0},\frac{2(2X-1)}{D_0}\right).
$$
Thus $b>f$, and $b\ge a$ suffices. Otherwise $(a-b)(1+X)E_0F_0/(2x)=(8-5T)(2X^2-1)+T(1-X)(2X^3+4X^2-4X-3)$, with last cubic negative on $[1/2,1]$. Hence $X>1/\sqrt2$. Monotonicity in $X$ gives $a\le x/2$, $b\ge x/4$, $a/b\le3(8-3T)/(16-4T)\le3/2$, $a+b\ge5x/8$. For the last inequality set $T=0$ to minimize and use $(X^2+X+1)/(1+X)=X+1/(1+X)$. The [opening-weight estimate](../moment/README.md#2-reduction-to-a-two-vote-swap) follows from $b-f\ge2x(1-X)(24-11T)/(F_0D_0)$, $b+f\ge2x(1+X)/F_0$, and $(1+X)(2X-1)-2(2-X)(2X^2-1)=(1-X)(3+2X-4X^2)\ge0$. Thus
$$
 R\frac{b^2-f^2}{a^2-b^2}\ge\frac{2(24-11T)}{(8-5T)(1+a/b)}\ge L(T)=12/5+29T/50.
$$
The cleared remainder for the second inequality is $T^2(5416-1885T)$ over $50(8-5T)(40-13T)>0$.

Write $F=T_1 W$, $H=T_1 V$ and $N_i(u)=P(iu,1)(V-W)(K(iu,1))$. Then $H=F+N_++N_-$ and
$$
 A(a)+D(a)-E(b)\le T_zF(a)-T_zF(b)+\sum_i[q_aN_i(s_a)-T_zN_i(b)].
$$
On third confirmation F bounds the continuation by adding at least the suppressed fifth gain on fourth confirmation. On fourth dissent followed by fifth dissent voter six is suppressed, accounted for by W. Third dissent permits the unstopped bound H. If $a\ge z$ omit the $q_a$ terms.

For $z>a$, $q_a(s_b-s_a)\le(a-b)/4$ since
$$
 q_v|s_v'|=(z-v)[2-t(z^2+2zv-v^2)]/[4zD(-v,z)]\le(2-tz^2)/8,
$$
using $D(-v,z)\ge2(1-v/z)$. Also $r_v-s_v\le v$ by clearing denominators. Let $n=\sqrt{N_-(s_b)}$, $\ell=s_b-s_a$, $j=r_b-s_b$, $l=1/\sqrt5$. Given $-(\sqrt{N_-})'\le l$, the minus residual is bounded above by
$$
 q_a[(n+l\ell)^2-n^2-(n-lj)_+^2]\le 2q_a l^2\ell(j+\ell)\le3(a^2-b^2)/50 .
$$
Maximize in $n$ on both pieces and use $j+\ell\le a$, $a/(a+b)\le3/5$. For $c\le1/2$, $N_+=0$. In the high extension, $v=K(u,1)$ for $u\le1/2$ gives
$$
 -N_+'(u)\le d\,v[2+t(2u-1+u^2)][2+t(c^2-3v^2)]/(16c)\le d/4.
$$
Only the decreasing probability of fifth dissent can cost, and its factor in $c$ is convex on $[v,1]$. At $c=v$ use $2u-1+u^2\le1/4\le2v^2$ and at $c=1$ use $v\le3/4$, both brackets at most $9/4$. This bounds the plus residual by $d(a-b)/16\le3(a^2-b^2)/20$. The total cost is at most $21/100$ in squared-input units on the high extension, and zero suffices in both ranges for $z\le a$.

For the square-root test put $v=K(-u,1)$, $Q=P(-u,1)$, $h=-v'$, $A_0=-Q'$, $s=K(-v,c)$, $q=P(-v,c)$ on $v<c$. On $s<d$, $N_-=Qq(d-s)^2/d$. Use $q/s=D(-v,c)^2/(4c)$, $ds/du\le h/D(-v,c)$, $q\le(c-v)/(2c)$. Differentiating gives an upper bound $A\sqrt{s/d}+B(1-s/d)$ for $-(\sqrt{N_-})'$. For $c\le1/2$ use $Q\le v\le c$, $d\le c$ to take $A=h/2$, $B=A_0\sqrt{(1/2-v)/(8Q)}$. For $c\ge1/2$ use $q_u/q\ge h/(c-v)\ge h/(1-v)$ to take $A=h\sqrt{Q/2}$, $B=(A_0-Qh/(1-v))_+\sqrt{(1-v)/(8Q)}$. The [low](../six_inc/verify.cpp) lines 13–22 and [high](../six_inc/high.cpp) lines 7–18 checks give $A^2+B^2\le1/5$. Apply Cauchy using $s/d+(1-s/d)^2\le1$. The residual joins zero continuously at both cutoffs.

### Low curvature checks

For squared input $X\le z^2$ let $M_z(X)=X+(z^2-X)(1-tX)^2/[(2-tX)^2-t^2Xz^2]$, the second moment from one vote. Above copy $M_z=X$. Its active slope at zero is $\beta(k)=(12-4k+k^2)/16$, $k=tz^2$. With $B=tX$, $j=t(z^2-X)/(1-B)$,
$$
 M_z'=1-\frac{(1-B)(1+j)}{4-jB}+\frac{j(1-B)(j-B)}{(4-jB)^2},\quad
 M_z''=\frac{2t[j^3+16-8j+4B(1-j)]}{(4-jB)^3}.
$$
Thus the slope is increasing up to a possible upward jump to 1. Its active partial in $j$ is nonpositive, so $M_z'\le(3+B)/4$. For $X\le1/4$, $M_z''\le34t/(15/4)^3<13t/20$. In particular $\beta(k)\le M_z'\le\beta(k)+13tX/20$ on that active interval.

On $0<v<c$ let $r=K(v,c), s=K(-v,c)$. Then $V''\ge1/c$ and $V'\ge 2v\beta(tc^2)/c$. For $d\le s$ only the base $c+v^2/c$ remains. For $d\ge r$ use $V=d+M_c(v^2)/d$. For $s<d<r$ use the M curvature above and note $V'$ is concave in $d$, since its $1/d$ coefficient from $q g_d(s)$ is $-P'(v,c)s^2+2qs\,s'\le0$. Use the two endpoints. These arguments apply to both low and high tests.

For $c\le1/2$ put $G=H-1-u^2=Q Y(v)$, $Y=V-2v$, $v=K(-u,1)$. Since $V'\le2$ by convexity and its linear tail, $0\le-Y'\le2-11v/(8c)$. Curvature gives $Y\le(c-v)(-Y')-(c-v)^2/(2c)$. With $Qh+A_0v=(1-u)/2$ this gives the [lower bound](../six_inc/README.md#3-scalar-estimates-for-the-last-ballots)
$$
 G'\ge-[cA_0-(1-u)/2]_+(2-11v/(8c))+A_0(c-v)^2/(2c).
$$
It is nonnegative through $u=1/3$ since $4(1-u)-3+3u^2=(1-u)(1-3u)\ge0$. For $QY$ use
$$
 (QY)''=3tuY/2+(1-3tuv)Y'/2+Qh^2Y'' .
$$
Here $v\le1/(2+u)$ so the middle coefficient is nonnegative. Hence $G''\ge-1$ and for $u\le1/2$ the bound improves to $-21/32$ since $v/c\ge1/2$. The slope jumps of G are nonnegative by convexity of H.

For $F-1-u^2$ replace Y by $g_c(v)+P(v,c)g_d(r)$. Bound $g_d(r)\le(c-r)^2/c$, discard the nonpositive derivative of the gain in its argument, and use $P'(v,c)\le(2+tc^2)/(4c)$. For the second derivative of the added term, the probability curvature is nonpositive, $2P'r'+Pr''=(1+3tvr)/(2c)>0$ multiplies a nonpositive derivative, and the last term is at most $2P(r')^2/r$. These are exactly W, Ws, Wss in [verify.cpp](../six_inc/verify.cpp) lines 23–32. Combining them with the product identity tests $F''\le27/10$. The code checks $G'\ge-u/5$ and $G'\ge-3u/50$ below $1/2$ on closed quarter cells $0\le u\le3/4$, $t\in[0,1]$, $c\in[1/8,1/2]$. If $v>c$ both tails vanish and $v\ge(1-u)/2\ge1/8$ explains the lower cutoff. At the shared $u=1/2$ endpoint the lower cell proves the sharper inequality too.

Since $F'(0)=0$ and $F'$ is continuous, $27u^2/20-F(u)$ has a nondecreasing convex even extension on this range. Averaging gives the upper bound $27[M_z(a^2)-M_z(b^2)]/20$. For $J(u)=H(u)-\lambda u^2$ with $J'\ge0$, $J''\ge-\eta$ and nonnegative slope jumps, use
$$
 (T_zJ)'=p_v'[J(r_v)-J(s_v)]+(p_vr_v'+q_vs_v')J'(r_v)
 +q_v|s_v'|[J'(r_v)-J'(s_v)] .
$$
The middle coefficient $v/z-p_v'(r_v-s_v)\ge v/(4z)$, so the result is at least $-\eta(2-k)v/8$. Copy has $J'\ge0$. Integrating yields a lower slope for E in squared input of $\lambda\beta(k)-\eta(2-k)/16$. For $z>a$ use $(.9,.8)$ and the upper active moment estimate. After the opening factor $12/5$ and the minus residual the slack is $(81k^2-132k+141)/1600>0$. For $z\le a$ all arguments are at most $1/2$. Use $(.97,.60)$, $\beta(k)\ge11/16$, moment slope at most 1 and no residual cost. This also gives strict slack by direct subtraction and covers a crossing of $z$.

### High curvature checks

For $Y=V,W$, $v_i=K(iu,1)$ and $B_i=(2+t(u^2+2iu-1))/D(iu,1)$, the independent checker differentiates quadratic test functions with arbitrary coefficients, giving the general identity
$$
 (T_1Y)''/2=\tfrac14\sum_i[Y'(v_i)+3itu\{v_iY'(v_i)-Y(v_i)\}+v_iB_i^2Y''(v_i)/2].
$$
Here $i$ is a real sign. [high.cpp](../six_inc/high.cpp) lines 19–65 takes a minimum for V and maximum for W. Copy contributes 2. On activity start with $c+v^2/c$. For $a=K(\sigma v,c)<d$, $l=1-a/d$ and $B=(2+t(v^2+2\sigma vc-c^2))/D(\sigma v,c)$, the added derivative and curvature from $P(\sigma v,c)g_d(a)$ are
$$
 \sigma[P'(v,c)g_d(a)-(c+\sigma v)Bl/(2c)],\qquad
 [-l(1+3\sigma tv(d+a)/2)+aB^2/(2d)]/c .
$$
Only confirmation enters W and its gain vanishes for $i=+1$ since $d\le K(1/2,c)$. The other W branch includes the active formula and the zero-gain base whenever possible. For V include the base at $d\le s$, both-active formula $d+M_c(v^2)/d$ at $d\ge r$ and mixed at $s\le d\le r$. The both-active code needs only $i=-1$ because $r\ge d$ for $i=+1$. At equality either matching smooth continuation suffices for integration. In the mixed lower bound the positive curvature term may take $d_U$ and $l\in[0,1]$ if $d_L=0$. The signed intercept term uses the original derivative expression even when a stronger isolated derivative lower bound is available.

Lines 66–110 bound $H''/2\ge h$, $F''/2\le j$ by extrema, and $H'/(2u)\ge\phi\ge h$, $F'/(2u)\le\psi\le j$ by cumulative averages, the latter required only from $u\ge d/24$. The cells end at $i/(4m)$, so testing $6iS\ge m d_L$ includes every required cell. An average inside one cell lies between the endpoint averages of the piecewise constant bounds. The first lower average is bounded by its first cell; H has nonnegative initial slope and upward jumps. F is even with continuous derivative and zero initial slope.

Use $\mu=\psi+(j-\psi)/16$. For $b\le v\le a$, $r_v\ge v\ge b\ge x/4\ge d/6$. Hence at most $1/16$ of the squared interval $[s_v^2,r_v^2]$ lies below $(d/24)^2$, giving $F(r_v)-F(s_v)\le\mu(r_v^2-s_v^2)$. Apply the preceding derivative identity to $J=F-\mu u^2$: the first two terms are nonpositive, and the last at most $2(j-\mu)(2-k)v/8$. On copy the upper slope in squared input is at most $\mu$. The analogous lower bound for E uses $\lambda=\phi,\eta=2(\phi-h)$.

For $z\le a$ checklo at $u=1/2$ thus requires
$$
 (12/5)[\phi\beta(t/4)-(\phi-h)/4]>
 \max(\mu,\mu(3+t/4)/4+(j-\mu)/4).
$$
For $z>a$, $u\le3/4$ and $tv^2\le T/4$. With $A=L(T)\phi-\mu$, $B=L(T)(\phi-h)+j-\mu$ the required lower slack before residuals is
$$
 A/2+[A(2-k)^2-2B(2-k)]/16-13\mu T/80 .
$$
The checker requires $A>0$ and this expression above $21/100$. It minimizes at $2-k$ equal to $B/A$ clipped to $[2-t,2]$. At any fixed $k$ the expression is affine in $T$, so checking both endpoints of $[0,t_U]$ suffices even with a changing minimizer. These strict tests imply $\phi>0$ and positive lower comparison slopes. The high domain is $(t,c,d)\in[0,1]\times[1/2,1]\times[0,3/4]$, contracted by $d\le K(1/2,c)$. The latter maximum is indeed at most $3/4$.

## Remaining decreasing openings

[direct.cpp](../six_fourinc/direct.cpp) lines 3–64 and [verify.cpp](../six_fourinc/verify.cpp) lines 8–87 cover the rest with $c\ge1/2$. Write $k=K(1/2,c)$.

| Domain | Enclosure |
|---|---|
| $d\ge3x/2$ | Direct, retain $y\le x$ |
| $k\le d\le3x/2$, $y\le x/2$ | Direct, replace second by zero |
| $k\le d\le3x/2$, $y\ge x/2$ | Direct or exchange, $r=y/x\in[1/2,1]$, $x\ge1/3$ |

Together with $d\le\min(k,3x/2)$ these closed regions overlap on every boundary. In row two the second copies, and the substituted zero goes last in each comparator. Restoring the positive ability at that position cannot decrease its score. The direct rivals are 345621, 346521, 245631. Sort original lower and upper endpoints independently for rank enclosures. The row-one bounds use $x\le2d/3$, $d\ge3x/2$ rounded out. Rows two and three take the lower $k$ and lower $2d/3$ for necessary floors. The row-three direct call converts grid coordinates by the exact factor four and uses $y=xr$.

[Direct arithmetic](../six_positions/bounds.cpp) lines 30–50 uses half magnitude. Ignoring stops gives the upper bound $\lceil x_U/4\rceil$ plus future gain at $\lfloor x_U/2\rfloor,t_L$ and upper suffix endpoints. The [unstopped monotonicity](../early_two/README.md) justifies the directions and separate rounding. The rival uses opposite endpoints, and can truncate at four. Otherwise subtract missing gains at the first decision, a lower amount from the incumbent and an upper amount from the rival. At 4–0 deduct both remaining unstopped gains, at 2–2 none, and from either orientation of 3–1 deduct the last gain exactly when quota occurs at five. Backward recursion on confirmation updates counts $(r,l)\mapsto(r+1,l)$ and dissent swaps them to $(l+1,r)$, including copies via confirmation probability one. The source checks the 4–0 decision as $r=4$ because its newly deciding ballot supports the current favorite.

### Opening secant

Take units $x$ through two votes. Use $T=tx^2$, $\delta=1-r$ and old/new agreement magnitudes $V,U$, old/new split magnitudes $f,a$, confirmation probabilities $Q,P$. The checker verifies $L=(Q-P)/\delta$, $D_V=(U-V)/\delta$, $D_f=(a-f)/\delta$ in lines 41–50. Their denominators are positive and the numerators are positive, even at the closure $r=1$. For the [opening second-moment bound](../six_fourinc/moment.md) it clears $64AB$ exactly to obtain the displayed $T^2(1+r)H$. With $u=r^2$, the first term of H is at least $-4u^2$, the second nonnegative and $284T^2\ge35T^3$, so $H\ge-644u^2+1404u-256>0$ by concavity and $1/4\le u\le1$. Thus the gain divided by $\delta$ in opening squared units is at least
$$
 f_0=(1+r)[1-T(1+(1-T)r^2)/4]/16.
$$
The bracket is nonincreasing in either parameter. Return to $M$ units. The moment derivative above is increasing in $B$ and decreasing in $j$ by the two partial derivatives checked symbolically. Slope lines 12–18 use the upper copy slope 1 at a crossing, exactly 1 if certain. Set $s=M'_{z,+}(x^2 V^2)$, $e=M'_{z,+}(x^2 f^2)$. For confirmation use a support at $V$ squared, for the split use one at $f$ squared, and for the reweighting term $L[M_z(x^2a^2)-M_z(x^2V^2)]$ use a support at $V$ squared. Since $s\ge e$, the increase through four in **magnitude** divided by $\delta$ is at least
$$
 x^2[s f_0-(s-e)(1-Q)D_f(f+a)]/2.
$$
This checks the orientation of the signed subtraction and the single factor $1/2$. With A and E now the expected remaining gains after an opening agreement or split, add $P\dot A+(1-Q)\dot E+L(E_1-A_0)$, where dots denote new minus old divided by $\delta$. Only a positive lower endpoint certifies.

### Common weighted recursion

[Eval](../six_front/verify.cpp) lines 20–72 and the extra and last calls propagate two endpoint values and the old-weighted secant. For old weight W, add
$$
 Wp_0\dot R_+ +W(1-p_0)\dot R_-+W\dot p(R_{+,1}-R_{-,1}).
$$
The signed lead $m$ becomes $1+im$ on relative sign $i$; quota is $2+k+|m|\ge8$ at suffix index $k$, tested before lookup. Add current gain only at indices 2 and 3 for $c,d$; at 3 it is terminal. The gain in magnitude is $g_h/2$. Its negative secant is the average of $(1-v/h)_+$, decreasing in both inputs and increasing in ability. For $u<h<v$ this is $(h-u)^2/[2h(v-u)]$, otherwise the linear average or zero. A common copy preserves magnitude and advances the count.

On active inputs $u,v$ the magnitude and confirmation probability secants per unit input are
$$
 i[1-t\bar K_i(h-i(u+v))]/\bar D_i,\qquad [2+t(h^2-u^2-uv-v^2)]/(4h).
$$
Clip both inputs at $h$, restore excess on confirmation only, take the hull with the copy slopes 1 or 0 on crossings. Direct differences narrow the result only when $\delta_L>0$. For probability secants multiply by W. The upper bound $3W/(4u)$ follows from $3/(4h)$ on activity and the active fraction $(h-v)/(u-v)\le h/u$ if $v<h<u$. The supplied ratios after the opening are $P/(xV)$ and $D(-1/2,r)^2/(4rx)$ in local scale T, extending even to $f=0$ by $P_i/K_i=D_i^2/(4h)$. After vote four use the parent mass times $D_i^2/4$ at global scale $t$. This avoids division by tiny $z$ and $c$. When the lower ability is zero an all-copy test precedes any required active formula. There is no probability secant at terminal $d$.

## Excluding $z<y$ with $x<y$

Write $U=K(x/2,y)$, $f=K(-x/2,y)$, $s=K(-U,1)$ and $q=K(U,1)$. Then $f<U<y$. First suppose $z\le U$.

1. If $c\le s$, every live input after the strongest is at least $s$ because the old third output is at most U. Both remaining gains vanish. Sorting the first three strictly improves expected squared magnitude by the [moment theorem](../moment/README.md).
2. If $c>s$ and $d\le K(-s,c)$, sorting strictly improves the unstopped value. For $z\le f$ insert the formerly copying voter before $x,y$ when $z<x$, or between $x,y$ when $z>x$. In the latter case $z>x/2$ and the mean magnitude strictly increases. Use Jensen and the strictly increasing even convex continuation $T_1T_cT_d$. For $f\le z\le U$ the [first increasing-convex comparison](../five_positions/README.md#second-position) applies, requiring no transport result for $z>U$. The new unanimous magnitude after three is at least U. Unanimity probability does not increase: reversing $y,z$ reduces the unanimous bias mass by the consecutive-vote lemma with signed input $x/2$, and sorting the first two if needed preserves this direction by [five_pair](../five_pair/README.md). To propagate the product, along confirmation the factor of new bias mass over old is $(h+v)^2/(4hv)$ on activity, decreasing in $v$ and then constant one. The input after the intermediate first two votes increases on sorting, also when the old second copies.
3. Under this sorted order unanimity after four is the only possible missed gain. A leader-favored 3–1 reaching quota at five has magnitude at least $c/2\ge d$. A trailer-favored 3–1 follows three unanimous votes and strongest dissent, giving input $s'\le s$. The vote for the leader produces $K(-s',c)\ge K(-s,c)\ge d$. A 2–2 cannot decide at five. The unanimous deduction is no larger than the incumbent's by the preceding mass and magnitude comparisons and decreasing unstopped future gain. Hence strict improvement survives stopping.

### Remaining copy charts

Use $c>s$, $d>K(-s,c)$ and the separated shortcut above. The [reduction](../six_midcopy/verify.cpp) lines 12–33 imposes closed necessary constraints. On $z\le f$ delete the copier and append it. Deferral and appending cannot reduce the value. At optimality both are equalities and the shortened five-list is optimal on its subset: any better one could also append $z$. Thus $d<x$ by five_last, $y>2/3$ by six_weakop and $c>1/2$ by six_thirdw, since $c>s$ makes it informative on the deferred order's unanimous-pair dissent. Also $c\le q$, else deletion recovers a positive gain at the next vote after three unanimous noncopying ballots. Substitute $z=0$ only on this chart and put it last in the rivals. On $f\le z\le U$ keep $z$ and contract $y_L$ by the **floor** of $4z_L/3$ from $U\le3y/4$. This avoids the historical upward-rounding issue. Equality at $z=f$ is allowed by both charts and $z=U$ overlaps the active test.

The six direct words, also used by the active chart, are 345621, 245631, 235641, 346521, 356421, 456321. The [additional comparisons](../six_midcopy/verify.cpp) lines 54–102 use [six_thirdw](../six_thirdw/verify.cpp) lines 6–49, 67–81 and 98–116.

* In half-magnitude units subtract the common value through $(x,y,1)$. On agreement the incumbent gets no earlier increment; on split at most $(z^2-f^2)_+/16$ from the one-observation moment. Average live gains with post-three lead 3 on agreement and 1 on either split branch. At four, from lead 3 only dissent continues at $-2$; from 1 the leads are 2 and 0. At five omit the terminal gain after quota, using the upper endpoints for the incumbent and lower for a rival.
* For inserted $h=c,d$ or positive $z$ let $A=\min(x,h)$, $Q=\max(x,h)$ and $m_j=\beta(tj^2)$. The first two $A,Q$ have expected square at least $(Q^2+m_QA^2)/4$. Apply Jensen at $y$ and improve further by three-vote moment sorting to get at least $m_y\max(h^2-(1-m_Q)A^2,m_Qh^2)/16$ over baseline. I0 floors each lower factor at the adverse endpoint. The sorted triple is $\min(x,h),\min(y,\max(x,h)),\max(y,h)$. The others decrease after 1. The lower tail can drop a nonnegative confirmation contribution even if the interval allows an active suffix.
* Only for the split chart with $c\ge1/2$, $x\ge z/2$, the extra test compares $(z,x,y,1,c,d)$. At four with output Z use $4c$ times half magnitude, giving $c^2+E Z^2-E L+4c\,E G_d$. Here $L=(Z-c)^2$ if quota and $(Z-c)_+^2$ otherwise. A strongest dissent has $Z\le1/2$ and never reaches quota. The incumbent's split output $b$ changes the baseline expected square by at most $\max(b^2-f^2,m_1(b^2-f^2))$. The new square increases at least $m_xm_ym_1 z^2/4$ by Jensen applied to the [ordered pair](../six_thirdw/convexity.md) $y,1$ after $z,x$. This is a separate polynomial prerequisite. The incumbent uses lower losses and upper live rebates, the rival upper losses and lower rebates. The signed mixtures in old4 use ceiling even for negative numerators.

### Third active at agreement

For $U\le z<y$, set $j=x/(2y)$, $r=z/y$, $T=ty^2$, $\delta=1-r$. In $y$ units $K(j,1)\le r$; in particular $1/2\le r<1$. Both orders $x,y,z$ and $x,z,y$ have active second and third formulas through equality. On the original third-voter boundary opposite probability is zero. In [active.cpp](../six_midcopy/active.cpp) lines 75–104 the order and ratio contractions preserve these hypotheses. The six direct candidates are checked at $(2jy,y,ry,c,d,t)$ on the finer grid by exact factor four.

For the exchange, write $J(h,k)=\sum_{\pm}P(\pm j,h)M_k(K(\pm j,h)^2)$ in local units, and $F=1-T[2-T+(10-4T)j^2]/4$. The [independent polynomial conversion](six_four.py) clears the active moment rational formula in an integer polynomial ring. If $J(r,1)=n/m$, $J(1,r)=p/q$, verify exact divisibility of
$$
 \frac{64(nq-pm)-4F(1-r^2)mq}{r(1-r^2)}
$$
and parity in $j,r$. The denominators are positive on actual active paths since $TK^2<1$ and $4-j_0TK^2\ge3$ for the moment parameter $0\le j_0\le1$. The auxiliary polynomial rectangle may include inactive formal points. After changing to squared variables, degrees are $(17,6,18)$ on $[0,1/4]\times[1/4,1]\times[0,1]$. In each axis $[l/d,h/d]$ of degree $N$, send exponent $k$ to index $i$ with weight
$$
 d^{N-k}\sum_{m=0}^{\min(k,i)}\binom{k}{m}(h-l)^m l^{k-m}\binom{N-m}{i-m}.
$$
This is the affine Bernstein coefficient scaled by $\binom Ni d^N>0$. There are 2,250 positive and 144 zero entries, no negatives. All 126 coefficients of third index zero and the 18 with second index 6 and third index 1 vanish. The [original sparse calculation](../six_midcopy/pair.py) counts the positive entries only. It follows that $16[J(r,1)-J(1,r)]/(1-r^2)\ge F$.

[Lines 31–74](../six_midcopy/active.cpp) use $y^2(1+r)F/32$ as the through-four magnitude secant lower bound. F is nonincreasing in $j,T$. For sign $e$ at two let $V=K(ej,1)$ and $U=K(ej,r)$ in local units. The initial rates of magnitude and confirmation probability are $-2(1-Tj^2)/[D(ej,1)D(ej,r)]$ and $j[2-T(r+j^2)]/(4r)$. The next confirmation rate is
$$
 \{\dot V[2+T(1-V^2-VU-U^2)]-V[2-T(r+V^2)]/r\}/4 .
$$
For sign $i$ at three use $\dot D=T[i(\bar V+\bar r\dot V)-(V+U)\dot V]$, averaging $V,U$ and $1,r$. The magnitude rate follows from $KD=h+iv$, giving $(1+i\dot V-\bar K\dot D)/\bar D$. Direct quotients only narrow this when $\delta_L>0$. The checker independently subtracts these rational formulas. Restore global $t$ and multiply the two magnitudes and their rate by $y$. The lead after a split is 1 and after agreement is $1+2i$. Use the weighted recursion above through vote four and the two terminal gains. At the third sign add old second mass times the third confirmation rate times the new child difference; at the second sign add and subtract the initial confirmation rate times the respective new expectations. This counts the rate of path mass exactly once.

## Arithmetic, replay status and checks

All accepted inequalities use integer bounds. Scale $2^{26}$ applies to six_last, direct and copying tests. The other checks use $2^{24}$. Interval products take four corners, signed floors correct negative truncation, ceilings negate floors, and division chooses the adverse endpoint by sign with positive denominator. For $K,P$, monotonicity in input, ability and scale follows by differentiation on the active side. At copy use unchanged confirmation and zero dissent, including in enclosed continuation probabilities. Threshold tie cases are included by closed tests and branch hulls. The nonnegative-only helpers are used on nonnegative gains and products. Empty intersections reject impossible coordinates only. Each bisection shares the integer midpoint. The square-root recursion in six_inc checks depth even if a width cannot shrink. Unresolved guard exits fail the driver. Absence of signed overflow is conditional on successful trapped builds and runs.

| Driver, test | Split controls and expected evidence |
|---|---|
| six_last | Derivative weighted widths equivalent to $(2,2,1)$, depth below 66. Continuations $(6,4,6,1)$ depth at most 70 and weights $(4,3,3,1)$ with guard at 73. Expected 3,507 derivative nodes, 16,611,788 continuation nodes (depth 46), then 1,355, 463, 2,867, 42,155 weight nodes. |
| six_inc | Low $(4,1,4)$ depth at most 65. Square-root longest side with guard 40. High $(1,3,2)$ depth at most 54 and $m=8,16,32,64,128,256$ according to depth. Expected 1,319 low leaves, 3,573 high leaves. |
| six_fourinc | First two rows $(4,2,6,5,4,1)$ depth at most 66. Last row $(5,6,5,3,3,2)$ depth at most 70. Expected 4,381,119, 484,843, 29,119,829 visits. |
| six_midcopy | Copy and split $(6,6,3,6,2,1)$ depth at most 68. Active $(5,6,4,5,3,2)$ depth at most 72. Expected 4,512,074, 47,168,577 and 33,449,315 visits. |

Both gates passed. `.venv/bin/python3 -B n7/audit/six_four.py tmp/n7/independent_audit --archive-only` verified 35 baseline files against SHA-256 `a37a164e21a633b945c9f61adcefcc2aa332a54b7d58e2369035610402a52244`, the symbolic identities, the independent dense polynomial and the ranks. Rational state likelihoods verified 144 last-pair comparisons including 44 ties, 144 opening swaps, all four reported local opening losses and the separate sorting obstruction. Independent probes of the actual C++ expressions checked 80 last-pair bounds, 320 curvature bounds, 60 opening and 72 active exchanges, and 32 copy comparisons including 24 scaled moment tests. These tests are diagnostics. The five central `full01` jobs were pending locally. After completion omit `--archive-only` to verify their driver and log hashes, successful exits and evidence. No reported visit count is used as proof without a clean replay.
