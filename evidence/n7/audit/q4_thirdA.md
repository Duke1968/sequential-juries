# Strongest third with four weak voters

**Verdict.** The [fixed-prefix cut](../q4thirda/README.md) and [changed-prefix cut](../q4thirddirect/README.md) together exclude every informative $acb$ from the maximum for the stated prefixes. No new defect found. The second cut compares different prefixes and is essential.

## Applicability and coverage

Normalize by $M=a_7$, $T=M^2$. For exactly four abilities at most $M/2$, including equality, [sixty](../sixty/README.md) uses seven_thirdlow, q4third and q4thirdinc to restrict a strongest-third optimum to $x,y,1,w$ with $x\le1/2<y,w$. Thus the three remaining abilities satisfy $0<a<b<c\le1/2$. Last-pair sorting leaves $A=acb,B=bca,E=cba$ for the maximum. If $a$ always copies on live histories, descending dominates by the [suffix comparison](../suffix/README.md). If $a$ ever informs, optimality of $A$ requires $15b<7a+8c$ and at least one tied input below $a$ by [suffix_all](suffix_all.md). The spacing equality belongs to the strict exclusion. For the changed-prefix calculation the [position theorem](third_cut.md) further requires $\max(y,w)>2/3$ since $a_6/M=\max(y,w)$.

| $w$ | $y-w\le1/32$ | $y-w\ge1/32$ |
|---|---|---|
| $(1/2,27/32)$ | changed | changed |
| $27/32$ | both | changed |
| $(27/32,7/8)$ | fixed | changed |
| $7/8$ | fixed | both |
| $(7/8,1)$ | fixed | fixed |

At $y-w=1/32$ take the union of both columns. Each shared endpoint is covered. The eight prefixes $i465,i564$ with $0\le i\le3$ retain two representatives each. This gives 16 scores in the first row of sixty. A weak equality from a copying $A$ or a reversed last pair still requires the earlier equality test. The argument gives no general fixed-prefix optimum with only two representatives outside the first cut.

Use $D_h(v)=2+Tv(h-v)$, $K_h(v)=(h+v)/D_h(v)$, $P_h(v)=(h+v)D_h(v)/(4h)$ on active inputs. At $|v|=h$ a dissent has zero probability. On the exact profile $(1,2,3,4,10,12,14)/28$, the independent conditional likelihood recurrence confirms all seven voters informative in 3564021, superiority to every other completion of 3564 by more than $34/10^9$, and a loss to 3456210 by more than $3/1000$. Here $w=5/7$, so this is in the changed-prefix regime.

## Fixed prefix

Reflect the first vote to plus. Write $v=K_y(x/2),m=K_y(-x/2),u=K_1(v),s=K_1(m),d=K_1(-m)$. We have $v\le5/8,m\le1/2,u\le13/16,s\le3/4$ and $v>m>0,\ u>s>d$. All first four votes are active because $w\ge27/32>13/16$. Given signed margin $n$ toward the favorite, sign $i$ of the next vote gives margin $1+in$. The sole live trailer-favored 3–1 is $+++-$ with magnitude $K_w(-u)$. The two opening-split ties are $+--+,+-+-$ with magnitudes $K_w(-s),K_w(-d)$. Divide these magnitudes by $c$ and call them $h<r<R$. Their probabilities are the three products in q4thirda lines 20–29, with reflection absorbed.

The remaining tie $++--$ has input $K_w(z)$ with $z=K_1(-v)\ge(3/8)/(2-65T/64)$. Hence $z(2-27T/32)\ge5/16$, which suffices for $K_{27/32}(z)\ge1/2$. Thus **all** suffix voters copy on this tie, independently of the historical gap concerning $++--$ in q4suffix. We use only the local algebra of q4suffix/bounds and copy, with separate certificates below.

Let $t=Tc^2\le1/4$. On the higher band evaluate dissent at $w=7/8$, $u=13/16,s=3/4$, using $c\le1/2,T\ge4t$. This yields numerator bounds $1/16,1/8$ with denominator factors $1-351t/128,1-624t/256$. On the lower band use $s\le1/2+(w+1/32)/4$ and $u\le1/2+(w+1/32)/4+1/16$. Each substituted dissent increases with $w$ since its numerator increases and denominator decreases. At $w=27/32$ the upper magnitudes $25/32,23/32$ give the common relaxed bounds
$$
 h\ge(1/16)/(1-325t/128),\qquad
 r\ge(1/8)/(1-575t/256).
$$
The second also holds for $R$. The bounds on $h$ for a weak opener do not hold automatically for the [three-weak application](../v3third/mass.md). There the additional trailer and mass certificates remain necessary.

### Why the conditional tests suffice

In suffix units denote the two smaller abilities again by $a,b$, so $a<b<1$. For conditional value in the same units put $U=(V(B)-V(A))/(b-a)$, $W=(V(E)-V(A))/(1-a)$ and $\lambda_l=[6(1-a)/(5(a-l))-1]_+$. If $r\ge a$, the first voter of $A$ copies at every tie and $E$ dominates strictly whenever $a$ informs anywhere. Otherwise $h<r<a$ and $\lambda_h\le\lambda_r$. Use the **same** $S=U+\lambda_r W$ before voting.

The codes for the two step functions $F(h)=(1-h)C(h),G(l)=(1-l)D(l)$ agree with [bounds.md](../q4thirda/bounds.md). For $h$ the [trailer secant](half_open.md) gives $S>F(h)$ since $W\ge0$. In trailer coordinates $u=(a-h)/(1-h),v=(b-h)/(1-h)$ the spacing inequality becomes $15v\le7u+8$. For each informative tie $l$ the tie test gives $U+\lambda_lW+G(l)>\max(G(l)/2,L(l))$. Independently $U>0$ by suffix_all. If $R<a$, interpolate between coefficients zero and $\lambda_R$ to get $S(R)>-G(R)/2$. If $R\ge a$, the copying calculation below gives $S(R)\ge-L(r)$ and $S(R)\ge-(1-R)_+/8$. The first $p_r$ units of probability at $R$ thus cost at most $\max(G(r)/2,L(r))$ per unit. Any excess costs at most $(1-R)_+/8$ since $D\le1/4$. The mass test
$$
 p_hF(h)\ge p_rG(r)+(p_R-p_r)_+(1-R)_+/8
$$
now forces positive total weighted difference. Other live 3–1 histories have $U,W\ge0$ by leader and suffix dominance. Thus one fixed alternative strictly wins.

### Source review of q4thirda/verify.cpp

* **Mass, lines 3–57.** In units $M$, magnitudes increase in signed prior and ability, and decrease in $T$ on confirmation, increase on dissent. Probabilities increase in signed prior, decrease in ability and increase in $T$ on confirmation, with the last two directions reversed on dissent. These follow by differentiation with fixed sign through all active endpoints. For $l=r$, discard $2K_w(-s)>l$ since $c\le1/2$. Put $k=h/r<1,j=R/r>1$. After division by $1-l$, the ratios $(1-kl)/(1-l)$ and $(1-jl)_+/(1-l)$ respectively increase and decrease in $l$. Both may use $l_{\rm lo}<1$ with adverse endpoints of $k,j$. The nonincreasing steps use the upper $kl$ and lower $l$. If $k_{\rm hi}=1$, strict $h<r$ permits the left limit at $l_{\rm hi}$, implemented by subtracting one grid unit for the height lookup. This does not assume an actual gap of one grid unit. The mass test requires only nonnegative lower margin.
* **Trailer and informative ties, lines 60–132.** Trailer uses the same two-endpoint rational secant and conditional correction as [half_open](half_open.md), with its own heights. At a tie $r<a$ use $k=(a-r)/(1-r)$, $v=(b-a)/(1-a)$, $w_*=[6(1-k)/5-k]_+=k\lambda_r$. Relative to the unit voter alone, $d,1,e$ adds the posterior variance divided by four, $F_d=(d^2-r^2)(1-tr^2)^2/[4D_d(r)D_d(-r)]$, plus the expectation over the first posterior $j$ of $N_e(j)=P_1(-j)g(e,K_1(-j))$. Here the scale in $P,K,D$ is $t$. The checker verifies $[F],[P_d(-r)],[K_d(\pm r)]$ and the canceled formula for $N_e$. The code combines both signs with the new dissent mass and the secant of that mass times the old branch difference. The test at $w_*=0$ needs only $U+G$. The guard $t>7/16$ cannot occur. If $w_*>0$ is possible the code subdivides until $k_{\rm hi}<1$.
* **Descending comparison.** Write the gain of $A$ as $N_b(r)+(a-r)X$ using the secant $(K_a(r)-r)/(a-r)=(1-tr^2)/D_a(r)$. This X is loss in the code. Descending earns $N_b(r)$ plus nonnegative terms from the final dissent after either sign and the first confirmation path's immediate second gain. The first test drops these terms, giving $W\ge-kX/(1-k)$, so after multiplying by $k$ one can cancel actual $k>0$. The second adds both dropped terms via gain and extra divided by $1-a$, using positive parts so a copied second vote contributes zero. If $a_{\rm hi}>7/8$ use the direct descending secant only when $a_{\rm lo}\ge1/2$. Then $K_1(-r)\le1/2\le a<b$, so the possible second copy is exclusively after confirmation. No extension to negative dissent mass is needed.

* **Copying cost, lines 80–93.** If $R\ge1$ all copy. For $a\le R<1$ put $s=K_1(-R)$ and $q=P_1(-R)$ in suffix units. The [copy comparison](../q4suffix/copy.md) bounds $V(B)-V(A)$ below by $-q[g(b,s)-g(a,s)]$ where $g(d,v)=(d-v)_+^2/(4d)$. Indeed forcing $b$ to copy can only lower the value of $B$. After the first vote the relevant function is $(1+v^2)/4+P_1(-v)g(a,K_1(-v))$. For $g(a,s)=\max_{0\le z\le1}(az(2-z)/4-zs/2)$ each resulting support has second derivative at least $1/2-z/4$ by $P_1(-v)K_1(-v)=(1-v)^2/4$, and derivative at least $v/2-3a/16$ on $v\ge a$. Apply Jensen at mean magnitude at least $R$. In $E$, conditioning on unit dissent gives $V(E)-V(A)\ge q P_b(-s)g(a,K_b(-s))$ for $s<b$, with zero lower bound otherwise. The derivative in ability gives $[g(b,s)-g(a,s)]/(b-a)\le(1-(s/b)^2)/4$ when $s<b$. This already gives $S(R)\ge-(1-R)/8$.
* **Refinement.** The source doubles the original six bins. Take the largest $j=0,\ldots,11$ with $s\ge s_j=j(1-a)/24$. Then $q\le\min(s,(1-a)/2)\le(j+1)(1-a)/24$, including the final bin. Let $e=\max(1/2,1-2tab)$ and $f_j=(2a-b+e s_j)_+$. Since $tb^2\le1/4$, $aD_b(-s)-b+s\ge 2a-b+es_j$. Thus for $u=s/b<1$ the additional gain after unit dissent is at least $(1-u)f_j^2/(32a)$. With $p_j=\min(1,\lambda_r f_j^2/(16a(1-a)))$, the loss is bounded by $q(1-u)(1+u-2p_j)/4$. Its quadratic factor attains the constrained maximum at $l_j=\max(p_j,\min(1,s_j/b))$. Therefore
$$
 L(r)=\frac{1-a}{96}\max_j (j+1)(1-l_j)(1+l_j-2p_j).
$$
This proves the code's choice with $k\lambda_r$ in the numerator and $k$ in the denominator. The maximum decreases in both $p_j$ and the lower constraint on $u$, justifying replacement of both inputs by their lower endpoints before forming $l_j$. Actual $k>0,a<1$, so denominator zeros in enclosing boxes are harmless under the clamped ratio rules.

**Arithmetic and coverage.** [suffix_ordered](../suffix_ordered/verify.cpp) lines 7–61 use signed integers at scale $2^{24}$. Truncating division minus the negative-remainder indicator gives floor, negation gives ceiling. Mixed-sign products use extremal corners, ordinary division checks positive denominators, and clamped nonnegative ratios branch before any division by zero. Secants obey the two-endpoint product and quotient identities. For the positive-part square the secant multiplier lies between zero and the sum of positive parts, equalling that sum on nonnegative inputs. The $1/32$ slabs start at index 4 for mass and ties or 2 for trailers and end at index 31. Each step is covered on its right by the next slab. The upper bounds on $t$ in lines 133–145 invert the two lower bounds on $h,r$ above. Both mass panels split with weights $(3,3,7,1,4)$, trailers with $(4,3,2,6)$ and ties with $(7,7,4,1)$. The children include the midpoint in common.

## Changed prefix

Return to $M$ units, $t=M^2$, $q=x/2$. Compare $A=(x,y,1,w,a,c,b)$ with $E'=(x,s,h,1,c,b,a)$ where $s=\min(y,w)$ and $h=\max(y,w)$. The first three voters of each are active. For $A$ set $m=K_y(-q)$, $u=K_1(m)$, $v=K_1(-m)\le1/2<w$. After an opening split, a tie follows dissent from $u$ or $v$. A tie after agreement requires confirmation by $w$, giving at least $w/2$. Hence the least positive-mass tied magnitude is
$$
 r=\begin{cases}
 K_w(-u) & w>u,\\
 K_w(-v) & w\le u .
 \end{cases}
$$
At $w=u$ the first dissent disappears. Optimal informative $A$ requires $a>r$. The contractor in [q4thirddirect](../q4thirddirect/verify.cpp) lines 95–111 uses $K_w(-v)$ only when the entire box satisfies $w\le u$. Otherwise the $K_w(-u)$ lower bound vanishes on a straddling box.

The initial domains in lines 134–145 are $x,a,b,c\in[0,1/2]$, $y\in[1/2,1]$, $t\in[0,1]$. The $w$ charts are $[1/2,3/4]$, $[3/4,27/32]$, $[27/32,7/8]$ with $y-w\ge1/32$ on the last. The contractor weakens each strict condition. In particular $2/3$ is rounded down both for testing the upper endpoint of one coordinate and for raising the other lower endpoint. The upper bound on $b$ rounds up. The code stores $b$ in variable $d$.

### Through four votes

In score units $(\rho-1/2)/M$ the expected squared magnitude after an active $d$ with squared input $V$ satisfies
$$
 H_d(V)=V+\frac{(d^2-V)(1-tV)^2}{(2-tV)^2-t^2d^2V}
 =\frac{3V+d^2-t I_d(V)}4,\quad
 I_d(V)=V(d^2-V)\left(1-\frac{t(d^2-V)}{4-tVk}\right),\quad k=\frac{t(d^2-V)}{1-tV}.
$$
This follows by averaging the two posterior squares. $0\le k\le1$, so lines 14–31 substitute 1 for the lower and 0 for the upper bound on $I_d$. The enclosing formula needs no division by $1-tV$. For $V_i=K_i(\pm q)^2$ weighted by $P_i(\pm q)$ the expected square after $(x,i,j)$ is
$$
 \Psi(i,j)=\frac{4j^2+3i^2+9q^2}{16}-\frac t4 C(i,j),\qquad
 C(i,j)=3I_i(q^2)/4+\mathbb E I_j(V_i).
$$
Let $Z$ denote magnitude after $(x,y,1)$ and $B=\mathbb E(Z-w)_+^2$. Only confirmation by voter 1 contributes to $B$ since dissent gives at most $1/2$. Subtract $A_4=(w^2+\Psi(y,1)-B)/(4w)$ from $E'_4=(1+\Psi(s,h))/4$. The cancellation in lines 32–46 is
$$
 64w(E'_4-A_4)=(1-w)(12w-4-4w^2-9q^2)-3(1-w)y^2+w(y^2-w^2)_+
 +4t[C(y,1)-wC(s,h)]+16B.
$$
The first product is concave in $w$ (second derivative $24w-32$), decreases in $q$ and has second factor at least $7/16$. The next two terms together increase in $w$. At its lower endpoint minimize in $y$ by using its upper endpoint if $w\le3/4$, otherwise the projection of $w$ onto the $y$ interval. Signed floor with adverse endpoint for multiplication by $t$ and then division by $w$ gives the lower bound.

If $y_{\rm lo}\ge w_{\rm hi}$, lines 73–85 additionally prepend $w$ before $y$ in $(x,y,1)$. The [moment formula](../moment/README.md) yields $H_y''\ge9t/32$ because $k^3+16-8k+4tV(1-k)\ge9$ and $(4-ktV)^3\le64$. The slope $H_y'(0)=(12-4ty^2+t^2y^4)/16$ decreases in $ty^2$. Jensen, $H_w(q^2)-q^2\ge L=(w^2-q^2)(1-tq^2)/4$ and integration give the extra lower bound
$$
 E'_4-A_4\ge L[H_y'(0)+9t(2q^2+L)/64]/4-\mathbb E g(w,Z).
$$

### Live tails and arithmetic

The fourth vote ends the election only on unanimity. For signed leads $2,-2,0$ the fifth must respectively dissent, confirm or take either sign to continue. To reach seven the sixth must confirm for the first two cases or dissent for the third. These rules follow from $m\mapsto1+im$ and stopping when votes cast plus absolute lead reach eight. Lines 47–72 implement precisely these cases, accumulating each live gain $g(d,v)$ with path probability. The old upper bound may be intersected with the unstopped continuation by [convexity](half_open.md). The new lower bound uses stopped recursion. Lines 86–94 may skip the new tail if the base already exceeds the old upper bound, since all gains are nonnegative.

The arithmetic comes from seven_deep, six_positions/bounds and early_two at scale $2^{26}$. Nonnegative products and divisions round down or up as required. Signed operations use floorq and ceilq. Posterior magnitudes and probabilities use adverse endpoints, reversing denominator bounds for dissent and using exact copy probability 1 at and above threshold. A vanished dissent needs no posterior at $t=v=w=1$. Mixtures optimize over the probability interval using the rounded values of both branches. The traversal weights $(3,5,6,4,3,2,1)$ affect efficiency only. Both programs bisect closed intervals, check for unsplittable intervals, abort on depth or node exhaustion and ran with signed-overflow trapping.

## Reproduction

Run `.venv/bin/python3 -B n7/audit/q4_thirdA.py tmp/n7/independent_audit`. The [independent checks](q4_thirdA.py) cover identities, ranks, the obstruction, 36 exact fixed-prefix likelihood examples and 42 newly compiled direct probes including $w=u$ and its two sides, $a=r$, $w=27/32,7/8$ and $y-w=1/32$. These probes check implementation, while the complete interval evidence comes from full01. The checker verifies the baseline ZIP digest, sixteen source comparisons and the replay records.

| Panel | Visits | Accepted leaves | Max depth |
|---|---:|---:|---:|
| Lower-band mass | 5,644,820 | 2,822,424 | 47 |
| Upper-band mass | 2,139,274 | 1,069,651 | 38 |
| Trailer | 505,550 | 251,676 | 29 |
| Tie | 62,669,404 | 31,334,716 | 31 |
| Direct 0 | 8,628,534 | 4,311,561 | 45 |
| Direct 1 | 20,669,641 | 10,334,457 | 37 |
| Direct 2 | 2,606,173 | 1,302,926 | 28 |

These cuts still depend on the listed interval traversals, earlier rank and suffix reductions and moment inequalities. They do not by themselves establish the global eight-order theorem.
