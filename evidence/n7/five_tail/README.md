# Rotating the weakest of five to the front

Normalize by the largest ability $M$, put $t=M^2$ and measure public bias in units of $M$. Stop at four votes for either side or after five ballots and take the posterior favorite. Write $\rho_5$ for correctness.

**Theorem.** If $0<w<x<y<1$ and $w\le e\le1$ then
$$
 \rho_5(w,x,y,1,e)>\rho_5(x,y,1,w,e).
$$
This excludes $34625,35624,45623$ respectively by $23465,23564,24563$ in ranks $2,\ldots,6$. For canonical orders with five informative positions, the remaining gains vanish, so [deferral](../opening/README.md) gives strict exclusion in the original problem.

Swapping the last two can fail in all three comparisons simultaneously. For abilities $(755,759,783,785,1000)/70000$ in ascending order the old words exceed their respective swaps by $3248,2575,163$ units of $10^{-10}$ rounded down. The [diagnostics](check.py) verify this by two exact recursions.

## 1. Removing stopping

On a path of unanimous support in one direction, sorting two adjacent abilities into increasing order weakly decreases the path probability times its posterior bias by the [consecutive-vote lemma](../suffix/README.md#two-consecutive-votes-against-the-leader), applied in the direction of unanimity. The bias itself weakly increases, as follows.

Temporarily in physical units, let $0<a<b<1$, $v\ge0$ be the input and $h_j$ the magnitude after confirmation by $j$. For $v\ge a$ the weaker voter copies in both orders. For $v<a$ and $h_b\ge a$ the old final magnitude is $h_b$, strictly below the new one by monotonicity. Otherwise both orders are active. Put $g(u)=\operatorname{atanh}(u/2)$. Confirmation by $j$ adds $g(j-v)$ to the hyperbolic arctangent of the bias, since $h_j=(v+j)/(2+v(j-v))$. The change from the swap is
$$
 g(a-v)+g(b-h_a)-g(b-v)-g(a-h_b)
 \ge (h_b-h_a)/2-\tfrac49(h_a-v)(b-a)\ge 0.
$$
The first bound uses $g'\ge1/2$ and $g''\le4/9$ on $[0,1]$, comparing increments on two intervals of length $b-a$ shifted by $h_a-v$. The second uses $(h_b-h_a)/(h_a-v)=2(b-a)/[(a-v)(2+v(b-v))]$ and $2+v(b-v)\le9/4$.

Further confirmations preserve both inequalities by the [confirmation formula](../five_pair/README.md#1-opening-and-stopping). Therefore sorting the first four by adjacent swaps weakly decreases the unanimity probability and increases its conditional magnitude. The sole deduction from observing all five ballots is the fifth gain suppressed by unanimity after four ballots. This conditional gain decreases with magnitude, so it suffices to prove the strict comparison without stopping.

## 2. The worst fifth voter

Return to normalized units and use expected absolute bias as score. Write $T_b$ for one observation and $f(v)=|v|$. At magnitude $v<b$ the new magnitudes are $K(\pm v,b)$ with probabilities $P(\pm v,b)$, where
$$
 K(v,b)=\frac{b+v}{2+tv(b-v)},\qquad P(v,b)=\frac{(b+v)[2+tv(b-v)]}{4b}.
$$
At $v\ge b$ the magnitude is unchanged. Write $M_b(s)$ for the expected squared magnitude with squared input $s$. By the [moment formula](../moment/README.md#1-one-observation),
$$
 M_b(s)=s+J_b(s),\qquad J_b(s)=
 \frac{(b^2-s)_+(1-ts)^2}{(2-ts)^2-t^2 s b^2}.
$$
Use zero for the increment on copying. It increases with $b$ and decreases with $s,t$. For $b,s$ use the moment lemma, and for $t$ the derivative has sign given by $-s[2-t(s+b^2)]$ on the active piece.

Compare to observing $x,y,1,e$ without $w$. Multiply all scores by $2e$. The old extra gain from $w$ after the first three is exactly $\mathbb E J_w(U^2)$ where $U$ is the magnitude after $x,y,1$. Indeed,
$$
 2e T_e f(v)=e^2+v^2-(|v|-e)_+^2,
$$
and the positive part vanishes before and after any informative $w$ since $w\le e$. Thus the old extra gain is independent of $e$ in this scale. The new gain from prepending $w$ instead is nondecreasing in $e$. Differentiating $2eT_ef$ gives $2\max(e,|v|)$, an even convex function. Its expectation through $T_x T_y T_1$ is even convex by the [posterior operator lemma](../opening/README.md#2-convexity-when-all-votes-are-observed), applied by adding $\varepsilon|v|$ and taking a limit. Evaluating at $w/2$ therefore gives at least its value at zero.

It suffices to take $e=w$. For $w\le1/8$, the old extra gain is zero, since the input to voter $1$ after $x,y$ is at most $3/4$ and even a dissent leaves magnitude at least $1/8$. Prepending $w$ strictly improves by strict increase of $T_xT_yT_1T_w f$.

## 3. Low range $1/8\le w\le7/8$

Let $V$ be the magnitude after $x,y$ and $V'$ after $w,x,y$. Write $U,U'$ for the respective magnitudes after the subsequent unit voter. The new score minus the old at $e=w$, in the scale of §2, is
$$
 w\,\mathbb E(V'^2-V^2)
   +\mathbb E(w-U')_+^2
   -\mathbb E[(w-U)_+^2+J_w(U^2)].
$$
Indeed $2w T_1 f(v)=w(1+v^2)$. The [verifier](verify.cpp) directly bounds the last two expectations by nested two-point averages. It uses zero for the positive term if that already suffices.

For the first difference put $\beta_b=(12-4tb^2+t^2b^4)/16$, $d=x^2/4$ and let $A$ be the magnitude after $w,x$. The moment lemma gives $M_b'(0)=\beta_b$ and $M_b''\ge9t/32$ on the active range, since $k^3+16-8k\ge9$ for $k\in[0,1]$ there. Thus
$$
 \begin{aligned}
 \mathbb E A^2-d &= M_x(w^2/4)-M_x(0)
     \ge (\beta_x+9tw^2/256)w^2/4,\\
 \mathbb E(V'^2-V^2)&=\mathbb E[M_y(A^2)-M_y(d)]\\
 &\ge(\beta_y+9td/32)(\beta_x+9tw^2/256)w^2/4
    +(9t/64)\mathbb E(A^2-d)^2.
 \end{aligned}
$$
All these ballots are active since $A\le x\le y$. The checker first tries the simpler lower bound $\beta_x\beta_y w^2/4$.

## 4. High range $7/8\le w<1$

All first four votes of the two orders use active formulas, including continuous endpoints, since the maximum possible magnitude through three votes is $7/8$. By §2 the score difference is at least
$$
 D-(q-w)_+^2,
 \qquad D=\mathbb E U'^2-\mathbb E M_w(U^2),
$$
where $q$ is the magnitude after four unanimous unit voters. It bounds $U'$ by monotonicity, and we have dropped the nonnegative correction on the old side. The ratio $(q-w)_+^2/(1-w)$ decreases with $w$, allowing an upper bound at the left endpoint of the box.

Compute exact finite differences for $D$ before bounding them. Write $\delta$ for new minus old and a bar for the arithmetic mean. In each subtree the checker retains the old and new expected final squared magnitudes along with the coefficients of their difference in the incoming magnitude difference and the remaining ability differences.

For voter four let $a,b$ be the old and new squared inputs, $z=ta,\ g=tb$ and $L(z,B)=4(1-z)-z(tB-z)$. The terminal difference is
$$
 M_1(b)-M_w(a)=
 (b-a)\frac{12-4t+t^2-(8+t)(z+g)+(5+4t)zg}{L(z,1)L(g,1)}
 +(1-w^2)\frac{4(1-z)^3}{L(z,1)L(z,w^2)} .
$$
This follows by subtraction. Factor each difference of squares. The first fraction, a secant of $M_1$, increases with each squared input and lies in $[9/16,1]$ by convexity and the derivative bounds. The second fraction decreases with $a$ since it averages $\partial_{h^2}M_h(a)$ over $w^2\le h^2\le1$, decreasing in $a$ by the moment lemma.

For voters two and three let $v$ be incoming magnitude, $h$ ability, $u=\pm v$ and $Z=2+tu(h-u)$. Subscripts $0,1$ distinguish old and new. The secants for a magnitude $k=K(u,h)$ and the confirmation probability $p=P(v,h)$ are
$$
 \begin{aligned}
 \overline Z\,\delta k&=[1-t\bar k(\bar h-2\bar u)]\,\delta u+
                         (1-t\bar k\bar u)\,\delta h,\\
 4\delta p&=\left[t\bar h+
    \frac{(2-t(v_0^2+v_0v_1+v_1^2))\bar h}{h_0h_1}\right]\delta v+
 \left[t\bar v-\frac{\overline{v(2-tv^2)}}{h_0h_1}\right]\delta h .
 \end{aligned}
$$
These follow from $Zk=u+h$ and $4p=2+tvh+v(2-tv^2)/h$. For conditional values $R,S$ on confirmation and dissent, use
$$
 \delta[pR+(1-p)S]=\bar p\,\delta R+(1-\bar p)\,\delta S+
                   \overline{R-S}\,\delta p .
$$
The resulting expansion is $D=E(1-w)-A(x-w)/2-B(y-x)-C(1-y)$, with $A$ the incoming coefficient at vote two and $B,C,E$ the coefficients of votes two through four. It suffices that $E-\max(A/2,B,C)$ exceed the upper bound on the correction ratio. The checker also tries the direct expansion subtracting that ratio bound times $1-w$.

## 5. Coverage and checks

Run `sh n7/five_tail/run.sh`. The proof uses the [integer intervals](../five_positions/fifth.cpp) with outward rounding at $2^{-24}$ and signed overflow traps. For active input $v\ge0$, confirmation magnitude increases with $v,h$ and decreases with $t$. Dissent magnitude decreases with $v$ and increases with $h,t$. Dissent probability decreases with $v,t$ and increases with $h$. The inherited endpoint enclosures combine these facts with $K(v,h)\ge v$, $K(-v,h)\le h/2$ and probability bounds. A weighted average uses the adverse probability endpoint for each bound.

Boxes have coordinates $(w,x,y,t)$ with closed endpoints, intersected with $w\le x\le y$. Low-range roots use the twelve consecutive $w$ intervals of width $1/16$ starting at $1/8$, with $x,y$ from the left endpoint to 1. The high root has $w,x,y\in[7/8,1]$. Both include $0\le t\le1$. Unresolved boxes bisect their widest weighted side, with weights $(6,2,3,1)$ and $(5,5,5,2)$ respectively. The high checker also subdivides boxes spanning $[1/2,3/4]$ in the interior of their $t$ interval. The two parts accept 101,621 and 73,316 leaves at maximum depths 24 and 22, including empty intersections. The independent rational diagnostics check 292 rotations, including 124 threshold cases.
