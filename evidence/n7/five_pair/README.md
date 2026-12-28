# An opening exchange through five votes

**Theorem.** Stop at four votes for either state, or after vote five, taking the posterior favorite if the tally is still live. If the first voter outranks both voters two and four, interchanging the first two strictly improves the result. The third and fifth abilities are unrestricted. Thus the [120-order bound](../five/README.md) on this truncated objective needs only 80 orders. No canonical optimum with five informative voters has its opener outrank voters two and four. A [local reversal](../five/README.md#a-limit-to-extending-the-four-observation-theorem) shows why the rank hypothesis matters.

## 1. Opening and stopping

Write the original abilities as $Y(1,x,z,w,e)$ with $0<x,w<1$, $t=Y^2$. Use magnitudes in units of $Y$ and payoffs in units of $Y/2$ above chance. At magnitude $v<h$ an observation of ability $h$ gives
$$
 R_h(v)=\frac{h+v}{2+tv(h-v)},\quad
 S_h(v)=\frac{h-v}{2-tv(h+v)},\qquad
 p_h(v)=\frac{(h+v)[2+tv(h-v)]}{4h}
$$
with probabilities $p_h,1-p_h$ respectively. Otherwise put $R_h(v)=v,p_h(v)=1$. Denote this expectation operator by $T_h$. Let $G=T_wT_e|\cdot|$, $F=T_zG$. Both are [even, convex and strictly increasing on positive arguments](../opening/README.md#2-convexity-when-all-votes-are-observed).

The sole correction to the unstopped value is subtraction of the expected fifth gain after four unanimous votes. On the agreement path of the first two the new order has larger magnitude and smaller mass times magnitude. Indeed for $x>1/2$ this follows from the [opening formulas](../opening/four.md#2-opening-weights) and $P_d v=PU+\delta a$ with $a\le1/2<v$. For $x\le1/2$ the old posterior has magnitude $1/2$ surely, while the new agreement has magnitude above $1/2$ and mass times magnitude $(2+x)^2/16<1/2$.

Confirmation preserves both inequalities since $R_h$ increases and $p_h(v)R_h(v)/v$ is nonincreasing, equal to $(h+v)^2/(4hv)$ below copying and 1 afterwards. Thus both the unanimity probability and the conditional suppressed gain $(e-v)_+^2/(2e)$ weakly decrease. It suffices to improve the unstopped value.

For $x\le1/2$ this follows from Jensen since the new expected magnitude is $1/2+x^2/8$. Otherwise [the same opening calculation](../opening/four.md#2-opening-weights) bounds the improvement divided by $\delta>0$ below by
$$
 F(m)-F(a)+R_0[F(m)-F(d)],\quad
 m=\frac{2(2-x)}{8-tx(2+x)},\quad d=\frac{2(2x-1)}{8-t(2x+1)},\quad
 a=\frac{2(x^2+x+1)}{(1+x)[8-t(1+x^2)]},
$$
where $R_0=(2x-1)[8-t(2x+1)]/((1-x^2)[8-t(1+x^2)])$. Since $m>d$, only $a>m$ needs work. Then $x>1/\sqrt2$ by the [scalar inequality](../opening/four.md#3-the-scalar-inequality), and $d<m<a\le1/2$. Convexity reduces the proof to
$$
 F'_+(d)>\alpha F'_-(a),\qquad
 \alpha=\frac{a-m}{R_0(m-d)}
 =\frac{(8-5t)(2x^2-1)+t(1-x)(2x^3+4x^2-4x-3)}
 {(2x-1)[24-t(2x^2+7x+2)]}. \tag{1}
$$

## 2. One scale for both slopes

Write $\beta(t)=(12-4t+t^2)/16$. For $0<l\le1$ use
$$
 H=\max(e,R_w(l)),\qquad b=\min\{\beta(t),(1+l)/(2+t/4)\}.
$$
Then
$$
 HG'(y)\ge by\quad(0\le y\le l),\qquad HG'(y)\le y\quad(y\ge l). \tag{2}
$$
Both one-sided slopes at interior points satisfy the estimates. The upper bound is the [two-vote derivative bound](../opening/four.md#1-a-two-vote-derivative-bound), with the factor two from our payoff convention. For the lower bound $H\ge bw$ follows from $w\le1$ and $l(w-l)\le1/4$ when $l<w$. For $y\ge w$ use $G'=\min(1,y/e)$. For $y<w$ put $r=R_w(y),s=S_w(y)$. When $e\ge r$, $G$ is a constant plus the posterior second moment divided by $2e$. Its slope is at least $\beta(tw^2)y/e$ by [convexity in the squared prior](../moment/README.md#1-one-observation). When $e\le s$ the slope is $y/w$. For $s<e<r$ it is
$$
 y/w-p'_w(y)(e-s)^2/(2e)+(1-p_w(y))(-S'_w(y))(1-s/e).
$$
This is concave in $e$. Its endpoint values are at least $by/H$ using the **current** $H$, since $H\ge r$ and $H\ge bw$. This proves (2).

For $v<z$ use
$$
 r=R_z(v),\quad s=S_z(v),\quad p=p'_z(v)=\frac{2+t(z^2-3v^2)}{4z},
 \quad B=p_z(v)R'_z(v),\quad c=-(1-p_z(v))S'_z(v).
$$
These coefficients are nonnegative. In particular $c\le(z-v)/(4z)$. Differentiation gives
$$
 F'(v)=p\int_s^r G'(y)\,dy+B G'(r)-c G'(s),\qquad
 p(r-s)+B-c=v/z.
$$
Applied to $y^2/2$, the same expression gives
$$
 p(r^2-s^2)/2+Br-cs\ge\beta(tz^2)v. \tag{3}
$$
At a corner take the indicated slope at $r$ and the opposite one at $s$, since $S_z$ decreases. It also suffices to pass to limits from differentiability points.

## 3. Comparing the slopes

Use the preceding $r,s,p,B,c$ at $v=d$ when $d<z$. For $a\le z$ use $u,v,q,f,g$ for their analogues at $a$ with informative-side derivatives. Set $l=r$ in (2). After multiplication by $H$, a lower bound for the difference in (1) is
$$
 P\int_s^r HG'(y)\,dy+BHG'(r)-D HG'(s)
 -\alpha\{fu+q(u^2-r^2)/2-bgv\}, \tag{4}
$$
where $P=p-\alpha q,\ D=c+\alpha q(s-v)$. Indeed $v\le s\le r\le u$. Use monotonicity of $G'$ on $[v,s]$, the same integral on $[s,r]$ and the upper bound (2) on $[r,u]$.

The verifier checks $P>0$ and $P(r-s)+B-D=d/z-\alpha q(r-v)>0$. Put $X=HG'(s)/b\ge s$. On $[s,r]$ we have $HG'(y)\ge b\max(X,y)$. Replacing the integrand and the endpoint at $r$ by this bound gives an increasing expression for $X\ge r$, so minimization can use $X=s+h$, $0\le h\le r-s$. The integral of $\max(X,y)$ is $(r^2-s^2+h^2)/2$. By (3) it suffices to verify
$$
 b\{\beta(tz^2)d-\alpha q[(r^2-s^2)/2+(s-v)s]-M\}
 >\alpha\{fu+q(u^2-r^2)/2-bgv\},
 \quad M=\max_{0\le h\le r-s}(Dh-Ph^2/2). \tag{5}
$$

For $z<a$ set $l=a$ instead. Then $HF'_-(a)\le a$. If $d<z$, the same minimization on the first slope alone has $P=p,D=c$ and $P(r-s)+B-D=d/z>0$. Here $M\le c^2/(2p)\le(z-d)^2/(12z)\le(a-d)^2/(12a)$ since $p\ge3/(8z)$. For $z\le d$ we have $HF'_+(d)\ge bd$ directly. Both cases follow from
$$
 b\{\beta(t/4)d-(a-d)^2/(12a)\}>\alpha a. \tag{6}
$$

### When voter three outranks the opener

For $1<z<5/2$ the scale in (2) may have $l=r>1$. In that case $H\ge l\ge w$, so the same proof applies. When $r\ge1$, voter four copies there. Hence $HG'(r)=r$ and $X\le r/b$. In (4) the term $BHG'(r)$ equals $Br$. For $X\le r$ this improves the bound by $(1-b)Br$. For $r<X\le r/b$ the lower bound is affine in $X$ with slope $b[P(r-s)-D]$. At $r/b$ its gain over the old bound at $X=r$ is $(1-b)r[P(r-s)+B-D]$. Thus we may add
$$
 (1-b)r\min\{B,d/z-\alpha q(r-v)\}
$$
to the left side of (5) whenever $r\ge1$.

For $z\ge5/2$ and every $y\in[d,a]$, the smaller magnitude after voter three is at least $(z-y)/2\ge1$. Voter four copies on both branches. Now $F=T_zT_e|\cdot|$ throughout this interval. The [integrated two-vote slope comparison](../opening/four.md#2-opening-weights) applied to this function gives $F(m)-F(a)+R_0[F(m)-F(d)]>0$ directly. It only uses values in $[d,a]$.

## 4. Finite verification and scope

Run `python3 n7/five_pair/verify.py`. The [integer verifier](verify.py) covers $7/10\le x\le1$, $0\le t\le1$, retaining the positive numerator of (1). For (6) it uses 770 boxes. For (5) it adds $a\le z\le1$ and uses 4,739 boxes for $z\le1$. Another 47,306 leaves cover $1\le z\le5/2$, including empty boxes. For these the upper bound on $t$ is clipped to $1/z_{\rm low}^2$ rounded upwards. All intervals round outwards in units of $2^{-24}$. For $M$ the upper endpoints of $D,r-s$ and the lower endpoint of $P$ give a concave quadratic maximized at its vertex or its right endpoint. Each unresolved box splits into two closed halves. The depth limit raises an error. The finite verification is part of the proof.

For five informative positions the [deferral theorem](../opening/README.md) leaves zero future gain. The improved truncation can only gain further by appending the remaining voters. This excludes the original representative strictly. Of the 120 permutations, exactly $120/3=40$ put the largest of voters one, two and four first. The exchange says nothing about a rival's sixth and seventh gains when either is positive. [Independent likelihood tests](check.py) are diagnostics.

