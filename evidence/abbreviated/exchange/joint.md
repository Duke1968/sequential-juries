# Combining the last two gains after a split

Suppose $0<x<w\le z\le y\le1$, $z\ge.59$, $1/4\le t\le1$ and $x+w\ge.86z$. Compare $(x,y,1,z,w)$ to $(w,y,1,z,x)$ along $X\in[x,w]$, $W=x+w-X$. Throughout these estimates all decimals are rational. With $P,Q,U,M$ as in Appendix I write
$$
 A=W/z,\quad B=1/A,\quad q=Q,\quad c=1/2-q,\quad
 J=(2+t)/8,\quad T=tz^2,\quad
 s=1-K(-M,1)/z,\quad v=(1-K(M,1)/z)_+ .
$$
Here $c$ is local. Thus $5/32\le q\le1/2$, $zP'\le J$, $X/z\ge8c/3$, $M/z\ge\max(q,1/4)$, $0\le s\le3/4$, $0\le v\le.42$ by Appendices I and AE, using $M\ge z/4$. Indeed $M$ is least at $X=y$ and then increases with $y$. Hence
$$
 K(M,1)/z\ge\frac{1/z+1/(4-1.5tz^2)}{2+t/4}\ge\frac{1.25+3t/32}{2+t/4}>.58.
$$
The middle inequality follows by differentiation in $z$ and the tangent at $t=0$ for the reciprocal at $z=1$. For $v>0$,
$$
 s-v\ge (1-t/2)q
$$
by the difference identity of AE, whose sum-of-ratios bound holds up to $t=1$ (on clearing denominators the slack has sign $4-2t-t^2-(2t-t^2)M^2$ for $M>0$).

By BD, $F_X/X\ge.0725-.014t\ge.069-.0105t$. Hence it suffices to bound the **cost**, minus the derivative of all terms outside $F$, divided by $W$, by
$$
 g+.010X/W,\qquad g=.059-.0105t. \tag{1}
$$
Indeed the two linear functions $X,W$ have the same integral. Only the fifth gain after opening agreement, the fifth gain after split and dissent, and the combined fourth and fifth gains after split and confirmation remain.

## Split and confirmation

Suppose $v>0$. Set $k=K(M,1)$, $n=k/z=1-v$, $p=P(M,1)=k\alpha^2$, $\alpha=1+tM(1-M)/2$, $\beta=1-Tn(1+n)/2$, $r=Bv/(2\beta)$. For $r\le1$ the combined gains are
$$
 qp\left[zv^2/4+Wv\beta(1-r)^2/8\right]=qpE,\qquad
 E=Wv\beta(1+r)^2/8.
$$
Their dependence on $M$ at fixed $q,W$ can only help. In fact
$$
 -E_k=\frac W{8z}(1+r)
 [\beta(1+3r)+T(1+2n)v(1-r)/2]\ge E/(zv).
$$
Also $p_M v\le pK_M/z$ since $(pk)_M=(1+M)/2\ge zp_M$. For this last comparison use
$$
 M\ge z/(4-3tz^2/2)\ge z/4+3tz^3/32+9t^2z^5/256,\quad
 z(2+t-3tM^2)-2-2M\le 3z/2-2+t(z-3z^3/8)-27t^2z^5/128\le0
$$
by monotonicity in $t$ and then in $z$ (the last derivative is at least $5/2-9/8-135/128$). Thus $(pE)_M\le0$, whereas $M'\le0$. The cost is consequently at most
$$
 \frac{nv}8\alpha^2\beta[qB(1-r^2)+J(1+r)^2]. \tag{2}
$$
When $v=0$ these gains vanish. When $B\le2$ we always have $r\le1$ by $\beta\ge v(3-v)/2$.

## Split and dissent

Now $n=1-s$, $k=K(-M,1)$, $\alpha=1-tM(1+M)/2$, $\beta=1-Tn(1+n)/2$, $l=Bs/2$, $r=l/\beta$. The gain is $qk\alpha^2 Ws\beta(1-r)_+^2/8$. Its cost is zero if $r\ge1$. If $r\le1$, differentiating as in AE gives an upper bound
$$
 \frac{n\alpha^2\beta}4\left[
 ql(1-r^2)+Js(1-r)^2/2+\frac{q k'}2(1-r)
 (1-3r+Ts(3-2s)(1+r)/(2\beta))\right].
$$
Here the increasing mass $k\alpha^2$ was dropped. The last factor including $1-r$ equals
$$
 (1-r)(1-3r)+D r(1-r^2),\qquad D=T(3-2s)/B\le2
$$
since $k\le1/2$. Its positive part decreases for $0\le r\le1$. For $D\le1$ the bracket $1-3r+Dr(1+r)$ decreases, and for $1\le D\le2$ the derivative of the product is $-4+6r+D(1-3r^2)\le0$ by checking $D=1,2$. Thus $k'\le1/8$, $l\le r$ give the simpler cost bound
$$
 \frac{(1-s)\alpha^2\beta}4
 \left[ ql(1-l^2)+Js(1-l)^2/2+
 \frac q{16}(1-l)[1-3l+ts(3-2s)(1+l)/2]_+\right]. \tag{3}
$$
It also applies for $r>1$ if $l\le1$.

## Two common factors

For dissent and confirmation respectively one may use
$$
 \alpha^2\beta\le 1-t C_s,\qquad \alpha^2\beta\le1-t C_v,\qquad
 C_s=.37+.40v+.20s-.82c,\quad C_v=.15+.60v-.46c . \tag{4}
$$
Only use the confirmation estimate for $v>0$. First $M\ge.26+v/2-c$. This follows at $v=0$ from $M\ge.59q$. Otherwise $(1+M)/z\le2.25(1-v)$ gives $M\ge q/[2.25(1-v)-q]$. After clearing, the difference numerator
$$
 c^2+.49c+.045-(.29+2.75c)v+1.125v^2
$$
is positive for $0\le c\le1/4$ by minimizing over real $v$ and taking the endpoints in $c$ of the resulting concave quadratic. For larger $c$, $M/z\ge1/4$ gives $M\ge1/(8-9v)>.01+v/2$.

For $d=s,v$ we have
$$
 (1-\alpha^2\beta)/t=(1-\alpha^2)/t+
 (1\mp M)^2(2-d)/[8(1-d)].
$$
Lower-bound the first term by $M+7M^2/16$ for dissent and $-M+M^2-1/64$ for confirmation. Both resulting functions are convex in $(M,d)$ by convexity of a square divided by a positive linear variable. Take their tangent planes at $(.35,.5)$ and $(.34,.23)$ respectively. Substitution of the lower bound on $M$ gives (4). Explicitly the slopes on $M$ are $.81875$ and between $.450$ and $.451$, the constant terms after substitution exceed $.38,.152$ and the coefficients on $v$ exceed $.409,.603$ respectively. The first plane has slope $.21125$ on $s$.
