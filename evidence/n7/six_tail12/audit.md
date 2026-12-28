# Independent audit of the strongest-third exclusions

## Rank coverage

For $(x,y,1,w,c,d)$ the [fourth-voter theorem](../six_wtail/README.md) gives $x<y$, $y>2/3$ and $w>\max(1/2,c,d)$, including ties in the objective. Once the [first comparison](../six_thirdx/README.md) excludes $x<d$, the outstanding violation of $x>\max(c,d)$ is exactly $d<x<c$. The [higher comparison](../six_thirdx/higher.cpp) excludes that violation. It retains $x>c$.

Its four closed quarters cover $x\in[0,1]$. The endpoints propagate $d\le x\le\min(y,c)$. The additional bounds on $w$ relative to $c,d$ need not be imposed. Direct comparisons sort the ability endpoints independently. The exchange of three and four is used only when $w\ge K(K(x/2,y),1)$, which permits the active formulas on both opening branches up to equality. The test never invokes the first-last exchange in this region. In magnitude units the through-four secant at squared input $B$ is
$$
 \frac12\left[1-\frac{M_1(B)}w-(1+w)\frac{4(1-tB)^3}{D_1D_w}\right],
 \quad D_h=(2-tB)^2-t^2Bh^2.
$$
The code bounds the fractional term above by $(1-tB/2)/4$ using $D_h\ge4(1-tB)(1-tB/4)$. The remaining path terms apply the product rule to mass and continuation gain. The signed margin is $1+j(1+im)$ after the two updates.

Thus $x,y,w$ occupy ranks $3,4,5$ with $x<y$. If $y<w$, the two orders are $346521,346512$. If $w<y$, the four orders are $356421,356412,456321,456312$. The [tail comparison](README.md) covers the latter two increasing tails only. It leaves the $346512$ case separate.

## Reversal and insertion

After an initial split the third margin is one. A tie therefore requires dissent at $w$. When $w=l$ the corresponding dissent from $l$ has zero mass, so the minimum uses the branch from $h$. A box crossing $w=l$ uses the conservative lower bound zero. An opening agreement can tie only after dissent then confirmation, leaving magnitude at least $w/2$. Hence $c\le R$ forces copying at every tie. At 3–1, reversal improves strictly wherever $c$ is informative. At a maximizing order in this region, every conditional difference must vanish. This proves both copying and score preservation.

For the remaining boxes I checked both signed active and clipped expressions in **harm** by symbolic subtraction. With signed trailer bias $v$ in units of $d$, $|v|<a=c/d$ and $L=td^2$, the common expression is
$$
 1-\frac{v^2}a+
 \frac{P_L(v,1)(a-K_L(v,1))_+^2/a-P_L(v,a)(1-K_L(v,a))^2}{1-a}.
$$
At ties the two signed differences double-count the first gain, so subtract $1-b^2/a$. The independent moment estimate uses the monotone penalty $(k-a)_+^2/[a(1-a)]$, whose derivative is nonpositive. The fallback zero at 3–1 and $-1$ at a tie are valid lower bounds.

For prepending $d$, the second-moment gain after $d,x$ and the [ordered-pair lemma](../six_thirdw/convexity.md) give the stated second-moment improvement. In the tangent estimate, differentiating the first confirmation loss produces the two terms of **coef**. The dissent-side loss decreases and may be dropped. The old tail bound includes probability $rD^2/(4w)$ exactly once, leaving the factor $D^2/4$ under the chosen scaling. Only an all-confirming history suppresses the rival's $w$ ballot.

## Verification

The exact diagnostics passed 114 profiles with $d<x<c$, 408 conditional tail cases, 120 insertion estimates and four full scans of 720 orders. The signed conditional identities also passed independent symbolic checks. I did not repeat the large interval traversals.
