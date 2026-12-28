# Excluding a copying third vote after agreement

**Theorem.** Divide all abilities and biases by $p=a_6$ and write $C=a_7/p\ge2$, $t=p^2<1/C^2$. In a seven-voter order $x,y,z,C,c,d,e$ with $x<y$, suppose $z\le K(x/2,y)$. The order is strictly suboptimal. This includes equality at either copying threshold and requires no ordering of the suffix.

For a proposed vote with signed prior $v$ and ability $b>|v|$ use
$$
 D(v,b)=2+tv(b-v),\quad K(v,b)=(b+v)/D(v,b),\quad
 P(v,b)=(b+v)D(v,b)/(4b).
$$
These are the posterior denominator, resulting magnitude, and probability of this vote. At $|v|\ge b$ the voter copies. The conditional gain in accuracy divided by $p$ is $g(b,|v|)=(b-|v|)_+^2/(4b)$ by the [gain identity](../opening/README.md).

Put $b=\max(c,d,e)$, so $\max(y,b)=1$. With magnitude $u$ immediately before $C$, the scaled objective is
$$
 4C[(\rho-1/2)/p-C/4]=F+R,\qquad F=\mathbb E u^2 .
$$
Only dissent by $C$ can yield subsequent gains $R$, since confirmation leaves magnitude at least one. Dissent leaves magnitude $k(u)$ and the conditional weight of subsequent normalized gains in $R$ is $W(u)$, where
$$
 k(u)=(C-u)/D(-u,C),\qquad W(u)=(C-u)D(-u,C)=k(u)D(-u,C)^2 .
$$
The old opening has $u\le3/4$. If $b\le5/8$ or $C\ge11/4$ then $k(u)\ge b$ so $R=0$. Sorting the original triple strictly improves $F$ by the [moment theorem](../moment/README.md), since $z<y$. Henceforth take $b\ge5/8$ and $C=2+2\eta$ with $0\le\eta\le3/8$.

**Fixed comparator.** Use $X=x/y$, $T=ty^2$ and $q=(1-X/2)/2$. At an opening split the magnitude in units of $y$ is
$$
 m=\frac{1-X/2}{2-T(X/2)(1+X/2)}.
$$
If $z\ge my$, put $w=z/y$ and sort the four abilities $x,y,z,b$ as $i<j<l<1$. Take $j,l,1,C,i$ followed by the two unused voters. If $z<my$ then it always copies. Use the bookkeeping convention $w=i=0$, sort $x,y,b$ as $j,l,1$, and take $j,l,1,C,z$ followed by the two unused voters. In this second case the zero is only a placeholder in the bounds. The suffix order after position five can be arbitrary. Write $F',R'$ for this comparator.

## 1. Moments

When $w>0$ we have $q\le m\le w\le1-q$. Use the [moment formula](../moment/README.md). For a squared incoming bias $s\le B$, with squared ability $B\le1$, the expected squared posterior is
$$
 H_B(s)=s+\frac{(B-s)(1-ts)^2}{(2-ts)^2-t^2sB}.
$$
This is convex, joining the identity upon copying. The multiplier of $B-s$ lies in $[(1-ts)/4,(1-ts/2)/4]$. The lower bound follows from the denominator being at most $4(1-ts)$. For the upper bound, writing $r=ts$, the cleared difference is $r[2-tB-(1-tB/2)r-r^2/2]\ge0$.

Put
$$
 n=(3j^2+4l^2)/16,\quad
 L_0=1/4+3n/4-y^2[(3X^2+4)/16+q(w^2-q^2)_+/4],
$$
$$
 L_1=3j^2(l^2-j^2/4)/64+n(1-n)/4-y^4X^2(1-X^2/4)/32.
$$
Then $F'-F\ge L_0-tL_1$. Indeed the old two-vote moment is at most $y^2(3X^2+4)/16-ty^4 X^2(1-X^2/4)/32$. Only a split of probability at most $q$ permits a further increment, bounded by $y^2(w^2-q^2)_+/4$. The new two-vote moment $n'$ is between $n-tj^2(l^2-j^2/4)/16$ and $n\le7/16$. By Jensen,
$$
 F'\ge H_1(n')\ge1/4+3n'/4-tn(1-n)/4,
$$
as required.

## 2. Old unanimous history

Put $a=1-y(1-q)/2$, and define
$$
 U_b(a)=\frac ab (b-a)_+^2\left[1+\frac5{32}(1+a/b)\right],
 \qquad H=(1-q)U_b(a).
$$
We claim the contribution to $R$ from the unanimous history is at most
$$
 (1-8\eta/3)(1-2t)H. \tag{1}
$$
The probability of agreement is at most $(1-q)(1+t/8)$ and voter three copies there. The resulting magnitude satisfies $u\le y(1-q)$. At the 3–1 tally after dissent by $C$, the trailer is favored. The [conditional suffix theorem](../suffix/README.md) upper-bounds this history by sorting the remaining abilities in descending order. Only confirmations keep the tally live.

Write $k=k(u)$, $a'=(C-u)/2\ge a+\eta\ge5/8$, and suppose $k<b$. Then
$$
 k-a'\ge tu(C^2-u^2)/4\ge(55t/32)(b-a').
$$
Indeed $b-a'\le u/2$. Let $s=a'/b$, $\lambda=1-55t/32$ and $r=(1+t)/2$. On a confirmation at ability $h$ from $v<h$, the gap $h-K(v,h)$ is at most $r(h-v)$ by subtraction. Thus after the first remaining vote, the gains of the two subsequent votes together are at most $(r^2+r^4)g(b,k)$ conditional on that confirmation. This uses $g$ increasing in ability and the sorted suffix. Also $W\le4a'$ and $P(k,b)\le(1+t/8)(1+k/b)/2$.

Set $v_*=1-\lambda(1-s)\le k/b$. To bound the product of $(b-k)^2$ with the bracket $1+(1+t/8)(1+k/b)(r^2+r^4)/2$, decrease $k/b$ to $v_*$, since $(1-v)^2(1+v)$ decreases on $[0,1]$. Including the probability bound, this gives at most
$$
 (1-q)\frac{a'}b(b-a')^2 (1+t/8)\lambda^2
 \left[1+(1+t/8)(1+v_*)(r^2+r^4)/2\right].
$$
The bracket is bounded by $[1+5(1+s)/32](1+1.1t)$. Indeed its increase from zero scale is at most $1.1t$ by convexity of $(1+t/8)(r^2+r^4)$ and
$$
 4\left[\frac{33}{32}\left((5/8)^2+(5/8)^4\right)-\frac5{16}\right]
 +\frac5{32}\frac{55}{32}\frac38 <1.1 .
$$
Expanding gives $(1+t/8)(1+1.1t)\lambda^2\le(1+1.3t)\lambda^2\le1-2t$. Finally $U_b(a')\le(1-8\eta/3)U_b(a)$ since $b-a\le3/8$ and $s(1-s)[1+5(1+s)/32]$ decreases on $[5/8,1]$. This proves (1).

## 3. Old split histories

For $w>0$ set
$$
 h_1=y(w+q)/2,\quad h_2=y(w-q)/2,\qquad
 p_1=q(1+q/w)/2,\quad p_2=q(1-q/w)/2 .
$$
For $w=0$ take $h_1=yq$, $p_1=q$, $h_2=p_2=0$. Define
$$
 Z_b(a)=a(b-a)_+[2-9(1+a/b)/16],\quad
 S=p_1 Z_b(1-h_1/2)+p_2 Z_b(1-h_2/2).
$$
The contribution to $R$ after a split is at most
$$
 (1-8\eta/3)(1-3t/4)S . \tag{2}
$$

Indeed the split probability $Q$ satisfies $Q\le q$ and $Qm=q^2$. The joint probabilities of a split followed by confirmation and dissent are thus at most $(1+t/8)p_1$ and $p_2$, using the formula for $P$ in units of $y$. At $w=0$ only confirmation occurs. The corresponding magnitudes $u$ are bounded above by $h_i/(1-3t/8)$. To see this, $q\le m\le q/(1-3t/8)$ and $m\le1/2$. For confirmation use $y(w+m)/2$ when active. For dissent the denominator in $K(-m,w)$ with parameter $T$ is at least $2-3t/4$, using $w\le3/4$. At $w=0$ use $u=ym$.

Observe $h_i\le1/2$. Write $a=1-h_i/2\ge3/4$. Then
$$
 k\ge1+\eta-\frac u2(1-55t/32)\ge a+\eta+\frac{43t}{32}(1-a).
$$
If $k<b$, the [unstopped three-vote bound](../late/early.md) gives conditional contribution at most $Z_b(k)$, since the tail can be raised to $b,b,b$. In detail, at magnitude $v\le b$ the next expected square is at most $b^2/4+3v^2/4$. Iterate twice, use $b/4$ plus this last expected square divided by $4b$ as the final expected half-magnitude, then subtract $k/2$ and multiply by $4k$.

For $a\le a'\le v<b$,
$$
 \frac{Z_b(v)}{Z_b(a')}\le\frac{v(b-v)}{a'(b-a')}.
$$
The right side decreases with $v$. Thus $Z_b(a+\eta)\le(1-8\eta/3)Z_b(a)$ by $(b-a)^{-1}-a^{-1}\ge8/3$ when active. Next $b-k\le(1-43t/32)(b-a-\eta)$. Apply the ratio bound at $a'=a+\eta$ and $v=a'+(43t/32)(b-a')\le k$. Since $(b-a')/a'\le1/3$, the remaining factor including the probability correction is at most
$$
 (1+t/8)(1-43t/32)(1+43t/96)\le1-3t/4.
$$
All inactive cases contribute zero. This proves (2).

## 4. Retaining one gain from the new suffix

Put
$$
 h=\min(Xy,b),\quad D_0=\frac{93}{512}(1+h/2)(1+3h/4),\quad
 A=i-3/4+3h/16 .
$$
Then
$$
 R'\ge D_0(A-1.025t-1.17\eta)_+^2 . \tag{3}
$$
This is automatic when $w=0$. Otherwise $j,l\ge h$. Consider only the new unanimous history and only the fifth vote after dissent by $C$. Its opening agreement magnitude $r=K(j/2,l)$ is at least $(3h/4)(1-t/8)$, since $D(v,b)\le2+t/4$ on confirming votes of ability at most one. The probability of unanimity is at least $(1+h/2)(1+3h/4)(1-t/8)/4$. The resulting magnitude $u'=K(r,1)$ satisfies
$$
 1/2+3h/8-5t/32\le u'\le7/8 .
$$
The scaled gain at this history is at least
$$
 W(u')g(i,k(u'))=\frac{k(u')}{i}
 \left[i-1+u'/2-\eta-it u'(C+u')/2\right]_+^2.
$$
Here $k(u')\ge9/16$, $i\le z\le3/4$. In the bracket the total coefficient charged to $t$ is at most $5/64+(3/4)(7/8)(2+7/8)/2<1.025$ and that charged to $\eta$ at most $1+(3/4)(7/8)/4<1.17$. This gives (3).

## 5. Three-variable certificate

The following scalar comparison uses **6,083 closed boxes**. It is the only computational proof step here beyond the cited general results. Take an upper bound $\bar H,\bar S$ on each of $H,S$. Combining (1)–(3) with §1 bounds $F'+R'-F-R$ below by
$$
 L_0-\bar H-\bar S +t(2\bar H+3\bar S/4-L_1)+4\eta(\bar H+\bar S)/3
 +D_0(A-1.025t-1.17\eta)_+^2.
$$
Indeed $(1-2t)\bar H+(1-3t/4)\bar S\ge(\bar H+\bar S)/2$. For any $0\le p_*\le1.13(\bar H+\bar S)$, the tangent bound $D_0 v_+^2\ge p_* v-p_*^2/(4D_0)$ absorbs the $\eta$ term since $1.17\cdot1.13<4/3$. Thus it suffices to prove
$$
 L_0-\bar H-\bar S +p_*A-\frac{p_*^2}{4D_0}
 -\frac14(1.025p_*-2\bar H-3\bar S/4+L_1)_+>0 . \tag{4}
$$

Run `sh n7/copyseven/run.sh` to reproduce the [integer certificate](verify.cpp). The four starting domains use $X\in[0,1]$, $q\le w\le1-q$ or $w=0$, crossed with either $b=1,0\le y\le1$ or $y=1,5/8\le b\le1$. The respective counts are $3326,2686,33,38$ and maximum depth is 29.

* Use outward rounding to multiples of $2^{-26}$ and signed overflow trapping. Intersect the $w$ interval with the bounds from the upper endpoint of $X$ whenever $w>0$. Sort the lower and upper endpoints of $Xy,wy,y,b$ separately to bound $i,j,l,1$, including the placeholder zero. Bound $L_0,D_0,A$ below and $L_1$ above by elementary interval arithmetic.
* Bound $H,S$ above by multiplying the upper probability factors by the functions at upper $b$ and lower incoming magnitude. Both $U_b(a)$ and $Z_b(a)$ increase with $b$ and decrease with $a$ on the needed domains. For $U$ use the decreasing product in §2. For $Z$ use the ratio argument in §3 and direct differentiation in $b$. Enforce $q/w\le1$ and $w+q\le1$ when $w>0$.
* With $s$ the rounded lower bound on $2\bar H+3\bar S/4-L_1$, choose $p_*$ as the nonnegative part of the minimum of $1.13(\bar H+\bar S),s/1.025,2D_0 A_+$ using lower endpoints and rounding down. In particular $p_*=0$ if the lower bound for $A$ is nonpositive. Accept only a strictly positive lower bound in (4). Otherwise bisect the widest coordinate weighted in order $X,w,y,b$ by $2,1,3,2$, using both closed halves. The verifier aborts on unresolved boxes of weighted width below sixteen scale units.

The [exact order checks](check.py) include 1,080 independent rational comparisons, of which 432 lie at copying thresholds. Sorting only the opening triple with an unchanged suffix can fail. For instance, take abilities $(80,81,200,140000,198000,200000,400000)/10^6$ in increasing order. In zero-based ranks, the third vote in $0216453$ copies after agreement and is active on a split, yet
$$
 123667<10^{12}[\rho(0216453)-\rho(0126453)]<123668 .
$$
The check uses direct state likelihoods for this counterexample. The fixed comparator above can change the opening set.
