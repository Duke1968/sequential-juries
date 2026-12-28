# Disagreement with a weak fifth voter

Use the [common vote formulas](../common/README.md). After a split opening let $0\le u\le1/2$ be the bias magnitude. Write $L(u)$ for the old value with suffix $(x,1,w)$ minus the new value with suffix $(1,x,w)$. For $1/2\le x<1$ and $0<w\le1/2$ we prove
\[
 L(u)/(1-x)\le3/32.
\]

## 1. Through the fourth vote

For a third voter of ability $p\ge u$, let $M_p$ denote the second moment of the resulting posterior magnitude. Put $T=tu^2$, $B=tp^2$ and $D=(2-T)^2-TB$. Direct substitution gives
\[
 M_p=u^2+\frac{(p^2-u^2)(1-T)^2}{D}
 =p^2/4+u^2 J(B),\qquad
 J(B)=\frac{12-8T-4B-TB+B^2}{4D}.
\]
On $0\le T\le1/4$, $T\le B\le1$,
\[
 16D(J-9/16)=4(1-B)(3-B)+T(5B+4-9T)\ge0,
\]
\[
 4D^2(J'+1/4)=(B-T)(1-T)[8(1-T)-T(B-T)]\ge0 .
\]
Thus
\[
 J(t)-xJ(tx^2)\ge(1-x)[9/16-x(1+x)/4]\ge3(1-x)^2/4,
\]
using $2x-x^2\ge3/4$.

Through vote four the old value is $(1+M_x)/4$. Writing $k$ for the magnitude after the new third voter, the new value is
\[
 (x^2+M_1-\mathbb E(k-x)_+^2)/(4x).
\]
Only $k=K(u,1)$ can exceed $x$. Its mass times $k$ is fixed as $t$ varies, while $k$ decreases and $(k-x)_+^2/k$ increases with $k$. Therefore
\[
 \mathbb E(k-x)_+^2\le \frac{1+u}{2}\left(\frac{1+u}{2}-x\right)_+^2
 \le\frac34 u^2(1-x)^2
\]
by $(1+u)/2-x\le u(1-x)$. This is absorbed by $u^2[J(t)-xJ(tx^2)]$. Subtraction now gives the bound
\[
 L_{\le4}/(1-x)\le\frac{3x-1-x^2}{16x}\le1/16. \tag{1}
\]

## 2. Fifth vote for $x\le3/4$

Condition on a third-vote magnitude $k$ in the old order. Its fourth voter leaves a tie with probability $(1-k)D/4$ and magnitude $(1-k)/D$, where $D=2-tk(1+k)$. The fifth-vote gain increases with $w$, so it is bounded by its value at $w=1/2$,
\[
 \frac{(1-k)k^2}{32}\frac{[2-t(1+k)]^2}{2-tk(1+k)}
 \le\frac{(1-k)k^2}{16}\le k/64 .
\]
Since $\mathbb E k=(x^2+u^2)/(2x)\le13/24$, this contributes at most $13/384$ after dividing by $1-x$. The first bound in (1) increases in $x$ and at $3/4$ gives $11/192$. Their sum is $35/384<3/32$.

## 3. Fifth vote for $x\ge3/4$

Both fourth voters are active since the preceding magnitudes are at most $3/4$. For each third-vote direction write $v=\pm u$ and
\[
 D_p=2+tv(p-v),\qquad k_p=(p+v)/D_p .
\]
For suffix $(p,q,w)$, let $P$ be the joint probability of this third vote and the opposite fourth vote, with magnitude $a$ after that mixed pair. Since $pq=x$,
\[
 16x P=(p+v)D_p(q-k_p)[2-tk_p(q+k_p)],\qquad
 16x Pa=(p+v)D_p(q-k_p)^2.
\]
Denote the old mass and magnitude by $P_o,a$ and the new by $P_n,b$. Here $0\le b\le a\le1/2$ since $k_p$ increases with $p$ and $K(-k_p,q)$ decreases with $k_p$ and increases with $q$.

The fifth-vote loss in this direction is $d(w)=P_o g(w,a)-P_n g(w,b)$. Its maximum for $0\le w\le1/2$ is attained at an endpoint, extending $d(0)=0$. Indeed
\[
 4w^2d'(w)=P_o(w^2-a^2)_+-P_n(w^2-b^2)_+
\]
can only change sign from negative to positive. Put
\[
 m=\frac{16x(P_o-P_n)}{1-x},\qquad s=\frac{16x(P_oa-P_nb)}{1-x},\qquad \eta=1-2a .
\]
At $w=1/2$, the tangent of $g(1/2,\cdot)$ at $a$ is a lower bound at $b$. Hence
\[
 \frac{16x}{1-x}d(1/2)
 \le\frac\eta4[(1-\eta/2)m-2s]. \tag{2}
\]
If $m\le0$ then $d(w)\le0$ directly.

To evaluate (2), put
\[
 F(p)=\frac{(p+v)^4}{D_p^2},\qquad
 G(p)=\frac{(p-v)(p+v)^3}{D_p},\qquad [f]=\frac{f(1)-f(x)}{1-x}.
\]
Expansion of the two mixed-pair identities gives
\[
 \begin{aligned}
 m&=m_0-t[v(4x+(1+x)v+2v^2)+[F]],& m_0&=2(1+x)+8v,\\
 s&=s_0+\tfrac12tv([G]-2v^2(1+x)),&
 2s_0&=-7v^2+(1+x)v-x^2+7x-1.
 \end{aligned}
\]
Here $[F]\ge0$ since both $p+v$ and $k_p$ increase. In particular
\[
 H=m_0-2s_0=x^2-5x+3+(7-x)v+7v^2.
\]

**Direction $v=-u$.** For $p\in[x,1]$,
\[
 G'(p)=\frac{(4p+2u)(p-u)^2}{D_p}+
        \frac{tu(p+u)(p-u)^3}{D_p^2}.
\]
Both terms increase with $p,t$. Evaluation at $p=t=1$ gives
$[G]\le(1-u)[2+u(1+u)/(2+u)^2]\le17(1-u)/8$.
Dropping $[F]$ and bounding the remaining nonnegative correction at $t=1$ yields
\[
 m-2s\le H+u[4x-(1+x)u-2xu^2+17(1-u)/8].
\]
The right side decreases with $x$ since its derivative is at most $2x-5+5u<0$. At $x=3/4$ it becomes
\[
 -3/16-9u/8+25u^2/8-3u^3/2.
\]
This is convex on $[0,1/2]$ and negative at both ends. Thus this direction contributes no positive loss by (2).

**Direction $v=u$.** Now $m\le m_0$. Also
\[
 G'(p)=\frac{(p+v)^3}{D_p}
 +\frac{(p-v)(p+v)^2[3D_p-tv(p+v)]}{D_p^2}
 \ge\frac49(p+v)^2(3p-v)\ge4v^2,
\]
since $D_p\le9/4$, $tv(p+v)\le D_p$, $p+v\ge5v/2$, and $3p-v\ge7/4$. Thus $s\ge s_0$. Replacing $m,s$ in (2) by $m_0,s_0$ and maximizing the resulting quadratic over $\eta\ge0$ gives at most $H_+^2/(8m_0)$.

Here $H$ decreases with $x$ and is convex in $v$. At $x=3/4$ its values at $v=0,1/2$ are $-3/16,75/16$, respectively. Thus $H_+\le(2v)75/16$, while $m_0\ge(2v)15/2$. It follows that
\[
 \frac{16x}{1-x}d(w)\le\frac{(75/16)^2}{8(15/2)}<\frac38.
\]
After division by $16x$ this adds at most $1/32$ to (1), proving the claim.
