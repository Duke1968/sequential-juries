# Two five-vote candidates for a separated strongest voter

**Theorem.** Assume $C=a_7/a_6\ge2$. Take the five strongest voters, indexed $2,3,4,5,6$ from weakest to strongest. Observe them until a side has four votes or all five have voted. Every permutation maximizing the expected correctness of the posterior favorite belongs to
$$
 \{34562,24563\}.
$$
Thus every [canonical optimum](../opening/README.md) with exactly five informative positions has one of these initial blocks. In the [weak pair regime](../pair/README.md) these two scores suffice for the maximum. Keep all ties and use the insertion test there for the other maximizing orders. Both candidates are necessary even at $C=2$. The five strongest abilities $(8,9,10,11,22)/300$ give the unique maximizing five-vote order $34562$, and $(995,996,997,1000,2000)/20000$ give $24563$. Both have informative fifth voters. With the two weakest abilities $(1,2)/10^{15}$, both examples satisfy the weak pair criterion. The full seven-vote optimum then necessarily admits ties from the two possible tail orders.

The proof uses the [position theorem](../third/README.md), including its integer certificate at low ratios. It also uses three global polynomial signs proved in [middle.md](middle.md) by exact integer coefficients without subdivision. The other comparisons here are analytical. The [diagnostics](verify.py) do not enter the proof.

## 1. A perturbation of the second moment

Choose the two weakest abilities sufficiently small that the [weak pair theorem](../pair/README.md) applies. Every maximizing five-vote permutation followed by these two voters is globally optimal. Hence the strongest is fourth. This deduction concerns just the five fixed abilities, regardless of the actual bottom two. In any canonical optimum with five informative positions, the [active set theorem](../five/README.md) forces exactly these five voters first. Their truncated score must be maximal, since later gains vanish and a better five-vote permutation could be used first.

Normalize by $p=a_6$ and put $t=p^2<1/C^2$. Write $x,y,z,C,e$ for the five abilities in their current order. All except $C$ are at most one. Use
$$
 D(v,h)=2+tv(h-v),\quad K(v,h)=\frac{h+v}{D(v,h)},\qquad P(v,h)=\frac{(h+v)D(v,h)}{4h}
$$
for informative votes in the direction of signed prior $v$. Otherwise copy. Let $T_h$ average a continuation function over both votes. On magnitude $u\ge0$ its two arguments for even functions are $K(u,h),K(-u,h)$ when $u<h$, and just $u$ on copying.

A confirmation by $C$ leaves magnitude at least $C/2\ge e$. Thus a suppressed fifth voter would always copy and the objective equals the unstopped one. Let $u$ denote the magnitude after three votes. Since a confirmation leaves at most $(h+u)/2$ on an informative vote, $u\le7/8$. Up to a constant and positive scaling, the objective is the expectation of
$$
 f(u)=u^2+G(u),\qquad
 G(u)=\frac{(C-u)D}{4e}(e-k)_+^2,\quad D=2-tu(C+u),\quad k=\frac{C-u}{D}.
$$
Indeed the correctness is $1/2+p(C/4+\mathbb E f(u)/(4C))$. The fifth voter adds gain only after dissent by $C$. By [convexity of the posterior operators](../opening/README.md) the even extension of $f$ and each needed continuation are convex and increasing in magnitude. One can use the unstopped continuation itself beyond the displayed range.

**Derivative bounds.** On $0\le u\le7/8$,
$$
 0\le G'(u)\le u/2,\qquad -u/2\le G''(u)\le1/2. \tag{1}
$$
Use one-sided bounds on the second derivative at the threshold. On the active branch set
$$
 m=t(C+2u)e,\quad n=t(C+2u)k,\quad
 J=D(3k-e)-t(C+2u)(C-u)(e+k).
$$
Then $0\le n\le m<1$, $k'=-(1-n)/D$ and $G'=(e-k)J/(4e)$. For $J\ge0$ it suffices to set $e=C/2$ since $J$ decreases in $e$. Write $X=u/C\le7/16$ and $Z=tC^2\le1$. Then $2DJ/C$ is a quadratic in $Z$, with quadratic coefficient $X(1+X)(1-3X^2)\ge0$. Its derivative at one is $-2(X-1)(X+2)(3X^2-X-1)<0$ and its value there is $(1-X)^2(4-7X-3X^2)>0$. Also $J\le 2eD$ and $e-k\le u/2$, proving the first bound. Direct differentiation gives
$$
 J'=-3+2m+n(2-n)-2t(C-u)(e+k)\in[-4,0].
$$
For the lower bound replace $t(C-u)(e+k)$ by $m+n$. Now $G''=((1-n)J/D+(e-k)J')/(4e)$ gives (1) since $(e-k)/e\le u/C$.

## 2. Sorting the opening pair

Let $F=T_h f$ for any $h\le1$. On $0\le v\le1/2$ we claim
$$
 \frac{41}{64}\le\frac{dF}{d(v^2)}\le\frac54. \tag{2}
$$
The [second moment formula](../moment/README.md) gives
$$
 T_h(u^2)(v)=v^2+\frac{(h^2-v^2)_+(1-tv^2)^2}{(2-tv^2)^2-t^2v^2h^2},
$$
whose slopes in $v^2$ lie in $[11/16,1]$ by convexity, the slope at zero and $th^2\le1/4$. For the upper bound, $u^2/4-G(u)$ is even convex on the required interval by (1), so its expectation is nondecreasing in $v$. A convex extension by tangent lines outside the interval suffices to apply the posterior operator lemma.

For the lower bound assume $v<h$ and put $r=K(v,h),s=K(-v,h)$ and $P=P(v,h),Q=1-P$. We have $r\ge s$, $r\le3/4$, $r-s\le v$, $P'>0$, $Q|s'|\le1/4$. Indeed
$$
 r-s=\frac{2v(2-tv^2-th^2)}{4(1-tv^2)-t^2v^2(h^2-v^2)},\qquad
 Q|s'|=\frac{(h-v)[2-t(h^2+2hv-v^2)]}{4h[2-tv(h+v)]}.
$$
Differentiating $Pr+Qs=h/2+v^2/(2h)$ gives $Pr'+Qs'=v/h-P'(r-s)\ge0$ since $P'\le(2+th^2)/(4h)$. Thus
$$
 (T_hG)'\ge Q|s'|[G'(r)-G'(s)]\ge-3v/32,
$$
using $G''\ge-3/8$. This proves (2), also valid on copying.

The [opening weight argument](../moment/README.md) now sorts the first two strictly. To recall the argument, let the weaker be $X Y$ and the stronger $Y$. For $X\le1/2$ the reversal leaves constant magnitude $Y/2$, while the increasing pair has a larger mean. For $X>1/2$ use the notation $m,d,a,R,\delta$ from that reference. Jensen bounds the improvement divided by $\delta>0$ below by
$$
 F(Ym)-F(Ya)+R[F(Ym)-F(Yd)].
$$
All three arguments are at most $1/2$. This is positive if $m\ge a$ because $m>d$. Otherwise use $R(m^2-d^2)>2(a^2-m^2)$ from the same reference and the slope ratio $80/41<2$ in (2).

## 3. Moving the largest of the first three to third

Now $x<y$. Suppose $z<y$ and put $r=K(x/2,y)$, $s=K(-x/2,y)$, $Q=P(-x/2,y)$. If $z>r$, the [middle swap](middle.md) gives a strict improvement by exchanging $y,z$. Then sort the first pair again if necessary.

For $z\le r$ compare both arrangements against observing $x,y$ alone before $C,e$. The original gain from $z$ is at most
$$
 \frac54 Q\frac{(z^2-s^2)_+}{4}=\frac{5z^2}{64}D_0,\qquad
 D_0=4Q(1-s^2/z^2)_+<\min(1,4x/y).
$$
Indeed $z$ can only change the disagreement branch. Since $5u^2/4-f(u)$ is convex by (1), Jensen bounds the increment by $5/4$ times its second-moment increment. The bound on $D_0$ is the [rotation estimate](../four_rotation/README.md), obtained by $s/r\ge(1-x/(2y))/(1+x/(2y))$.

Put $x,z$ in increasing order before $y$. By convexity of $T_y f$, the increase is at least its supporting slope at $x/2$ times the increase in mean magnitude. By (2) this is at least
$$
 \frac{41z^2}{512}
 \begin{cases}
 1,& z\le x,\\
 X(2-X)^2,&X=x/z<1 .
 \end{cases}
$$
The factor exceeds $D_0$. For $2/5\le X<1$ it is at least one. For $X<2/5$, $z\le r\le y/2+x/4$ implies $z\le 5y/9$, so $X(2-X)^2>4x/y$. Since $41/512>5/64$, the comparison is strict.

## 4. Excluding the second strongest from fifth

Assume $x<y<z<e$. Raise $z$ to $e$ and lower $e$ to $z$ along a path preserving $z^2+e^2$. The prior $v$ entering vote three always satisfies $v\le3z/4$ with respect to the variable third ability. Differentiate with respect to the third squared ability while holding the last fixed. The second-moment term has derivative at least $(1-tv^2)/4$ by the [moment formula](../moment/README.md). Both posterior magnitudes increase, so by (1) the only possible loss in $G$ comes from decreasing the mass of confirmation. Its absolute derivative is at most $v/(4z^3)$, and the difference in the two $G$ values is at most $vz/4$. Indeed $K(v,z)^2-K(-v,z)^2\le vz$, proved in [middle.md](middle.md). The resulting lower bound is
$$
 \partial_{z^2} T_z f(v)\ge(1-tv^2)/4-v^2/(16z^2).
$$
For any incoming magnitude $u$, if $e>k$ write $w=k/e$. Then
$$
 \partial_{e^2}G(u)=D^2w(1-w^2)/8\le D^2/(12\sqrt3).
$$
At or below the threshold this derivative is zero.

If $t\le1/8$, the lower bound for the third position is at least $101/512>1/(3\sqrt3)$. Otherwise it is at least $23/128$. For $u\ge1/2$ use $D\le 2-5/32$ in the last derivative. For $u<1/2$ use $w\ge3/4$ on the active branch. Both upper bounds are less than $23/128$. Hence the exchange strictly improves the expectation. We conclude $z=1$, leaving $34562,24563,23564$.

## 5. Excluding the third-strongest from fifth

The [second-position comparison](second.md) proves that when $x<y<e$ and $z=1$, exchanging $y,e$ strictly improves the objective. Thus $23564$ loses to $24563$, proving the theorem.

## Reproduction and limitations

Run `python3 n7/topfive/coefficients.py` with SymPy for the coefficient proof. The standard-library [verification script](verify.py) checks every permutation at 227 rational profiles, the conditional improvements and both seven-vote examples against all 5,040 orders.

For unrestricted ratios the [C++17 search](search.cpp) compared all 120 orders on 250,000 profiles. No score exceeded the best of $34562,24563,23564,34652,35642,45632$ by more than $10^{-12}$ in units of the largest ability. This is floating-point evidence only. Whether these six orders suffice below $C=2$ remains open.
