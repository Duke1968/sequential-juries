# A decreasing opening with the strongest third

**Claim.** In the five-observation score with quota four, $(xY,Y,1,w,e)$ strictly beats $(Y,xY,1,w,e)$ when $0<x<1$ and $0<e\le Y\le w<1$. Here abilities are divided by $M=a_7$ and $t=M^2$. This excludes $43652$ and $42653$.

Use the [opening comparison](../five_pair/README.md), rescaling the first two abilities by $Y$. The lost last gain under unanimity weakly decreases. Write $G=T_wT_e|\cdot|$, $F=T_1G$ for the unstopped continuation, $T=tY^2$, and
$$
 d=\frac{2(2x-1)}{8-T(2x+1)},\quad a=\frac{2(x+1/(1+x))}{8-T(1+x^2)},\quad
 \alpha=\frac{(8-5T)(2x^2-1)+T(1-x)(2x^3+4x^2-4x-3)}
 {(2x-1)(24-T(2x^2+7x+2))}.
$$
Only $x>1/\sqrt2$, $0<d<a\le1/2$ and $\alpha>0$ need checking. We need
$F'_+(j)>\alpha F'_-(k)$ at $j=Yd,k=Ya$. Dropping the negative cubic term and using $2x^2+7x+2\le11$ bounds $\alpha$ by $(2x^2-1)/(3(2x-1))$, increasing here.

## Bounds used by the checker

For $|v|<h$ put
$$
 D=2+tv(h-v),\quad K(v,h)=(h+v)/D,\quad P(v,h)=(h+v)D/(4h),\quad
 B(v,h)=hP(v,h)\partial_vK(v,h)=\frac{(h+v)(2+t(2vh-h^2+v^2))}{4D}.
$$
In particular $0\le B(-v,h)\le(h-v)/4$ for $v\ge0$. By convexity $L(v)=wG'(v)$ is nondecreasing. It is $w$ above $w$. Below $w$ write $r=K(v,w), s=K(-v,w)$, $\lambda(h)=(1-h/e)_+$ and $H(h)=e\lambda(h)^2/2$. Differentiating gives
$$
 L(v)=v+\frac{2+t(w^2-3v^2)}4(H(r)-H(s))-B(v,w)\lambda(r)+B(-v,w)\lambda(s).
$$
At equality with $w$ include both limiting values. With $\beta(z)=(12-4z+z^2)/16$,
$$
 v\min(1,\beta(tw^2)w/\max(r,e))\le L(v)\le\min(w,3v/2,v+e/8)\quad(0<v<w).
$$
The [two-vote slope formulas](../five_slope/README.md) give the first bound by concavity in $e$ on $[s,r]$ and the upper bound $3v/2$. For the last bound use $s\ge(w-v)/2$ and maximize $(w-v)(1-(w-v)/(2e))_+/4$. When $e\le r$, $L(v)\ge v-3e/8$ by the displayed derivative.

For $F$ set $r_u=K(u,1),s_u=K(-u,1),\Delta_u=L(r_u)-L(s_u)$. Convexity bounds $w(G(r_u)-G(s_u))$ between the endpoint slopes times $r_u-s_u$. Since $P'(u,1)(r_u-s_u)+B(u,1)-B(-u,1)=u$,
$$
 uL(s_u)+B(u,1)\Delta_u\le wF'(u)\le uL(r_u)+B(-u,1)\Delta_u .
$$
Use the appropriate one-sided slopes at every kink. For the lower bound, use $\min(u,B(u,1))$ of the coefficient of $\Delta_u$ to form a nonnegative weighted sum of endpoint slopes. Bound the remaining difference below by zero or the lower right slope minus the upper left slope, whichever is larger. If $w\le s_k$, $F'(u)=u$ on the comparison interval. If $r_k<w$ and $e\le K(-r_k,w)$, ballot five copies and the [second-moment formula](../five_slope/README.md) gives $\beta(t)u\le wF'(u)\le u$.

## Small $Y$

Suppose $Y\le1/32$ and $w>s_k$ (the copying case needs only $d>\alpha a$). On $[s_k,r_k]\subset[31/64,33/64]$ we have $L\ge0.46$. Its sole possible jump at $w$ is $(1-tw^2)e/4$. On smooth pieces $L'\le2$. Indeed below $w$ only $S_0=K(-v,w)<e$ needs attention. Then $w-v\le2e$, $w\le37/64$. Differentiating $S_0D(-v,w)=w-v$ gives $|S_0'|\le1/D\le1$ and $|S_0''|\le4$ since $D\ge1$, $|D'|\le(37+66)/64$, $|D''|\le2$ and $S_0<1/32$. With $Q=P(-v,w)$,
$$
 G(v)=(w^2+v^2)/(2w)+QH(S_0).
$$
Here $Q'\le0$, $(H(S_0))'\ge0$, $wQ''=3tv/2$, $wQ\le e$ and $wQ(S_0')^2/e\le1/2$. Hence $wG''\le1+3ve/4+1/2+4e<2$.

Both $K(\pm u,1)$ have derivative of magnitude at most $1/2$ for $0\le u\le1/64$ by substitution. Consequently
$\Delta_k\le\Delta_j+YE$, $E=2(a-d)+1/4$.
Use $L(r_k)\le L(s_j)+\Delta_k$ in the upper comparison. The checker verifies
$$
 d>\alpha a,\qquad B(j,1)\ge\alpha C,\qquad
 0.46(d-\alpha a)>\alpha CE,\qquad C=k+(1-k)/4.
$$
These give the required strict sign after cancellation of $\Delta_j$.

## Computation

[The integer checker](pair.cpp) bisects $[0.707,1]\times[0,1]^4$ in $(x,Y,w,e,t)$, intersecting with the order constraints. It rounds outwards at scale $2^{26}$ and uses monotonicity to evaluate $L$ at input endpoints. With signed overflow trapping it visits 58,673 boxes through depth 28. This step is computer-assisted.
