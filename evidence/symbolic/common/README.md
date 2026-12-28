# Conditional values and herding boundaries

**Model.** The states $A,B$ have equal prior mass. A voter of ability $b$ sees a signal $s\in[-1,1]$ of conditional density $(1+bs)/2$ under $A$ and $(1-bs)/2$ under $B$. Signals are independent conditional on the state. Each vote names the posterior favorite after the public history and the voter's own signal. A majority of three decides. Signal ties have probability zero.

Let $0<c<1$ be the greatest ability, $t=c^2$. Divide abilities, posterior bias $\Pr(A)-\Pr(B)$ and expected correctness above $1/2$ by $c$. Reversing the designated side reverses the signed bias. We use normalized units unless explicitly marked physical. Run **python3 scripts/verify.py** followed by **python3 symbolic/common/check.py**. The [algebra check](check.py) verifies 14 identities by rational cancellation and one sign by coefficient expansion.

## 1. Conditional calculation

For normalized ability $p$ and incoming bias $v$ toward a designated side, the vote favors that side exactly when $v+ps\ge0$, orienting the signal toward it. If $|v|<p$, the two conditional probabilities of this vote are
\[
 m\pm d,\qquad m=\frac{1+v/p}{2},\qquad d=\frac{cp}{4}(1-v^2/p^2).
\]
The prior weights are $(1\pm cv)/2$. Thus the vote has probability $P(v,p)$ and updates the bias to $K(v,p)$ toward itself, where
\[
 D=2+tv(p-v),\qquad
 P(v,p)=m+cvd=\frac{(p+v)D}{4p},\qquad
 K(v,p)=\frac{vm+d/c}{P(v,p)}=\frac{p+v}{D}.
\]
Reflection gives the other vote. The denominator is positive since $|v|\le p\le1$ and $t<1$. At $|v|\ge p$ the voter copies the favorite and the bias is unchanged. At equality the formulas give mass one on the possible vote and zero on the other. Any use of $K$ on the impossible branch denotes a limit multiplied by zero mass.

For $0\le u\le p$ abbreviate
\[
 P=P(u,p),\quad Q=1-P=P(-u,p),\qquad r=K(u,p),\quad s=K(-u,p).
\]
Then $Pr-Qs=u$ and $Pr+Qs=(p^2+u^2)/(2p)$. Including the case $u>p$, the expected posterior magnitude divided by two is therefore
\[
 u/2+g(p,u),\qquad g(p,u)=\frac{(p-u)_+^2}{4p}.
\]
For $|v|<p$, differentiation gives the following derivatives, which extend to equality from the active side.
\[
 K_v=\frac{2-t(p^2-2pv-v^2)}{D^2}>0,\quad
 K_p=\frac{2(1-tv^2)}{D^2}>0,\quad
 P_v=\frac{2+t(p^2-3v^2)}{4p}>0,\quad
 P_p=-\frac{v[2-t(p^2+v^2)]}{4p^2}.
\]
In particular $s\le p/2\le r\le p$.

## 2. The two-voter suffix

Orient bias $j$ toward the 2–1 leader. Let $Z,W$ be the remaining abilities. Write $L(j)$ for the conditional value. For $|j|\le Z$ put
\[
 A=Z-j,\qquad D=2-tj(Z+j),\qquad v=A/D.
\]
The fourth vote leaves a tie only on dissent, of mass $AD/(4Z)$ with new magnitude $v$. Therefore
\[
 L(j)=\frac{Z^2+j^2}{4Z}+H(j),\qquad
 H(j)=\frac{AD}{4Z}g(W,v)=\frac{A(WD-A)_+^2}{16ZW D}.
\]
Indeed a vote for the leader ends the election with that side favored by the posterior. If $j>Z$ the value is $j/2$. If $j<-Z$ it is $|j|/2+g(W,|j|)$, since the fourth voter forces a tie. These formulas agree at both switches.

**Convexity for $W\le Z$.** Outside $[-Z,Z]$ the value is $|j|/2$ and we set $H=0$. At $WD=A$ the correction and its first derivative vanish. At $-Z$ the inner slope is $-1/2$, including $W=Z$. At $Z$ the inner slope is $1/2-W(1-tZ^2)/(8Z)$, so the slope jumps upward. The inactive inner piece is quadratic.

To check the remaining curvature, use **physical units** $u=cj,\ z=cZ,\ w=cW$, with $\mathcal L(u)=cL(u/c)$. On $|u|<z$ put $n=z-u$, $K=2-u(z+u)$. When $wK>n$,
\[
 \mathcal L=\frac{z^2+u^2}{4z}+\frac{n(wK-n)^2}{16zwK},\qquad
 8wzK^3\mathcal L''=wK^3(2+3uw)+nF,
\]
\[
 F=2n^2+7n^2z^2+18nz(1-z^2)+12(1-z^2)^2.
\]
Only $2+3uw<0$ needs attention. Write $a=-u>0$. Then $n=z+a\ge2a$, $K=2+a(z-a)\le9/4$, and $3a-2\le a^3$ by $(a-1)^2(a+2)\ge0$. Thus
\[
 wK^3(3aw-2)\le (9/4)^3 a^3<16a^3\le 2n^3\le nF .
\]
Consequently $L$ is convex with every slope in $[-1/2,1/2]$. All switches involve continuous values. The only possible derivative jump in $L$ is at $Z$.

## 3. Tally comparison

Return to normalized units, with $W\le Z$ and third ability $h$. After the first pair, let $u$ be the bias magnitude. For $u<h$ use $P,Q,r,s$ of §1 with $p=h$. Following agreement and disagreement of that pair, respectively, the values are
\[
 f(u)=Pr/2+QL(-s),\qquad b(u)=PL(r)+QL(s).
\]
Indeed following agreement a third agreement decides the election. After a split opening, the third voter becomes the leader. At $u\ge h$ the corresponding values are $u/2$ and $L(u)$. At $u=h$ continuity follows from $Q=0$ and $r=h$.

For $0\le u\le\min(h,1/2)$,
\[
 b(u)-f(u)\ge (Z-r)_+^2/(16Z).
\]
In fact $b-f=P[L(r)-r/2]+Q[H(s)-H(-s)]$. The first term is at least $(Z-r)_+^2/(8Z)$ since $P\ge1/2$. A negative second term requires $s<Z$ and $W>v(-s)$ with $v(j)=(Z-j)/(2-tj(Z+j))$. Here $v$ decreases in $j$ by §1. Therefore both $H(-s)$ and the ratio $H(-s)/H(s)$ increase with $W$ in this region, the latter by the factor $[(W-v(-s))/(W-v(s))]^2$. Thus a positive loss is largest at $W=Z$.

Return briefly to physical units $a=cs$, $R=cr$, $z=cZ$. By §1, $a\le1/2$ and $R\le6c/(8+c^2)\le2/3$. At $w=z$ put
\[
 K(j)=2-j(z+j),\quad J(j)=\frac{(z-j)(zK(j)-z+j)^2}{zK(j)},\qquad
 B=\frac{J(-a)-J(a)}2 .
\]
The physical loss is at most $B/(16z)$ since $Q\le1/2$. Clearing denominators gives
\[
 BzK(a)K(-a)=a(z^2-a^2)[3z^2+a^2-2-z^2a^2(2+z^2-a^2)].
\]
For $z\le2/3$ the right side is nonpositive. For $2/3\le z\le1$ the checker expands $[(z-2/3)^2-B]zK(a)K(-a)$ under $a=X/[2(1+X)]$, $z=(2+3Y)/[3(1+Y)]$, clearing the positive denominators. Its 54 nonzero coefficients are positive. Hence $B\le(z-2/3)^2\le(z-R)_+^2$ by continuity on the closed rectangle. Dividing the resulting loss bound by $c$ proves the stated inequality.

## 4. The descending herding case

**Strongest third and descending pair herds.** Suppose $h=1$, $0<X<Y/2$ and $Y\le1$. Then the ascending opening $(X,Y)$ strictly beats $(Y,X)$ for the same suffix $(1,Z,W)$. To prove this, first establish two inequalities.

* $f$ is strictly convex on $[0,3/4]$. At any contact $-s$ of $L$, a supporting line $\alpha j+\gamma$ has $\gamma\ge0$ since $L\ge |j|/2$ and $|\alpha|\le1/2$. Its slope is at most $(L(Z)-L(-s))/(Z+s)\le(Z-s)/(2(Z+s))\le7/18$ because $s\ge1/8$. Substitution in $f$ gives a minorant with second derivative $(1-2\alpha)/4+3t\gamma u/2\ge1/18$. The supremum of these minorants equals $f$.
* $b(u)\ge f(0)$ for $0\le u\le1/2$. Indeed $L(0)\le9Z/32<L(1/2)$ since $L(1/2)\ge1/4$ for $Z\le1/2$ and $L(1/2)\ge Z/4+1/(16Z)$ otherwise. Hence $L$ is increasing on $[1/2,1]$ and Jensen gives $b(u)\ge L((1+u^2)/2)\ge L(1/2)=b(0)\ge f(0)$ by §3.

The descending pair leaves magnitude $u_0=Y/2$ with certainty. Write $\pi=P(X/2,Y)$, $U=K(X/2,Y)$, $M=K(-X/2,Y)$. The ascending pair gives a random magnitude $V$ with these outcomes and probability $\pi$ of $U$. Here $M\le u_0<U\le3/4$ and $\mathbb EV=u_0+\epsilon$ with $\epsilon=X^2/(8Y)$. Strict convexity gives $\mathbb Ef(V)>f(u_0)+\lambda\epsilon$ for any supporting slope $\lambda$ of $f$ at $u_0$.

If $\lambda\ge0$, use $b(M)\ge f(M)$ from §3. If $\lambda<0$, convexity gives $b(M)-f(M)\ge f(0)-f(M)\ge-\lambda M$. In this case $(1-\pi)M=(Y-X/2)^2/(4Y)>\epsilon$. Either way,
\[
 \mathbb Ef(V)+(1-\pi)[b(M)-f(M)]>f(u_0).
\]
