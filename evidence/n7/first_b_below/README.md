# First–sixth exchange when the fifth voter can dissent at a tie

**Theorem.** Use units \(p=a_6\), \(t=p^2\) and \(7/4\le C=a_7/p\le2\). Suppose
\[
 0<a<b<c<y<1,\qquad 0<x<c,\qquad
 b>k_*:=K(-K(K(-x/2,y),1),C).
\]
Either of the following conditions suffices.

1. \(x<b\).
2. \(b\le x\) and \(b/c\ge17/20\).

In both cases
\[
 \rho(c,y,1,C,b,x,a)>\rho(x,y,1,C,b,c,a)
\]
with the displayed abilities multiplied by \(p\). The proof uses computer-assisted inequalities. The comparison allows \(a>x\) in case 1.

For an informative vote of ability \(d\) at signed prior \(v\), put
\[
 D(v,d)=2+tv(d-v),\qquad K(v,d)=(d+v)/D(v,d),\qquad
 P(v,d)=(d+v)D(v,d)/(4d).
\]
At equality and beyond the voter copies, with unchanged magnitude. A gain in normalized correctness at magnitude \(v\ge0\) is \(G(d,v)=(d-v)_+^2/(4d)\).

The hypothesis \(b>k_*\) applies in **both cases**. Indeed \(k_*\) is the smallest magnitude at a 2–2 tie after four votes in the old order. If \(C\) dissents, reaching a tie requires a split after two, then vote three leaves greatest magnitude on confirmation. If \(C\) confirms, the magnitude is at least \(C/2\ge k_*\). The split magnitude is at most \(y/2\), hence \(k_*\ge(C-3/4)/2\ge1/2\). If \(b\le k_*\), the [suffix comparison](../suffix/README.md) instead allows the suffix \(c,b,a\) without losing value.

## 1. Pairing histories on both signs at vote four

Put \(\delta=c-x,\ X=x/c,\ \beta=b/c,\ T=tc^2\). Use subscript 1 for the new opening and write \(\Delta H=(H_1-H)/\delta\). By the [gain identity](../opening/README.md), the score \(4C[(\rho-1/2)/p-C/4]\) equals the expected squared normalized magnitude just before \(C\) plus the weighted gains on votes five through seven. Along the increasing openings with first ability in \([x,c]\), the [moment derivative](../sixend/README.md) with respect to its square is at least \((3-t)^2/64\). The argument holds for \(t\le1/3\), using twice the one-observation slope bound \((3-t)/4\), and the first squared magnitude is one quarter of the first squared ability. Thus the moment increase divided by \(c\delta\) is at least
\[
 B=(1+X)(3-t)^2/64.
\]
We bound all subsequent losses in the same units by extending the [secant argument](../first_b/high.md) to both signs at \(C\).

Use confirmation or dissent signs \(I,j,e\in\{1,-1\}\) at votes two through four. These voters always learn. Write
\[
 v=K(Ix/2,y),\quad u=K(jv,1),\quad
 p_0=P(Ix/2,y)P(jv,1),\quad k=K(eu,C),\quad
 W=(C+eu)D(eu,C)/4 .
\]
Use \(p_1\) for the new probability through vote three. Here \(W=CP(eu,C)=kD(eu,C)^2/4\). Skip \(I=j=e=1\), which settles the election. In every other case the sign at vote six allowing vote seven is \(i=-eI\).

| Sign at \(C\) | Vote two | Vote three | Tally | Retained signs \(l\) at vote five | \(i\) |
|---|---|---|---|---|---|
| \(-\) | \(+\) | either | 3–1 | \(j\) | \(+\) |
| \(-\) | \(-\) | either | 2–2 | either | \(-\) |
| \(+\) | \(+\) | \(-\) | 2–2 | either | \(-\) |
| \(+\) | \(-\) | either | 3–1 | \(-\) | \(+\) |

At 3–1 the trailer must receive every remaining vote. From a tie the fifth ballot favors the new leader, so vote six must dissent. All signs are relative to the current favorite. At \(k\ge c\), every old gain after vote four vanishes, so zero bounds their combined loss from above.

## 2. Direct fifth loss and retained weights

Compute the \(\Delta\)'s above by the product rule for differences and the following secants of \(K,P\) in the signed prior between \(v,w\), respectively,
\[
 A(v,w;d)=\frac{2-t[d^2-d(v+w)-vw]}{D(v,d)D(w,d)},\qquad
 E(v,w;d)=\frac{2+t(d^2-v^2-vw-w^2)}{4d}.
\]
In particular
\[
 F=\frac{p_0W-p_1W_1}{\delta}
 =-W\Delta p_0-\frac{e p_1\Delta u}{4}[2+t(C^2-u^2-uu_1-u_1^2)] .
\]
Let \(q=\min(k,b)\) and let \(\theta\) be the secant slope of this clipping function between \(k,k_1\). It equals
\[
 \min\{1,(b-\min(k,k_1))_+/(|\Delta k|\delta)\}
\]
for unequal inputs. Equal inputs allow any value in \([0,1]\) since \(\Delta k=0\). Set \(d=(b-k)_+\), \(d_1=(b-k_1)_+\). As \(d-d_1=\delta\theta\Delta k\), the exact fifth loss on these signs equals
\[
 L_5=[F d^2+p_1 W_1\Delta k\,\theta(d+d_1)]/(bc).
\]
Its sign is retained. At uncertain \(k\ge c\) include zero as an alternative upper bound.

For each retained sign \(l\), put
\[
 J=P(lq,b),\quad r=K(lq,b)+\mathbf1_{l=1}(k-q),\qquad
 s=r_1,\quad \gamma=(s-r)/\delta .
\]
The formulas extend to \(q=b\) with zero dissent probability and actual confirmation magnitude \(k\). Thus
\[
 \gamma=\Delta k[l\theta A(lq,lq_1;b)+\mathbf1_{l=1}(1-\theta)],\qquad
 \Delta J=l\theta\,\Delta k\,E(lq,lq_1;b).
\]
Use normalized weights
\[
 m=p_0WJ/c,\qquad n=p_1W_1J_1/c,\qquad
 f=FJ-p_1W_1\Delta J,\qquad n=m-(1-X)f.
\]
For \(l=-1,\ k\ge b\) the old branch is absent. When \(r\ge c\), both old remaining gains vanish. In either case zero bounds the remaining loss above.

## 3. Comparing the final pair

Write \(z=r/c,\ w=\min(1,s/x)\). The sixth loss equals
\[
 [m(1-z)^2-nX(1-w)^2]/(1-X).
\]
Dropping the new gain gives one bound. Alternatively substitute \(n=m-(1-X)f\), expand and use \((xw-r)/\delta\le\gamma\). Hence an upper bound is
\[
 L_6=\min\left\{\frac{m(1-z)^2}{1-X},
  m[1-zw+\gamma(2-z-w)]+fX(1-w)^2\right\}.
\]

On the retained sign at vote six put
\[
 P_6=P(ir,c),\qquad h=K(ir,c),\qquad Q=P(ixw,x).
\]
Let \(g=K(ixw,x)\), using \(g=s\) on a new copy with \(i=1\). We claim \(h\ge g\) whenever \(nQ>0\).

**Copying.** With \(i=-1\) a new copy gives \(Q=0\). With \(i=1\) and \(e=-1\) one has \(I=1,\ l=j\), so \(s\le r\) by the sign of \(\Delta k\) and the monotonic fifth update in that direction. Thus \(g=s\le r\le h\). With \(i=1\) and \(e=1\) one has \(l=-1\). Here \(s\le b/2\le c/2\le h\), even if \(\gamma>0\).

**Informative new vote.** For weak abilities \(d\le1\), \(0\le K_v(v,d)\le7/8\). Indeed \(D\ge4/3\) and
\[
 K_v=1/2+[t(3v^2-d^2)-t^2v^2(d-v)^2/2]/D^2 .
\]
For \(d=C\) both signs give the sharper upper bound \(1/2\), since \(u\le7/8\) and \(3u^2<C^2\). Nonnegativity follows from \(td^2\le1\). The fifth update including copying is 1-Lipschitz, so \(|\gamma|\le(7/8)^2/4\). Interpolate between \((is,x)\) and \((ir,c)\) in the informative domain. Since \(K_d=2(1-tv^2)/D^2\),
\[
 (h-g)/\delta\ge R_0=\frac{2(1-T)}{(2+T/4)^2}-\frac78|\gamma|>0.
\]
In case 2 the verifier replaces \(7/8\) multiplying \(|\gamma|\) by \(3/4\). Indeed \(K_v\le 1/D\le3/4\) at negative inputs, while \(D\ge2\) gives \(K_v\le(1+t)/2\) at positive ones. For greater precision take \(R\) to be the larger of the applicable bound and the exact secant below, where \(U=Xw=z+(1-X)\gamma\) and \(D_\lambda(v,d)=2+\lambda v(d-v)\).
\[
 \frac{h-g}{\delta}=
 \frac{2(1-i\gamma)+T[i\gamma(X-zU)-(z+\gamma)(z+U)]}
 {D_T(iz,1)D_{TX^2}(iw,1)} .
\]
This follows by substituting \(U\) in the difference of the two fractions. For a possible new copy with \(i=1\) take \(R=0\). With \(i=-1\) a new copy makes the entire term containing \(R\) vanish.

**Seventh loss.** When positive, the loss is increasing in the last ability \(a\). Indeed it requires \(a>h\) and before normalization is proportional to
\[
 G(a,h)\left[mP_6-nQ\left(\frac{a-g}{a-h}\right)^2\right],
\]
whose factors then increase weakly by \(h\ge g\) when the second weight is positive. Raise \(a\) to \(b\). With \(H=(\beta-h/c)_+\) and \(L=c(P_6-Q)/\delta\), an upper bound is
\[
 L_7=\min\left\{\frac{mP_6 H^2}{\beta(1-X)},
 \frac{[(mL+fQ)H^2-nQR(2H+(1-X)R)]_+}{\beta}\right\}.
\]
The first term drops the new gain. The second uses \((b-g)/c\ge H+(1-X)R\) for \(h<b,\ nQ>0\) and expands the square. For \(h\ge b\) the old gain is zero. Evaluate \(L\) by substituting \(\eta=(xw-r)/\delta\) into
\[
 L=\frac{i}{4}\{Tw[1+X+\eta(z+Xw)]-(w+\eta)[2+T(1-z^2)]\}.
\]
For \(i=-1\) the expression increases with \(\eta\), so substitute \(\gamma\) as an upper bound. For \(i=1\) these agree on the active branch, and copying gives \(L\le0\). Include zero as an alternative upper bound in the latter case.

## 4. Certificate and diagnostics

The [first verifier](bca.cpp) and [high-ratio verifier](high.cpp) check
\[
 \sum_{I,j,e} L_5+\sum_{I,j,e,l}[L_6+L_7]_+<B
\]
on the retained branches. In case 2 an alternative sufficient test uses the [through-five tangent bound](../first_d_below/README.md#through-vote-five). In that argument the fifth ability ranges independently in \([7/16,1]\) and the opening ability increases within \((0,y]\). Thus it applies with \(b\) fifth and \(x\) increasing to \(c\), without any comparison of \(b\) with \(c\). Write \(V=K(x/2,y)\), \(q_1=P(c/2,y)\), \(k_s=2[K(c/2,y)-V]/\delta\) and \(\mathcal B(v)=H(v)+tv^2/10\), with \(H\) the conditional scaled fifth-vote gain from that proof. The alternative test requires the sum of positive parts for votes six and seven alone to be strictly less than
\[
 (1+X)(3-t)(3-1.4t)/64+
 \min\{(1+X)/(8y),q_1k_s/(2c)\}\mathcal B'(V).
\]
Use the convexity certificate of the linked proof and differentiate its active formula for \(H\), taking zero at a copying join. The tangent bonus is nonnegative. Confirmation by \(C\) after confirmation by the unit voter leaves magnitude at least one by the same proof, so this branch can be omitted. Either sufficient test proves strict improvement.

* Use closed boxes in \((X,y,\beta,c,t,C)\) with \(y,c\in[1/2,1]\), \(0\le t\le16/49\), \(7/4\le C\le2\). Case 1 has \(0\le X\le\beta\le1,\ \beta\ge1/2\). Case 2 has \(17/20\le\beta\le X\le1\). Intersect with \(c\le y,\ tC^2\le1,\ \beta c>k_*\) using outer bounds. In particular \(b,c>1/2\) throughout the strict domain.
* Arithmetic rounds outward to multiples of \(2^{-24}\) with signed overflow traps. Use the [monotone posterior endpoints](../dmove/README.md), moving the prior at actual ability and scale before changing the other parameters. Use exact product secants for the weight differences. All relevant \(C\)-posterior secants lie in \([0,1/2]\) by the preceding derivative estimate.
* Intersect \(z\) with the result of the same fifth update using prior \(k/c\), ability \(\beta\), parameter \(T\). Intersect \(w\) with \(\min(1,[z+(1-X)\gamma]_+/X)\). Allow upper endpoint 1 at a vanishing denominator in clipped ratios. Use bounds involving \(1/(1-X)\) only if the box has upper endpoint below 1. At uncertain branch cuts retain each possible alternative, including zero for a missing old contribution.
* If the strict inequality is unresolved, bisect a widest weighted coordinate with weights \(4,3,5,6,9,3\) in that order, retaining the shared midpoint. Unresolved boxes at the search limits fail. Run **sh n7/first_b_below/run.sh** from the repository root for the leaf counts and depths.

The separate [diagnostics](check.py) compare 220 exact exchanges by stopped-tree gains and direct joint likelihoods, with 12 exact fifth-vote threshold equalities and 36 tests at \(b/c=17/20\) in case 2. They include new and old copies after confirmation by \(C\), crossings of the threshold between orders and a fifth vote learning on a 3–1 tally after confirmation by \(C\).
