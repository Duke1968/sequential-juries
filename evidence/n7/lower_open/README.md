# The unique optimal opening for $C=a_7/a_6\ge123/50$

**Theorem.** Every optimum has prefix $3456$ in zero-based ranks. Thus three orders $3456210,3456120,3456021$ suffice to find the maximum by the [suffix theorem](../suffix/README.md). The [sharp ratio proof](../critical/README.md) reduces this further to two candidates and gives all ties.

The [opening proof for $C\ge5/2$](../between/README.md) handles the upper range. Throughout this extension $2.46\le C\le2.5$. The [position theorem](../third/README.md) fixes voter 6 fourth, using its hand proof since $C>12/5$. We give the estimates anew. The critical improvement in §5 credits the value of the second suffix voter on a 3–1 history against that voter's potential cost on a 2–2 history.

All decimals are rational. Divide abilities and biases by $a_6$ and put $t=a_6^2$. Write $x,y,d,C$ for the opening, $\ell=\min(x,y,d)$, and $b$ for the largest suffix ability. For informative votes use
$$
 D=2+tv(w-v),\qquad K(v,w)=\frac{w+v}{D},\qquad P(v,w)=\frac{(w+v)D}{4w},
 \qquad g(w,v)=\frac{(w-v)_+^2}{4w}\quad(v\ge0).
$$
Here $v$ is the signed incoming bias toward the indicated vote, $K$ the resulting magnitude, $P$ the vote probability and $g$ the expected gain from observing the vote at prior magnitude $v$. At copying retain the incoming bias and assign no mass to dissent, including at equality.

Maximize $F+R$, the expected squared normalized bias after three votes plus $4C$ times the expected normalized gains after $C$, by the [gain formula](../third/README.md). The [moment theorem](../moment/README.md) and [observation monotonicity](../opening/README.md) uniquely maximize $F$ at $345$. A competing opening therefore requires $R>0$.

Confirmation by $C$ leaves magnitude at least $C/2>1$. Dissent at previous magnitude $u$ gives
$$
 k=K(-u,C),\qquad W(u)=4C P(-u,C)=(C-u)[2-tu(C+u)]\le4k .
$$
Iterating the bound $(1+v)/2$ gives $u\le7/8$. Any gain needs $k<b\le1$, whence $k\ge .7925$, $u>.46$ and
$$
 t<\frac{u-.46}{u(2.46+u)}\le\frac{.415}{.875(2.46+.875)}<.143.
$$

## 1. Moment estimates

Use $X=x^2,Y=y^2,Z=d^2$. For a sorted triple or $\ell>.75$, all three observations are informative. Write $U=K(x/2,y)$, $m=K(-x/2,y)$, $P=P(x/2,y)$, $Q=1-P$. In normalized units the [one-vote second moment](../moment/README.md) is $H_B(v)=h_{tB}(tv)/t$. For $0\le v\le B\le1$,
$$
 (3-t)/4\le H'_B(v)\le(3+tv)/4,\qquad
 (1-tv)/4\le \partial_B H_B(v)\le1/4,\quad
 0\le H''_B(v)\le 2t(17+4t)/(4-t)^3<.613t.
$$
Then $T=PU^2+Qm^2=H_Y(X/4)$ and $F=P H_Z(U^2)+QH_Z(m^2)$. Put $L=H'_Z(U^2)$ and $\delta=L-H'_Z(m^2)\le .35t$. Comparing secants with endpoint slopes gives
$$
 F_X\ge(3-t)^2/64>.1269,\quad
 F_Y\ge (3-t)T_Y/4-\delta |P_Y|(U^2-m^2)>.1269,\quad
 F_Z\ge(1-9t/16)/4 .
$$
Indeed $m_X<0$, $P_X,U_X>0$, $P_Y<0$, $m_Y,U_Y>0$, $|P_Y|\le x/(8y^3)$, $U\le y$. For $\ell>.75$ we also have
$$
 F_Y-F_X\ge L(T_Y-T_X)-\delta[2Qm(m_Y+|m_X|)+P_X(U^2-m^2)]>.023,
$$
$$
 F_Z-F_Y\ge(1-9t/16)/4-(3+9t/16)/16-.35t/6>.0625-.235t.
$$
For the first use $T_Y-T_X\ge(1-t/4)/4-(3+t/4)/16$, $Q\le.3125$, $m\le.331$, $m_Y\le.38$, $|m_X|\le.17$, $P_X\le.248$. These follow by differentiation using
$$
 K_v=\tfrac12+[t(3v^2-w^2)-t^2v^2(w-v)^2/2]/D^2,\qquad
 K_w=2(1-tv^2)/D^2,\qquad P_v=[2+t(w^2-3v^2)]/(4w).
$$

## 2. Weak openings and the extra dissent histories

At any history with three voters left, the [unstopped bound](../late/early.md) gives conditional contribution to $R$ at most $.875 b(b-k)_+$. Indeed for $v=k/b<1$, $v[2-(9/16)(1+v)]\le.875$. In particular if the third vote dissented then $u\le1/2$ and the contribution is at most $E=.875 b(b-.98)_+$. These histories cannot yet be discarded.

On the unanimous history the tally after dissent by $C$ is 3–1 with the trailer favored. An informative confirmation at ability $w$ raises magnitude $v$ by at least $.42(w-v)$ since $(1-t)/(2+t/4)>.42$. As in [the convex endpoint argument](../between/README.md), the conditional three-voter gain is at most
$$
 (1+.58^2+.58^4)(b-k)_+^2/(4b).
$$
Indeed bound each confirmation probability by one and induct on the number left. The current gain plus the bound using the new gap $b-v-.42(w-v)$ is convex in $w\in[v,b]$, so take either endpoint. Copying contributes zero and keeps the old gap. Since $u\le .75+\ell/8$ even with copies, the conditional contribution is at most
$$
 J=1.45 L_0(b-L_0)_+^2/b,\qquad L_0=.855-\ell/16
$$
by decreasing $k$ to $L_0$.

The first two split with probability at most $q=1/2-\ell/4$. Conditional on this split $m\le K(-\ell/2,1)\le\min(q+.2t,1.06q)$. If $u>1/2$ the third vote must actively confirm. Then $u\le(d+m)/2$ and
$$
 k\ge(C-u)/2+t u(C^2-u^2)/4\ge L_1+(1-d)/4,\qquad L_1=.855+\ell/16 .
$$
Use $P(m,d)\le.51(1+1.06q/d)$. The product of this bound with $(b-L_1-(1-d)/4)_+$ increases with $d$ since $b-L_1<1/4$. Counting the smaller histories at cost $E$ gives a bound conditional on a split of
$$
 V=E+.875 b\cdot.51(1+1.06q)(b-L_1)_+ .
$$
Thus $R\le\max(J,E,(1-q)J+qV,(1-q)E+qV)$.

For $\ell\le.75$ we have $b>.7925$ if $R>0$. Sort, then replace $\ell$ by $b$ while continuously sorting. By §1 the moment increases by at least $.1269(b^2-\ell^2)$. Divide the four upper bounds by $b^2-\ell^2$. Each increases through $b=1$. For terms of the form $b(b-L)_+$ use $L>\ell$, and for $J$ use $L_0-\ell\ge (b-L_0)(b-\ell)/(2b)$ where active. At $b=1$ the four numerators are convex in $\ell$ on $[0,.75]$ by their displayed products. Checking $0,.75$ gives margins above $.0019$ against $.1269(1-\ell^2)$, excluding every such opening.

## 3. The two remaining histories

From now on $\ell>.75$. Here $m\ge.125$, and a third dissent gives $u\le K(-.125,1)<.46$. Only $+++-$ and $+--+$ up to reflection can matter. Put
$$
 u=K(U,d),\quad s=K(m,d),\quad k=K(-u,C),\quad l=K(-s,C),
 \qquad A=P P(U,d),\quad B=Q P(m,d).
$$
For a fixed suffix write $G(k)$ for the conditional gain on the first history and $N(l)$ on the second. Thus
$$
 R=A J(u)+B I(s),\qquad J=W(u)G(k),\quad I=W(s)N(l).
$$
We have
$$
 k\ge .7925+Y_0+.92t,\quad Y_0=(1-d)/4+(1-y)/8+(1-x)/16,
 \quad k\ge .7925+1.15t,
$$
$$
 l\ge .855+x/16+.63t>.90,\qquad
 J\le .05(1-4t),\quad I\le .875(1-l)_+ .
$$
For $k$ use $u\le u_0=d/2+y/4+x/8$ and $u_0(2.46^2-u_0^2)/4>.92$ for $21/32\le u_0\le7/8$, exceeding $1.15$ at the upper endpoint. For $l$ use $m\le(1-x/2)/2+.125t$ and $s>.46$ when active. At $s\le.46$, $l\ge K(-.46,2.46)\ge1+.67t$. The bound for $J$ follows from §2 by convexity of $1.45k(1-k)^2$ at $k=.7925+1.15t$, checking $t=0,.143$.

**Monotonicity of $J$.** On a path of confirmations at $.7925\le v<w\le1$, $.5\le K_v\le.60$ and $P_v/P\le1/(2v)\le.632$. The logarithmic derivative in $k$ of every positive term of $G$ is at most $1.02-.5/(1-k)$ by the product rule, since at most two earlier confirmation factors occur and the magnitude derivative is at least $1/4$. A copy has probability one and magnitude derivative one. On the active range
$$
 -k'(u)=\frac{1-tk(C+2u)}{2-tu(C+u)}\ge .5-2.125t,
 \qquad -W'/W\le .632+2.69t
$$
since $2-tu(C+u)>C-u\ge1.585$. Put $z=.2075-1.15t$. The polynomial
$$
 (.5-2.125t)(.5-1.02z)-(.632+2.69t)z
$$
has positive coefficients. Thus $J$ is nondecreasing.

**Bounds for $I$.** For suffix $w,h,j$ suppose $h\ge j$ or $h\ge.75$. Define
$$
 H(v)=g(h,v)+P(-v,h)g(j,K(-v,h))\quad(v<h),\qquad H(v)=0\quad(v\ge h).
$$
This is the gain after a fifth vote favoring the new leader. For $v<h$,
$$
 -.68\le H'(v)\le-.7(h-v)/(2h),\qquad H(v)\le H(0)\le9/32.
$$
Indeed $K_v(-v,h)\le.60$, $P(-v,h)\le(h-v)/(2h)$, $|g_v|\le.5$ and $P_v(-v,h)j/4\le2.143/(16\cdot.75)$. Use $H(0)=h/4+g(j,h/2)/2$. For $v\ge.90$,
$$
 -.189\le H'(v)\le-10 H(v)
$$
since $(1-v)/2+1/(8v)<.189$ and $P_v(-v,h)/P(-v,h)\ge1/(h-v)$ when informative.

If $l\ge w$, $N(l)=H(l)$. Otherwise put $r=K(l,w), z=K(-l,w), p=P(l,w), q=1-p$. Then
$$
 N(l)=g(w,l)+pH(r)+qH(z).
$$
Here $p'/p\le.56$, $-q'/q\ge 1/(w-l)$, $.5\le r'\le.60$, $|z'|\le.60$. Thus $N'\le-4N$. The confirmation term has logarithmic slope at most $.56-5$ and the positive derivative from $H(z)$ costs at most $.68\cdot.60q$, covered by the slope of $g(w,l)$. For $l<1$ the preceding bounds with $s\le.666$ give $-l'(s)\ge.5-1.92t$, $-W'(s)/W(s)\le.558+2.14t$, so $I'\ge0$. Since $-l'(s)\le.5$,
$$
 I'\le2l[-N'(l)]\le.1+2\cdot.60\cdot.189+9/32<.61,
$$
using $p'\le1/(2w)$ and omitting positive terms in $N'$.

## 4. Sorting the opening

Keep the suffix fixed with last pair decreasing. In a swap move both adjacent abilities at unit speed along their line of fixed sum. For $0\le v<w\le1$, $.42\le K_w\le.5$ and $0<K_v\le.60$. For $v=-x/2$ and $w=y$, $K_w\le.56$ and $K_v\le.51$. These follow from §1, using $K_w\ge(1-t)/2$ on the positive side by expansion. The probability derivative in ability is $P_w=-v[2-t(w^2+v^2)]/(4w^2)$.

When $x>y$, decreasing $x$ and increasing $y$ raises $U,m$ and hence $u,s$. The split probability increases. The loss in $R$ is at most
$$
 .05(P_{\rm old}-P_{\rm new})
 =.05(x^2-y^2)\frac{8-t(x^2+y^2)}{32xy}<.023(x^2-y^2).
$$
The moment gain in §1 exceeds this.

When $y>d$, decreasing $y$ and increasing $d$ raises $u,s$ since $.42>.60\cdot.56$. A dot denotes differentiation along this path. Since $P\le.85$, $P(m,d)\le.737$, $0<\dot P\le.445$, we have
$$
 -\dot A\le.85[.75/(2\cdot.75^2)+(2.143/3)\cdot.5]<.872,
$$
$$
 -\dot B\le .3125[.331/(2\cdot.75^2)+(2.143/3)\cdot.56]+.445\cdot.737<.547 .
$$
The loss per unit is at most
$$
 .872\cdot.05(1-4t)+.547\cdot.875(.098125-.63t)_+
 <1.5(.0625-.235t)
$$
by checking the endpoints $0,.143$. The moment gain again exceeds this. All sorting improvements are strict.

## 5. Replacing the weakest opening voter

After sorting, suppose $b>x$. Put $b$ first in the suffix or second after a voter $w>l$ with the last pair decreasing. This suffices since if $w\le l$ the [suffix theorem](../suffix/README.md) permits descending replacement on both relevant histories. Increase $x$ and decrease this original $b$ at unit speed until exchanged, keeping all other voters fixed even as ranks cross. Either $h\ge j$ or $h\ge.75$ in the notation of §3. We show
$$
 \frac{d}{d\tau}(F+R)>.4(x-b). \tag{1}
$$
The right side integrates to zero. Throughout this interpolation keep the original scale $a_6$ fixed. The estimates only require that every weak ability be at most one in that scale.

Let $L=.145-x/16$. Holding the suffix fixed, the cost in $BI$ per unit increase of $x$ is at most
$$
 .078B+.875(L-.63t)_+ |B_x| . \tag{2}
$$
Indeed $K_v(m,d)\le.5$, $|m_x|\le.255$ and $I'\le.61$. Increasing $x$ alone increases $AJ$ weakly. We now bound the remaining costs, writing $\partial_b$ for changes in the suffix at fixed opening.

### Case 1. Voter $b$ first

Here $w=b$ and $h\ge j$. If $b\le k$ then $b\le l$ too and neither suffix derivative costs anything. Assume $b>k$. Put $z_0=1-k/b$ and $r_0=(1+k)/2$.

The first contribution to $AJ$ is $AWg(b,k)$. Along the exchange
$$
 -k_x\ge.0625-.33t,\qquad (AW)_x/(AW)\ge.385-.65t.
$$
For the first bound combine §3 with $U_x\ge.25-.08t$, $K_v(U,d)\ge.5-.13t$. For the second use $u_x\le.125+.11t$, $P_x/P\ge1/3-t/16$, $P_v(U,d)/P(U,d)\ge4/7-.375t$ and §3. These follow by differentiating, with $U\ge.5625/(1+t/8)>.552$. The cost in the first term is at most
$$
 A f_1,\qquad f_1=k[(1.875+.66t)z_0-(1+(.385-.65t)b)z_0^2] . \tag{3}
$$
Indeed divide the derivative by $AW$ and use $W\le4k$.

After the first confirmation the magnitude $K(k,b)\le r_0$ decreases at rate at least $.42$. Its probability $P(k,b)$ increases, since $-P_b\ge k(2-2t)/4$ while $P_v|k_x|\le .632\cdot.08$. The remaining gain is nonincreasing in incoming magnitude term by term by §3. In particular the next voter $h$ yields a saving per unit of at least
$$
 AW P(k,b)\cdot.42(h-r_0)_+/(2h) \ \ge\ B(9/16)(h-r_0)_+ . \tag{4}
$$
Use $A>.53$, $B<.231$, $W>(1.585)^2$, $P(k,b)\ge(1+k)/2$ and $h\le1$.

This saving offsets excess cost on the tied history. We claim
$$
 \partial_b I\le (9/16)r_0+.01+(9/16)(h-r_0)_+ . \tag{5}
$$
If $l\ge b$ the derivative vanishes. Otherwise set $a=l/b$ and use $r,z,p,q$ from §3. Differentiating $N$ in $b$ gives an upper bound on $\partial_b I$ of
$$
 l(1-a^2)+2a^2 H(z)+4lq H'(z) K_w(-l,b),
$$
or zero if this bound is negative. The confirmation term decreases since $p$ decreases and $r$ increases. If $h\le.75$ use $H(0)\le9h/32$. The resulting bound $l(1-a^2)+(27/64)a^2$ is at most $.513$ by setting $a=l=.90$ successively.

If $h>.75$ then $0\le z<.059$ and $H'(v)\le-.39$ on $[0,z]$. Indeed the first gain has derivative at most $-(1-.059/.75)/2$, while the positive term costs at most $.5\cdot.27\cdot.5$, since $j\le h$ and $K(-v,h)\ge(h-v)/2$. Thus $H(z)\le9h/32-.39z$. Use $z\ge(b-l)/2$ and $D(-l,b)K_w(-l,b)\ge1$. The bound becomes
$$
 .61l(1-a^2)+(9/16)h a^2
$$
since $a(1+a)(b-l)=l(1-a^2)$. Subtracting $(9/16)(h-r_0)_+$ leaves at most $(9/16)r_0+.01$ because
$$
 (.61l-.504)_+\,2(1-l)<.01,\qquad (9/16)r_0>.504 .
$$
This proves (5). Combining (3)–(5) bounds the costs beyond (2) by
$$
 A f_1+B[(9/32)(1+k)+.01]. \tag{6}
$$

### Case 2. Voter $b$ second

Here $h=b$. We first show $\partial_h I\le .59$. For a confirmation let $r=K(l,w)$, or $r=l$ for a copied first vote. If $r<h$, multiplying a positive derivative $\partial_h H(r)$ by $4r$ instead of $W(s)\le4l$ gives an upper bound. Differentiating the first gain and the dissent probability gives at most
$$
 r(1-r^2/h^2)+jr^2/(2h^2).
$$
If $j<.5$ this is below $.44$. Otherwise $K(-r,h)<.059$ so $-g_v(j,K(-r,h))\ge.44$. The derivative of this dissent magnitude therefore saves at least $.44(r/h)(h-r)$, using $D(-r,h)K_w(-r,h)\ge1$. Since $(r-.5)(1+r/h)/h\le r/h$, the bound is at most $.5+.56(h-r)\le.556$. At $r\ge h$ the derivative is zero on the copying side. For dissent by $w$, $W(s)\partial_h H(z)\le 1+z/(2h^2)<1.053$. Weighting by $q\le.05$ gives the claim.

For $AJ$, holding $b$ fixed while increasing $x$ only helps. The first voter $w$ still exceeds $k$ because $k$ decreases and originally $w>l\ge k$. Thus its confirmation magnitude is at least $r_1=k+.42(.90-k)_+$. Decreasing $b$ only helps later gains by lowering the confirmation magnitude and raising the probability. The total cost beyond (2) is therefore at most
$$
 A f_2+.59B,\qquad f_2=k(1-r_1^2/b^2)_+. \tag{7}
$$

## 6. Checking the exchange

At fixed $x,y,d,t,C$ the positive functions $A f_i$ increase in $b$ at rate above $.4$. For (3) the derivative divided by $A$ is at least
$$
 .7925[(1.875-2\cdot1.385\cdot.2075)\cdot.7925-.385\cdot.2075^2]>.80 .
$$
For (7) use $2(.7925)^3$. Since $A>.53$, the worst bound in (1) on either active range occurs at $b=1$. When there is no unanimity cost use $b=.75$ on the right of (1). This case follows from $B\le(.5-x/4)\cdot.737$, $|B_x|<.32$ and
$$
 x(3-.143)^2/32-.4(x-.75)>
 .668(.5-x/4)\cdot.737+.875L\cdot.32 ,
$$
checking $x=.75,1$.

At $b=1$ put $k_0=.7925$. We have
$$
 f_1\le .2612-.7(k-k_0)+.14t,\qquad
 f_2\le .241-.6(k-k_0).
$$
Indeed the coefficient of $t$ in (3) is at most $.14$ since $k(1-k)$ decreases. Bound the constant parts by tangents to the concave cubics
$$
 k(1-k)(1.875-1.385(1-k)),\qquad
 k[1-(.58k+.378)^2]
$$
at $k=.7925,.843$ respectively. The tangent lines lie below the stated affine bounds at $k=.7925,1$. Both resulting costs (6),(7) decrease in $k$ since $.7A>(9/32)B$. Substitute $k=k_0+Y_0+.92t$.

Define
$$
 Q_0=(1-x/(2y))/2,\quad V=(1+(y+x/2)/(2d))/2,
 \quad S(t)=\tfrac12(1+(y-x/2)/[(2-.75t)d])(1+t/8),
$$
$$
 D_0(t)=\frac{.25+t/8}{y}S(t)+Q_0(1/(2d)+t/4)\cdot.255.
$$
Then
$$
 A\le (1-Q_0)V(1+.26t),\qquad B\le Q_0S(t)\le Q_0 S(0)(1+.26t),
 \qquad |B_x|\le D_0(t)<.32 .
$$
For the middle estimate use $(y-x/2)/(2d)\le5/12$. The logarithmic derivative of $D_0$ in $t$ is below one, so $(L-.63t)_+ D_0(t)\le L D_0(0)$.

It suffices to verify
$$
 x(.28125-.1875t)+.4(1-x)>
 (1-Q_0)V H+Q_0 S(0) E+.875 L D_0(0), \tag{8}
$$
with the following upper bounds. These follow by multiplication in (2),(6),(7) with the preceding estimates, using $Y_0\le7/64$ and $t\le.143$.

| Case | $H$ | $E$ |
|---|---|---|
| 1 | $.2612-.7Y_0-.43t$ | $(9/32)(1.7925+Y_0)+.088+.44t$ |
| 2 | $.241-.6Y_0-.48t$ | $.668+.18t$ |

The right side increases in $y$. Transfer from $1-Q_0$ to $Q_0$ helps since $S(0)E>VH$. The term $(1-Q_0)V H_y$ exceeds $.53\cdot.075$. The two possible negative terms total at most
$$
 .231\cdot(9/256)+.875\cdot.1\cdot.737/(4\cdot.75^2)<.037 .
$$
Set $y=1$. At fixed $x$ the expression has the form $a+bd+c/d$ with $c>0$. At fixed $d$ it is convex in $x$ since each product has positive affine factors with like-signed slopes. At fixed $x,d$ it is affine in $t$. Thus it suffices to check $x,d=.75,1$ and $t=0,.143$. All 16 margins exceed $.0014$ by substitution.

This proves (1) on each smooth piece. All compared voting values are continuous and piecewise rational, so integration covers copying thresholds. The substitution improves the order strictly. Sort the last pair and re-sort the opening after each replacement. The opening rank sum increases on replacement and ends at $345$, proving the theorem.

[check.py](check.py) checks the scalar endpoint inequalities by rational arithmetic and tests 16 strict profiles against all 5,040 orders independently. Neither a domain subdivision nor the sampled comparisons enter the proof.
