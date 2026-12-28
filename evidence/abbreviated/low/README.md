# One rotation whenever agreement forces the third vote

Consider $(x,1,h,z,w)$ with $z>w$ and $h\le K(x/2,1)$. Write
$$
 \lambda=1-tx(2+x)/8,\qquad u=(2-x)/(4\lambda),\quad Z=\max(h,z).
$$
Choose $Z$ as one of the voters $h,z$ and let $b\ge\ell$ be the two remaining abilities among $h,z,w$. With $a=\min(x,Z)$, $y=\max(x,Z)$ we prove
$$
 V(a,y,1,b,\ell)>V(x,1,h,z,w).
$$
Put $p=u/Z$, $B=b/Z$. For each order subtract $1/4+x^2/16$ from $V$ and multiply by $64/Z^2$. Denote the resulting values by $N$ for the new order and $O$ for the old. The [second-moment bound](../bitonic/small.md) gives
$$
 N\ge [4(y^2-x^2)+(3-ty^2)a^2]/Z^2=4-M-tx^2,\qquad M=a^2/Z^2 .
$$
This exceeds $3\lambda^2$ since $1-\lambda^2\ge t(x/2+7x^2/64)$ by $(2+x)^2\le9$.

## Old value after a split

Agreement leaves magnitude $K(x/2,1)\ge h$, so $h$ copies. Disagreement leaves magnitude $u$ with probability $\lambda^2 u$. If $Z\le u$ then $O=0$, so take $p<1$. After a split the third vote makes a one-vote lead aligned with its posterior, even if it copies. In bounding the old order we may replace $t$ by zero in this third transition alone. Indeed as explained below its possible posterior magnitudes then spread at fixed mean.

**Case $h<z=Z$.** At magnitude $v$ an upper bound for the suffix value is
$$
 W(v)=\frac v2+\frac{(Z-v)_+^2}{4Z}
       +\frac{(Z-v)_+(2b-Z+v)_+^2}{32Zb}.
$$
Indeed on the active piece replace $w[2-tv(Z+v)]$ by $2b$, using monotonicity of $(D-d)_+^2/D$ in $D>0$ for $d\ge0$.

The even extension is convex. For $0\le v\le Z$ put $d=Z-v$. The excess over $v/2$ is $d^2/(4Z)$ for $d\ge2b$, and $d(d+2b)^2/(32Zb)$ otherwise. The convex pieces have the same derivative at the join. At $v=Z$ the slope jumps up by $b/(8Z)$. At zero the right slope is zero if $2b\le Z$ and $(2b-Z)(3Z-2b)/(32Zb)\ge0$ otherwise.

If $B\le p$, then $h\le u$ copies. Increasing $w$ to $u$ gives $O/\lambda^2\le2(1-p)(1+p)^2\le64/27<3$ from the same formula with $v=b=u$ and the positive part dropped in the last square. Otherwise increase $h$ to $b$ on the split branch alone. The signed posterior support expands with fixed mean $u$ (including a point mass when $h$ copies), so the chord of $W$ on the larger support gives an upper bound. Set $t$ to zero in this single transition. Now the two magnitudes $(b\pm u)/2$ bracket the former magnitudes and retain their mean $(b^2+u^2)/(2b)$. The same chord argument applies. Write $v_\pm=(B\pm p)/2$ for these magnitudes divided by $Z$. They are at most one. Dropping the positive-part restriction in the last square gives
$$
 O\le\lambda^2 F(B),\qquad F(B)=p\left[\frac{16(B-p)^2}{B}
   +\frac{2}{B^2}\sum_{\pm}v_\pm(1-v_\pm)(1-v_\pm+2B)^2\right].
$$

The chord between $p$ and $1$ majorizes $F$. Indeed
$$
 F(p)=2(1-p)(1+p)^2,\qquad F(1)=p(89/4-32p+10p^2-p^4/4).
$$
On subtracting $F(B)$ from the chord and multiplying by $4B^2$ one obtains $(B-p)(1-B)Q(B)$, where
$$
 Q(B)=-9pB^2+(8-12p+38p^2-p^3-p^4)B-12p^2-p^4.
$$
This is concave. Using $p\le1$ gives $Q(p)\ge p(8-24p+26p^2)>0$ and $Q(1)\ge8-21p+23p^2>0$ by completing squares.

**Case $z<h=Z$.** Now $b=z$. Increase $w$ to $z$, giving the same suffix bound with both remaining abilities equal to $b$. Put
$$
 j=(1-p)/2,\quad k=(1+p)/2,\qquad
 g(B,v)=(B-v)_+(3-v/B)^2/32.
$$
Thus $Zg(B,v)$ bounds the gain over $Zv/2$ at magnitude $Zv$. This function is convex and nondecreasing in $B$ by the perspective formula, since $(1-r)_+(3-r)^2$ is convex nonincreasing for $r\ge0$. Using the same zero-scale transition with magnitudes $Zj,Zk$ gives
$$
 O/\lambda^2\le F_*(B)=64p[j^2+jg(B,j)+kg(B,k)] .
$$
Here $F_*(1)=F(1)$. For $B\le k$ the baseline suffices, since with $q=p-1/2$
$$
 (2q+3)^2[3-F_*(k)]=80q^3+116q^2+16q+1
 \ge76q^2+16q+1>0.
$$
The same chord as before majorizes $F_*$ on $[k,1]$. At the right endpoint it agrees. At the left, $k=(p+1)/2$ and
$$
 \frac{F(p)+F(1)}2-F_*(k)
 =\frac{(1-p)[(8-7p)+27p^2+(44-28p)p^3+3p^5+p^6]}{8(1+p)^2}>0 .
$$
Convexity now gives the claim.

## Lower bound for the new order

Reset $j,k$ for the new order. Let $j$ be the random magnitude after $(a,y)$, and set
$$
 m=\mathbb E j=y/2+a^2/(8y),\quad d=(4-3y)/(16y),\quad G(v)=v(1-v^2)/2.
$$
Again replacing this one transition by its zero-scale version spreads the magnitudes at fixed mean. Thus
$$
 \mathbb E(1-j)^2\le(1-y/2)^2-a^2d,\qquad \mathbb E G(j)\le G(m).
$$
The first inequality follows from $\mathbb E_0 j^2=y^2/4+3a^2/16$, the second from concavity.

After **either** opening history retain the fourth gain only if the strongest votes against the current favorite. This always leaves a live tally. Its probability conditional on $j$ is $(1-j)D/4$, and its new magnitude $k=(1-j)/D$, with $D=2-tj(1+j)$. The tangent inequality
$$
 (b-k)_+^2/(4b)\ge s[(2-s)b-2k]/4,\qquad s=3/8,
$$
follows from $[(1-s)b-k]^2\ge0$ on the active piece and a nonpositive right side otherwise. Taking expectations, with $K=39/8$, gives
$$
 N\ge L(B)=4-M-tx^2+K B\frac{1-m-tG(m)}Z
       -3\frac{(1-y/2)^2-a^2d}{Z^2}.
$$
Because $L$ is affine, it suffices to compare it to the common chord at $p$ and $1$.

## Controlling the scale

Set $r=a/y$, $\delta=(y-x)/Z$, $R=a^2/(yZ)$ and $A=1-3x^2/4$. If $x\ge Z$, then $(\delta,M,R)=(0,1,r)$. Otherwise they are $(1-r,r^2,r^2)$. Hence $1-M=\delta(1+r)$, $R\le r$ and $x\ge ry\ge rZ>r(2-x)/4$, giving $x\ge 2r/(4+r)\ge2r/5$.

The tangent at $x/2$ gives
$$
 G(m)\le G(x/2)+Z A(\delta/4+R/16),\qquad
 tG(x/2)=(1-\lambda)(1-x/2).
$$
Using $(1-y/2)/Z=2\lambda p-\delta/2$ therefore gives
$$
\begin{aligned}
 L(B)-\lambda^2(3+2KpB-12p^2)
 &\ge 3(1-\lambda^2)-tx^2+3Md-KBR(1/8+tA/16)\\
 &\quad+\delta[1+r+6\lambda p-3\delta/4-KB(1/2+tA/4)].
\end{aligned}
$$
A useful scale bound is
$$
 \tfrac52(1-\lambda^2)-tx^2\ge t(5x/4-93x^2/128)\ge 3tr/8 .
$$
Indeed $1-\lambda^2\ge t(x/2+7x^2/64)$ by $(2+x)^2\le9$. The concave quadratic attains its minimum on $[2r/5,1]$ at an endpoint, and the values are at least $307r/800$ and $67/128$ respectively.

**All $B\le1$.** Replace $B$ by $1$ in the subtracted terms. Add $27\lambda^2/64$ to the displayed lower bound. The scale term $(3-27/64)(1-\lambda^2)-tx^2$ covers $KtAR/16$ by the scale bound. The remaining constant terms are
$$
 27/64+3Md-KR/8\ge (27/64)(1-M)
$$
when $R=M$, and are nonnegative when $M=1$ since $d\ge1/16$. For $\delta>0$, $\lambda p=(2-x)/(4Z)\ge1/2-r/4$. The bracket multiplying $\delta$ is thus at least $-13/32+r/4$, covered by $27(1-M)/64$. Consequently
$$
 L(B)/\lambda^2\ge 3+2KpB-12p^2-27/64.
$$

**Endpoint $B=p$.** Keep $3Md-K\lambda pR/8$. The scale term covers the remaining subtraction since
$$
 KpR[(1-\lambda)/8+tA/16]\le (39/128)tr[1+x/2-x^2/2]<3tr/8 .
$$
The bracket multiplying $\delta$ is at least $1/4$, since $6\lambda\ge15/4>3K/4$. Moreover $R\lambda p=M(2-x)/(4y)$ and
$$
 3d-K(2-y)/(32y)=(114-105y)/(256y)>0.
$$
Thus $3Md-K\lambda pR/8\ge-KM(y-x)/(32y)\ge-K\delta/32$, covered by $\delta/4$. Hence
$$
 L(p)/\lambda^2\ge 3+(2K-12)p^2.
$$

## The two endpoints

Put $q=p-1/2$, so $|q|\le1/2$. Subtract the two endpoint upper bounds and use the inequalities just proved.
$$
\begin{aligned}
 L(1)/\lambda^2-F(1)&\ge5/64+5q^2(1-2q)+p^5/4>0,\\
 L(p)/\lambda^2-F(p)&\ge3/16-3q/4+(11/4+2q)q^2>0.
\end{aligned}
$$
For the last sign replace $11/4+2q$ by $7/4$ and complete the square. Interpolation proves $N>O$.
