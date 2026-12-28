# A uniform secant bound for the fifth voter

Let $V(x,y,z,w)$ abbreviate the scaled value of order $(x,y,1,z,w)$. For $0<x\le y<w\le z$ and $u=w/z\ge1/2$,
$$
 \frac{V(x,y,z,w)-V(x,y,z,y)}{w^2-y^2}
 \le\frac3{100}+\frac7{1600}(2u-1). \tag{1}
$$

## A single history

Put $\delta=y/w$. After the first two voters, write $v$ for the signed public bias toward the third vote. Its probability is $k\alpha^2$, with $2\alpha=2+tv(1-v)$, $k=(1+v)/(2\alpha)$. There are three live histories, one after agreement ($v=-U$) and two after disagreement ($v=\pm M$). The [conditional formulas](../common/README.md) give $U\ge y/2$, $0\le M\le y/2$.

A history with $k\ge z$ contributes zero. Otherwise put $K=k/z$ and let $s=-1$ on the first history and $1$ on the others. Write
$$
 2\beta=2-stk(z+sk),\quad n=\frac{1-sK}{2u\beta},\qquad
 R_\delta(n)=\frac{n[(1-n)_+^2-(\delta-n)_+^2/\delta]}{1-\delta^2}.
$$
The contribution on this history to the secant conditional on the first pair is
$$
 K\alpha^2\beta^2 R_\delta(n)/4. \tag{2}
$$
Indeed fourth-vote dissent leaves magnitude $wn$ with probability $wn\beta^2/z$. Only the gain $g(w,wn)-g(y,wn)$ changes.

We may restrict to $0<n<1$. For $\delta\le n$, $R_\delta=n(1-n)^2/(1-\delta^2)$ increases in $\delta$. For $\delta\ge n$,
$$
 R_\delta=\frac{n(1-n^2/\delta)}{1+\delta}\le
 \frac{n}{(\sqrt{1+n^2}+n)^2}\le\frac{n}{1+2n+2n^2}.
$$
The first bound follows by taking the unrestricted maximum at $\delta=n(n+\sqrt{1+n^2})$. It therefore holds on both pieces. For $n\ge1/\sqrt3$ this maximizer is at least one and $R_\delta\le n(1-n^2)/2$.

## After disagreement

Here $0<\beta\le1$, and $\alpha^2\beta\le1$. For $v\le0$ this follows from $\alpha\le1$. For $v>0$, $k\ge1/2$, so $2\beta\le2-t/2$ and $2\alpha\le2+t/4$. Equivalently $\alpha\le(3-\beta)/2$, and $\beta(3-\beta)^2\le4$.

Put $m=\beta n$. Since $K=1-2um$,
$$
 K\alpha^2\beta^2 R_\delta(n)
 \le\frac{m(1-2um)}{1+2m+2m^2}
 \le C(u)=\frac3{25}-\frac{31}{800}(2u-1).
$$
For the last sign compare affine functions of $u$ at $1/2$ and $1$. In both cases the inequality is a quadratic in $m$ with discriminant $1-4(1+2u)C-4C^2<0$ and positive leading coefficient.

## After agreement

Here $K>0$, $2\beta=2+tz^2K(1-K)\le (1+K)(2-K)$, so $un\ge1/(2-K)$. Thus $u>1/2$ if a contribution is possible. With $r=\sqrt{1-n}$,
$$
 \frac{K}{2u-1}
 \le\frac{nK(2-K)}{2-n(2-K)}
 \le\frac{2n}{(1+r)^2}.
$$
The last comparison reduces to $[(1+r)K-2r]^2\ge0$.

* If $\delta u\ge1/2$, $U\ge z/4$ implies $\alpha\le1-tz^2/8$ and $\beta\le1+tz^2/8$, hence $\alpha\beta\le1$. For $n\le1/\sqrt3$, $R_\delta(n)\le2/9$ follows from the preceding rational bound by $4n^2-5n+2>0$. Then $r\ge3/5$ gives $2nR_\delta/(1+r)^2\le1/9$. For larger $n$, use
$$
 \frac{2nR_\delta(n)}{(1+r)^2}\le r^2(1-r)^2(2-r^2)\le9/80 .
$$
For $r\ge1/2$ use $r(1-r)\le1/4$. Otherwise put $a=1/2-r$. Multiplying by $16$, the expression is at most $(1-4a^2)(7/4+a-a^2)\le7/4+a-8a^2\le57/32$.
* If $\delta u<1/2$, then $\delta\le n$, whence $R_\delta(n)\le n(1-n)/(1+n)$. Using $\alpha\le1$, $\beta\le9/8$ yields
$$
 \frac{2n\alpha^2\beta^2R_\delta(n)}{(1+r)^2}
 \le\frac{81}{32}\frac{r^2(1-r)^2}{2-r^2}\le9/80 .
$$
For $r\le3/4$ use $2-r^2\ge23/16$. For $r\ge3/4$ use $r(1-r)\le3/16$.

Thus the quantity in (2) is at most $9(2u-1)/320$ after agreement, versus $C(u)/2$ for the two histories after disagreement. The latter is greater. The agreement probability is at least half, so averaging these two bounds proves (1).
