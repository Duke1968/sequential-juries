# Sorting with two increasing high voters before the strongest

Divide abilities by $M=a_7$ and put $t=M^2$. Suppose
$$
 0<x\le1/2<y\le z\le1,\qquad 0<e<W\le1/2<H\le1,\qquad
 \max(z,H)\ge8/13 .
$$
Then $(x,y,z,1,H,W,e)$ weakly beats $(x,y,z,1,W,H,e)$, strictly if $W$ observes its signal on any live history of the latter. This removes nine orders with all seven voters informative when exactly three abilities are weak. The proof uses a directed integer calculation.

## Four histories

Reflect vote one to plus. Write $D(s,a)=2+ts(a-s)$, $K(s,a)=(a+s)/D(s,a)$, $P(s,a)=(a+s)D(s,a)/(4a)$. All four votes are active since $v=K(x/2,y)\le3y/4<z$ and the split magnitude $m=K(-x/2,y)$ is smaller. Use
$$
 u=K(v,z),\quad s=K(m,z),\quad d=K(-m,z),\quad l=K(-v,z).
$$
The table gives magnitudes divided by $H$ and the corresponding history probabilities.

| Votes | Magnitude | Probability |
|---|---|---|
| $+++-$ | $h=K(-u,1)/H$ | $p_h=P(x/2,y)P(v,z)P(-u,1)$ |
| $+--+$ | $r=K(-s,1)/H$ | $p_r=P(-x/2,y)P(m,z)P(-s,1)$ |
| $+-+-$ | $R=K(-d,1)/H$ | $p_R=P(-x/2,y)P(-m,z)P(-d,1)$ |
| $++-+$ | $j=K(-l,1)/H$ | $p_j=P(x/2,y)P(-v,z)P(-l,1)$ |

The last row favors the leader. The other tie $++--$ leaves at least $1/2$ in the original units. All omitted histories weakly prefer sorting by the [suffix theorem](../suffix/README.md). Also $p_h\ge p_r\ge p_R$ by the [mass comparison](../suffix_half/paths.md#comparing-masses).

Put $b=W/H$, $a=e/H$, $\theta=tH^2$. We have $h<r\le R\le j\le1$, $h\ge3/32$ since $u\le13/16$, and $Hr\ge1/8$ since $s\le3/4$. If $b\le r$, conditional sorting suffices, strictly on any 3–1 history where $W$ observes. Indeed the two-ballot bias mass then increases strictly and correctness is strictly increasing in this mass at fixed positive path probability. Hence assume $b>r$.

Compare $1ba$ against $b1a$ in units $4/(MH(1-b))$ times the conditional correctness difference. Let $F(w)$ be this difference for 3–1 with signed input $w$ toward the trailer. Let $T(w)$ be the tie difference truncated above at zero. We certify
$$
 p_h F(h)+p_j F(-j)+p_r T(r)+p_R T(R)>0 .
$$
All comparisons hold for the entire range $0<a\le b$.

## Conditional secants

Use $\theta$ in place of $t$ in $D,K,P$ below, $\delta=1-b$, $g(a,v)=(a-v)_+^2/a$ with $g(0,v)=0$. For signed $w$ with $|w|\le b$, write
$$
 k=K(w,1),\quad v=K(w,b),\quad p=P(w,1),\quad q=P(w,b),
$$
$$
 U(w)=\frac{k-v}{\delta}=\frac{2(1-\theta w^2)}{D(w,1)D(w,b)},\qquad
 S_b(v,k)=\frac{2-\theta(b^2-b(v+k)-vk)}{D(v,b)D(k,b)} .
$$
The latter is the divided difference of $K(\cdot,b)$. The correction for clipping ballot two is
$$
 C=p\frac{(k-b)_+^2}{b\delta}.
$$
For an upper bound use $(k-b)_+/\delta\le(1-\theta w^2)/D(w,1)$ from $k-w=(1-w)(1-\theta w^2)/D(w,1)$ and $w\le b$. The verifier takes the smaller of this bound and direct division when available.

### Three votes against one

Let $P_*,Q_*$ be the probability and bias mass after two successive votes for the trailer. Relative to always choosing the leader, the suffix gain in units $4/(MH)$ is
$$
 4Q_*+P_*g(a,Q_*/P_*),
$$
zero at zero probability. Both masses increase weakly under sorting. For $w\ge b$ use zero. For $w\le-b$ only the sorted path can contribute. Drop the seventh gain, obtaining the lower bound $P(w,1)[4K(w,1)+g(b,K(w,1))]/\delta$.

For $|w|\le b$ put $Z=\theta w^2$. The [two-vote identity](../suffix/README.md#two-consecutive-votes-against-the-leader), extended to $k>b$ by subtracting $C$, gives the increase in $4Q_*$ divided by $\delta$ as
$$
 \frac{(1-Z)^2[(1+b^2)(2-Z)+2b(1-Z)-(1+b)w(2-Z-\theta b)-2w^2]}
 {4bD(w,1)D(w,b)}-C .
$$
If $k\ge b$, the old posterior $K(v,1)\ge k$ and neither final gain contributes. Otherwise the old minus new posterior divided by $\delta$ is $L=U(v)-S_b(v,k)U(w)$. By convexity of $g$ in the posterior and monotonicity of $P_*$, subtract at most
$$
 2qP(v,1)(1-K(v,1)/b)_+(-L)_+
$$
from the displayed increase. Truncate the resulting lower bound below at zero.

### Ties

For $w\ge b$ use zero. Otherwise, without the final voter and before clipping, the conditional score difference divided by $\delta$ equals
$$
 -1+M_1/b+4(1+b)(1-\theta w^2)^3/(V_1 V_b),\qquad
 V_i=4(1-\theta w^2)-\theta^2w^2(i^2-w^2),
$$
where $M_i=w^2+(i^2-w^2)(1-\theta w^2)^2/V_i$. This follows from the [second moment](../six_fourinc/moment.md) by subtracting $1+M_b$ from $b+M_1/b$. Subtract the correction $C$ for each first sign.

For each sign separately use the signed input $w$ in $k,v,p,q$. Only second dissent reaches the last vote. The old probability and magnitude are $P_0=qP(-v,1)$ and $u=K(-v,1)$. The new ones are $P_1=pP(-k,b)$ and $u'=K(-k,b)$ when $k<b$, both zero otherwise. In the active case
$$
 L=(u-u')/\delta=U(-v)+S_b(-k,-v)U(w)\ge0.
$$
Expanding probabilities gives the upper bound $\alpha\ge(P_0-P_1)/\delta$,
$$
 \alpha=\frac{w[2-\theta(b+w^2)]}{4b}P(-v,1)
 +\frac{p}{4b}\{U(w)[2+\theta(b^2-k^2-kv-v^2)]+v[2-\theta(b+v^2)]\}.
$$
Equality holds before clipping. For $k>b$ the polynomial formula for $P(k,b)$ is at least one since $2-\theta k(k+b)\ge0$.

Set $D_*=(u+u')/2$. A lower bound on the terminal difference divided by $\delta$ is
$$
 2P_1L(1-D_*/a)_+ -\alpha_+g(a,u),
$$
using zero for the first term when clipped. Indeed $g(a,u')-g(a,u)\ge2(u-u')(1-D_*/a)_+$, by subtracting squares for $a\ge u$ and dropping the squared negative part otherwise. If activity and $\alpha<0$ are certain, split the difference using $P_0$ in place of $P_1$ and add the tangent lower bound on $(-\alpha)g(a,u')$ at $a=b$ clipped below at zero,
$$
 (-\alpha)(1-u'^2/b^2)_+\left(a-\frac{2bu'}{b+u'}\right)_+.
$$
For $u'\ge b$ its coefficient vanishes. Sum both signs. Between the two $D_*$ knots and the two optional tangent knots the lower bound is concave, since $-g(a,u)$ is concave and $1-D_*/a$ is concave on $a>0$. Test zero, $b$ and the knots capped at $b$. At zero take zero by continuity. Finally truncate the tie bound above at zero.

## Coverage

The [verifier](verify.cpp) splits $1/8\le b\le1$, $0\le\theta\le1$ into squares of side $1/16$, discarding panels with $b^2\theta>1/4$. At refinement depth $d$ use step $2^{-7-d}$ for $b$ and magnitude, twice this for $\theta$. For each closed magnitude cell starting at $1/16$, take minima over the panel subcells of the three conditional lower bounds. Binary trees give minima over inclusive magnitude ranges.

Within a panel subdivide $(x,y,z,H,t)$ on $[0,1/2]\times[1/2,1]^3\times[0,1]$, with longest weighted side using $(3,4,5,6,2)$. Intersect with $y\le z$, $13\max(z,H)\ge8$, $bH\le1/2$, $t=\theta/H^2$ and $r<b$. Accept a strictly positive lower bound for the weighted sum, capping the two negative weights by the mass comparison. If neither tie can lose, strictness follows from $h<b$ on the first history. An unresolved test splits both panel coordinates with shared endpoints. Failure at depth four aborts. Arithmetic rounds outward on $2^{-26}$ with signed overflow traps.

Run `sh n7/v3late/run.sh` at the root. Append $j=2,\ldots,15$ for only $j\le16b\le j+1$. The full traversal used 735 panels, 12,200,160 suffix cells and 3,083,181 history visits through depth 43. Independent [rational diagnostics](check.py) checked 3,840 conditional bounds and 160 complete-order comparisons.
