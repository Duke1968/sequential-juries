# Two suffixes for every prefix with the strongest fourth

**Theorem.** Let $a_7\ge2a_6$. Fix any ordered first three voters and put $a_7$ fourth. Write $a<b<c$ for the three remaining abilities. The maximum over all six completions is attained by $cba$ or $bca$. The third [previous candidate](../suffix/README.md), $acb$, loses strictly whenever its first voter is informative at any live history.

Thus by the [position theorem](../third/README.md), at most $120\cdot2=240$ fixed orders suffice for the maximum. The [ordered opening theorem](../ordered/README.md) reduces this to 20. For ties, $acb$ can win only if $cba$ also wins. The comparison uses two directed integer interval certificates. No hypothesis on the order of the opening triple is required.

## 1. Coupling the two tied histories

First use units of $p=a_6$, writing $C=a_7/p$, $t=p^2<1/C^2$. The signed prior toward a contemplated ballot is $v$. For an informative vote of normalized ability $x$, use
$$
 D(v,x)=2+tv(x-v),\qquad
 P(v,x)=\frac{(x+v)D(v,x)}{4x},\qquad K(v,x)=\frac{x+v}{D(v,x)} .
$$
Otherwise the vote copies, including at equality. A confirmation by $C$ leaves magnitude at least $C/2\ge1$, so all subsequent votes copy. Up to reflection only the following histories matter.

* After agreement of the first two, $+++-$ leaves the favorite trailing 1–3. The magnitude before $C$ is at most $7/8$, hence at least $9/16$ afterward. On $++-+$ the favorite leads 3–1 and the magnitude is at least $3/4$ since the third vote's dissent left at most $1/2$.
* After a split of the first two, $+--+$ and $+-+-$ leave a tied tally. Call their magnitudes $r,R$, respectively. If a split occurs with positive probability the first history exists. The second may be absent.

Indeed a confirmation from magnitude $v<x$ leaves at most $(v+x)/2$, dissent leaves at most $x/2$, and copying preserves the bias. For the fixed third ability $z$, the confirmation magnitude, continued by copying, is increasing in its input. Consequently the pre-$C$ magnitudes on $+++$, $+--$, $+-+$ are weakly decreasing in that order. Dissent by $C$ reverses the inequalities. Thus the magnitude $h$ at $+++-$ satisfies $h\le r\le R$ whenever defined. The [tied lower bound](../twofold/README.md#two-observations-after-a-tied-tally) gives $r\ge5/[8(1-t)]$.

**Mass comparison.** Whenever both tied histories exist the second has no more mass than the first. Let $m<z$ be the magnitude after the split and put $s=K(m,z)$, $s'=K(-m,z)$. Then $s-s'\le m$, since $s\le(z+m)/2$ and $s'\ge(z-m)/2$. On $[0,3/4]$,
$$
 -\frac{d}{dv}\log P(-v,C)=
 \frac1{C-v}+\frac{t(C+2v)}{2-tv(C+v)}
 \le\frac45+\frac{7/8}{2-(3/8)(11/8)}<2 .
$$
Hence the ratio of their masses, second over first, is bounded by
$$
 \frac{P(-m,z)P(-s',C)}{P(m,z)P(-s,C)}
 \le \frac{z-m}{z+m}e^{2m}\le e^{2m-2m/z}\le1 .
$$

## 2. One comparison for the whole prefix

Now use units of the largest remaining ability $c$, relabeling the suffix abilities $0<a<b<1$ and reusing $h,r,R$ for the rescaled magnitudes. Put $t=c^2$ using physical $c$ in this definition. Thus $t\le1/4$. The lower bounds on the magnitudes in §1 still hold, since the unit decreased. In particular $r\ge5/[8(1-t)]$.

Let $A=a1b,\ B=b1a,\ E=1ba$, in order notation. When no tied magnitude is below $a$, the [suffix theorem](../suffix/README.md) gives $E\ge A$ on every history. If $a$ is informative at any 3–1 history, sorting the first pair of $A$ there improves strictly. Assume henceforth $r<a$. Define
$$
 \lambda=\left(\frac{11(1-a)}{10(a-r)}-1\right)_+,\qquad
 S=\frac{V(B)-V(A)}{b-a}+\lambda\frac{V(E)-V(A)}{1-a}.
 \tag{1}
$$
Here $V$ is conditional reliability divided by the physical $c$, up to any common additive constant. We use the same $\lambda$ at every history. We prove $S\ge0$ separately on 3–1 histories and a strictly positive weighted sum on the tied histories. Therefore at least one fixed completion $B,E$ beats $A$.

## 3. Tied histories

Write $g(x,v)=(x-v)_+^2/(4x)$ for the one-vote gain. For a tied input $r<a$ let
$$
 U(r)=\frac{V(B)-V(A)}{b-a},\qquad W(r)=\frac{V(E)-V(A)}{1-a}.
$$
Our first [integer certificate](verify.cpp) proves
$$
 U(r)>0,\qquad
 U(r)+\lambda W(r)>
 L:=\left(\frac{1-a}{8}-\lambda\frac{(2a-b)^2}{64a}\right)_+ .
 \tag{2}
$$
The details of its arithmetic are in §5. If the second tied history exists with $R<a$, apply (2) at $R$. Its own coefficient is at least $\lambda$. Since $U(R)>0$, interpolation down to $\lambda$ preserves strict positivity.

For $R\ge1$ all voters copy. In the remaining case $a\le R<1$, put $q=P(-R,1)$ and $s=K(-R,1)$. Under $A$ the first vote copies. The [copying comparison](../suffix/README.md#the-tied-case) gives
$$
 V(E)-V(A)\ge q P(-s,b)g(a,K(-s,b)).
$$
We have $s\le(1-a)/(2-2t)\le1/4$ and $s\le1-a$. Thus with $D=D(-s,b)$,
$$
 P(-s,b)g(a,K(-s,b))
 =\frac{(b-s)(aD-b+s)^2}{16abD}
 \ge\frac{(2a-b)^2}{32a}.
$$
Indeed $aD-b+s=2a-b+s[1-ta(b+s)]\ge2a-b+3s/4$, using $a(b+s)\le a(2-a)\le1$. Also $b\ge2a-b$ and $(1-u)(1+3u/4)^2\ge1$ on $0\le u=s/b\le2/5$.

To bound $B$, allowing its first vote to copy the favorite cannot improve it. To see this, the continuation through $1,a$ after this first ballot, which now leads 3–2, has value up to a constant
$$
 f(v)=v/2+P(-v,1)\,[j+g(a,j)],\qquad j=K(-v,1).
$$
On $0\le v\le1$ we have $j\le1/2<a$. The convex function $j+g(a,j)$ has tangent $\alpha j+\beta$ with $0\le\alpha\le1$, $0\le\beta\le1/4$. Each corresponding support
$$
 v/2+\alpha(1-v)^2/4+\beta P(-v,1)
$$
is convex and increasing for $v\ge5/8$, since $P(-v,1)$ has second derivative $3tv/2$ and first derivative at least $-9/16$. Thus $f$ is convex throughout and increasing above $5/8$. The expected posterior magnitude after vote $b$ is at least $R$ by the martingale property. Jensen gives the claim. With that vote copying, $B$ differs from $A$ only in using $a$ instead of $b$ after dissent by 1. Therefore
$$
 V(B)-V(A)\ge-q[g(b,s)-g(a,s)]\ge-q(b-a)/4.
$$
Combining the two bounds and $q\le(1-a)/2$ gives $S\ge-L$. By the mass comparison in §1 and strictness in (2), the sum over tied histories is positive.

## 4. The two 3–1 histories

On either history the gain over choosing the leader is the probability of three successive votes for the trailer times the final bias toward it. The [suffix theorem](../suffix/README.md) gives $V(E)\ge V(A)$.

**Favorite leads.** Write $-d$ for signed bias toward the trailer, $d\ge3/4$. If $a\le d$, order $A$ cannot change the leader. Otherwise start at $x=a,w=b$ and increase $x$ to $b$ as $w$ decreases to $a$. The gain of $x1w$ is
$$
 P(-d,x)P(j,1)[s+g(w,s)],\qquad j=K(-d,x),\quad s=K(j,1)\ge1/2 .
$$
The logarithmic derivative of the first factor is
$1/(x-d)-1/x-td/D(-d,x)\ge4-4/3-1/6$. Both $j,s$ increase, and $P(j,1)$ and $s+g(w,s)$ increase in $j,s$, respectively. The decrease from varying $w$ costs at most $1/(4s)\le1/2$ in logarithmic derivative. Thus $V(B)>V(A)$.

**Favorite trails.** Now $9/16\le h\le r<a$. For a suffix $x1w$ write $Q(x)=P(h,x)(1+K(h,x))^2/4$ for the bias mass after two confirmations. Set
$$
 d=1-h,\quad y=(x-h)/d,\quad z=(w-h)/d,\quad
 F=2+thdy,\quad J=(1-th^2)y/F,\quad j=h+dJ,\quad H=2+tjd(1-J).
$$
By expansion,
$$
 Q(x)=Q(h)+d^2 y\,T(y),\qquad
 T(y)=\frac{(1+th)^2dy^2+2y[h^3t(t-2)+3h+2]-4(1+h)(1-th^2)}{16xF}.
$$
The terminal gain of $x1w$ is $Q(h)+d^2 f(y,z)$, where
$$
 f(y,z)=yT(y)+\frac{(x+h)F(1+j)H}{64xw}
 \left[\frac{(1-J)(1+tj)}{H}-(1-z)\right]_+^2 .
$$
This follows by adding $P(h,x)P(j,1)g(w,K(j,1))$ to $Q(x)$.

Put $u=(a-h)/d$, $v=(b-h)/d$. The second [integer certificate](verify.cpp) gives
$$
 \frac{f(v,u)-f(u,v)}{v-u}
 +\mathbf 1_{\{a<K(h,1),\ T(u)<0\}}
 \left(\frac{11}{10}-\frac{u}{1-u}\right)_+[-T(u)]>0 .
 \tag{3}
$$
The first term equals the first term of (1) divided by $d$. When the indicator is one, sort $1ab$ to $E$. The first two voters in $1ab$ give bias mass $Q(h)$ since $a$ copies on confirmation by 1. Their confirmation probability is at least that for $a1$ by the [two-vote lemma](../suffix/README.md), while their resulting magnitude $K(h,1)$ is at most $K(K(h,a),1)$. Thus their terminal gain from $b$ is also at least that for $A$, giving $V(E)-V(A)\ge-d^2 uT(u)$. Since $h\le r$,
$$
 \lambda\frac{u}{1-u}\ge\left(\frac{11}{10}-\frac{u}{1-u}\right)_+ .
$$
This proves $S>0$ using (3).

## 5. Reproducing the two certificates

Run `sh n7/thirdlast/run.sh` from the project root. The [verifier](verify.cpp) uses signed integers with overflow traps, an interval unit of $2^{-24}$ and outward rounding for products and quotients. A box is accepted only with strictly positive lower margin. The two closed children cover the parent after bisecting a weighted longest edge. Endpoint trimming uses only the displayed domain inequalities.

The type $Z$ stores two endpoint intervals and their divided difference on a common segment. Products use $[fg]=[f]g_1+f_0[g]$ and quotients use $[f/g]=([f]-(f/g)_0[g])/g_1$. This avoids division by a vanishing ability gap.

* **Trailer.** Cover $9/16\le h\le1$, $0\le u\le v\le1$, $0\le t\le1/4$. Take endpoints $(y,z)=(u,v),(v,u)$ with slopes $1,-1$. For the positive-part square, its secant slope in its argument is the sum of the two positive parts when both arguments are nonnegative. Otherwise it lies between zero and that sum. Use the correction in (3) only when both indicator inequalities hold throughout the box, using $u<(1-th^2)/(2+thd)$ for the first. This takes 11,886 accepted leaves, maximum depth 20.
* **Tie.** Cover $5/8\le r\le1$, $0\le k,v\le1$, $0\le t\le\min(1/4,1-5/(8r))$. Put $a=r+(1-r)k$, $b=a+(1-a)v$, $w=[11(1-k)/10-k]_+$. Then $\lambda=w/k$. Test $U>0$ and (2) multiplied by $k$, or just $U>(1-a)/8$ when $w=0$. This takes 1,767,603 accepted leaves, maximum depth 31.

For clarity, the tie routine evaluates the following expression for a suffix $XYZ$. Put $p=P(-r,X)$, $J_\pm=K(\pm r,X)$. Its gain above choosing the current favorite is
$$
 g(X,r)+[(1-p)F(J_+)+pF(J_-)]/16,\quad
 F(J)=\frac{L}{Y}\left(V+2L+\frac{L^2}{V}\right),\quad
 L=(Y-J)_+,\quad V=Z[2-tJ(Y+J)].
$$
Indeed $F/16$ is the gain from $Y$ plus the gain from $Z$ on a dissent by $Y$. The latter is active whenever dissent occurs since $Z\ge a>5/8$ and the dissent magnitude is at most $1/2$.

From $A$ to $B$ or $E$, write $X=a,x$ at the endpoints. Take endpoint slopes $(1,0,-1)$ or $(1,v-1,-v)$ for $(X,Y,Z)$. The first-vote slopes are
$$
 [g]=\frac{1-r^2/(ax)}4,\quad
 [p]=\frac r4\left(\frac{2-tr^2}{ax}-t\right),\qquad
 [J_\pm]=\frac{2(1-tr^2)}{D(\pm r,a)D(\pm r,x)} .
$$
Only $J_+$ at $E$ can cause copying by $Y$. For this branch take the maximum of the unclipped slope and $-(1-J_{+,0})/(1-a)=-1-k(1+tra)/[(1-k)D(r,a)]$ for both $L$ and $L/Y$, whose initial values coincide since $Y_0=1$. Finally with $m_i=L_i/V_i$ use
$$
 [V+2L+L^2/V]=(1-m_0m_1)[V]+(2+m_0+m_1)[L].
$$
These secant formulas enclose all strict inputs even when the enclosing boxes touch equal abilities.

## 6. Exact diagnostics

Run `python3 n7/thirdlast/check.py`. The [diagnostic](check.py) checks 642 rational profiles independently of the certificates. For the following fixed-prefix examples it reconstructs all three scores both by posterior gains and by direct integration of state likelihoods. All abilities in each row are divided by 2,000.

| Prefix | Remaining abilities | Strict order | Witness gap |
|---|---|---|---|
| $2,84,43,200$ | $90,91,100$ | $B>A>E$ | $A-E>10^{-5}$ |
| $3,91,96,200$ | $65,71,100$ | $E>A>B$ | $A-B>2\cdot10^{-5}$ |

Both examples have an informative $a$ on a tied history. Each of the two retained suffixes can fail individually to dominate the discarded one.
