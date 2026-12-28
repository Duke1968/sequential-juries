# Conditional values and herding boundaries

**Model.** The states $A,B$ have equal prior mass. A voter of ability $b$ sees a signal $s\in[-1,1]$ of conditional density $(1+bs)/2$ under $A$ and $(1-bs)/2$ under $B$. Signals are independent conditional on the state. Each vote names the posterior favorite after the public history and the voter's own signal. A majority of three decides. Signal ties have probability zero.

Let $0<c<1$ be the greatest ability, $t=c^2$. Divide abilities, posterior bias $\Pr(A)-\Pr(B)$ and expected correctness above $1/2$ by $c$. Reversing the designated side reverses the signed bias. We use normalized units unless explicitly marked physical.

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

**Integration across switches.** On each straight exchange segment, each vote probability and posterior on a fixed branch is rational in the segment parameter. At each node the threshold condition has finitely many zeros unless identical on a piece, in which case one may take the copying rule throughout it. Induction over the finite history tree therefore gives a finite partition. At a copying threshold the vanishing branch has bounded continuation value and the surviving posterior agrees with its copying limit. The same argument applies at a zero of the incoming bias, by reflection or the signed formulas. Thus weighted values are continuous. Integrate any derivative comparison on the open pieces and pass to one-sided limits at their endpoints. The endpoint terms telescope.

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
A short factorization gives the sign. With $X=z^2$ the bracket is
$$
 (3X-2)(1-7a^2/4)-a^2[(1-X)(5/2-X)+X(1/4-a^2)] .
$$
The subtracted term is nonnegative. A positive loss thus requires $X>2/3$. Since
$$
 K(a)K(-a)=(2-a^2)^2-a^2X\ge4(1-7a^2/4),\qquad
 (X-a^2)/z\le z(1-a^2),
$$
we obtain
$$
 B\le \frac{a(1-a^2)z}{4}(3z^2-2)\le\frac{27}{32}(z-2/3)^2\le\frac{27}{32}(z-R)^2.
$$
Here $a(1-a^2)\le3/8$ on $[0,1/2]$, and $9(z-2/3)^2-(3z^2-2)=6(1-z)^2$. Dividing the loss bound by $16zc$ and combining it with the first term in fact gives
$$
 b(u)-f(u)\ge\frac{37}{512Z}(Z-r)_+^2.
$$
