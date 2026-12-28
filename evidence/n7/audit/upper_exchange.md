# Upper fourth-position exchange

For $7/8\le w<1$ compare $(x,y,1,w,c,d,e)$ to $(x,y,w,1,c,d,e)$ conditionally on the opening. This covers [the two upper branches](high_third.md). These arguments use the [last pair](last_pair.md), [moment slope](moment.md), [polynomial audit](high_four.md) and [18 independent checks](high_third.py).

## Input and cuts

Agreement gives margin $m=2$ and $4/11\le a\le3/4$ by the monotonicity of $K(x/2,y)$ and $x,y\ge1/2$. Since $x<c$, also $a\le K(c/2,1)\le1/2+c/4$. On a split, $m=0$ and $1/8\le a\le4/9$, using $y>x$ and $K(-1/4,1)$ at $t=1$. Thus confirmation after vote three gives at most $(1+a)/2\le7/8$, and dissent gives at most half. Votes three and four are active up to null boundary outcomes.

* For $d<c$ use [thirdmiddle7](../thirdmiddle7/high.cpp#L6). Ordinary and LOWER_INPUT panels split agreement at $K(d/2,d)\ge2d/3$ and dissent at $d/4$. The extra contraction $d\le3a/2$ applies only on the upper agreement piece. No ordering of $x,d$ is needed. A fifth copy precludes all later gains because $c>d>e$.
* For $c<d$ use [q0sixth](../q0sixth/high.cpp#L112). The inequalities $x<c<d<w$ and $e<c$ hold. Confirmation when vote five copies can leave material gains at six. The code restores the unclipped magnitude by maximum, taking a hull with slope one when necessary.

Both use $c$ eighths 4–7, $d\in[1/2,1]$, $t\in[0,1]$ and closed $w\in[7/8,1]$. These are 24 initial charts.

## Through four

Use $X=a^2$, $V=tX$, $k_h=t(h^2-X)/(1-V)$, $D_h=4-k_h V$. For the expected square $H_h=X+(h^2-X)(1-V)/D_h$,
$$
 \frac{1+H_w-w-H_1/w}{1-w}
 =1-H_1/w-(1+w)L,\qquad L=\frac{4(1-V)}{D_1D_w}.
$$
This is the secant in $4(\rho-1/2)/M$ units. Both $H_1$ and $L$ decrease weakly with $t$. For $H_1-X$ the logarithmic derivative has numerator $X[-4+2t(1+X)]$. For $L$ use $-\partial_t\log((1-V)D_w)\le-\partial_t\log((1-V)D_1)$, immediate on differentiating in $w^2$. Thus the log derivative is bounded by $X[-4+4t-t^2X(1-X)]/[(1-V)^2D_1]$. The secant is concave in $w$ because $(1+w)/D_w$ is convex. Take both endpoints.

The [separate endpoint bound](../q2top/high.cpp#L7) uses $X_U$ for $H_1$ and $X_L$ for $L$. Indeed
$$
 -L_X/t=\frac4{D_1D_w}\left(1-\sum_{h=1,w}\frac{k_h-V}{4-k_hV}\right)\ge0.
$$
For the [joint endpoint](../q0sixth/high.cpp#L52), put $f=k_1+k_w$. The tangent at $k=0$ of $(k-V)/(4-Vk)$ gives
$$
 -L_X/t\le\frac{1+V/2-(4-V^2)f/16}{4-Vf}
 \le\frac14+\frac V8
$$
since $4-4V-3V^2\ge0$ on $[0,9/16]$. At $t=0$ use $L_X=0$. The derivative of $H_1$ decreases in $k_1$ at fixed $V$, so it is at least $9/(4-V)^2\ge9/16+9V/32$. Thus the joint secant decreases strictly with $X$.

## Remaining histories

Write dots for new minus old over $1-w$. At sign $i$, third magnitude and probability satisfy
$$
 \dot u=-2(1-ta^2)/[D(ia,1)D(ia,w)],\quad
 \dot p=ia(2-ta^2-tw)/(4w),
$$
where $D(s,h)=2+ts(h-s)$. At four difference $KD=h+s$ by the midpoint product rule, and use $P(s,h)=1/2+s[2/h+t(h-s^2/h)]/4$. This produces the implemented magnitude and probability secants. Both product expansions of the mass agree. Intersection with endpoint differences occurs only at positive lower exchange gap.

Unanimity stops. Other margins $g=1+j(1+i m)$ are $0,\pm2$. The fifth gain uses the clipped secant of $(c-v)_+^2/c$. With $c<d$ the second estimate uses the two-step moment polynomial over $X\le9/16,w^2\ge49/64$. Subtract the whole hypothetical square on unanimity and the positive overshoot square on a live confirmation. Dissent has magnitude at most $1/2$. The moment denominators are strictly positive on the physical domain. The independent expansion gave 2,250 positive entries and 18 zero entries in the rectangular array.

At a live fifth sign $j$, only $|1+jg|=1$ continues. The tangent to the remaining pair gain bounds its weighted change by $\dot p J(v)+p'\dot v J'(v)$. The old copy side has zero as supporting slope. In [edge](../third_high5/high.cpp#L7) take $e/d\le1$. In [sixmid](../q0sixth/high.cpp#L7) use $e/d\le c/d$. Both enclose normalized posterior endpoints under HIGH_SIXTH_PAIR. The [convexity and tangent proof](last_pair.md) holds for both signs through $td^2=1$.

Each driver requires a strictly positive lower bound. It checks both children at a shared cut, with at most 95,000,000 visits per panel and depth below 45. Signed overflow trapping and the inherited outward operations remain computational dependencies.
