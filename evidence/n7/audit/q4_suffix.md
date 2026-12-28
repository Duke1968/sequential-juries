# The fourth-voter suffix and the omitted agreement tie

**Finding.** The old inference $J\ge b\implies U(J)=0$ is false. The current arguments treat that loss explicitly. No new analytical or implementation defect found in the four drivers below. Their full traversals are separate evidence obligations.

## Scope and dependency order

1. Use the [suffix sorting and spacing results](suffix_all.md), one-step posterior identity and [path masses](half_open.md). No position theorem or conclusion about eight orders is needed. The path mass inequalities use the two prefix-only polynomials in [suffix_half/odds.py](../suffix_half/odds.py). Its $J\ge1$, $R\ge1/2$ and $r+R\ge1$ need the **stronger** condition $2c_0\le M$ and are not used here.
2. Shared [trailer and tie algebra](../q4suffix/bounds.md), [copy bound](../q4suffix/copy.md) and the following history geometry give two proofs. The restricted [q4suffix theorem](../q4suffix/README.md) uses coefficient $6/5$ and [t4leader](../t4leader/README.md) in the exceptional case. The unrestricted [q4credit theorem](../q4credit/README.md) uses $5/4$ and its own [joint bound](../q4credit/joint.md). Their reciprocal links concern notation or later strengthening. The second proof never assumes the conclusion of the first.
3. The first proof supports the four-weak reductions in [sixty](../sixty/README.md). For sole high voter two, [t4y](../t4y/README.md) handles the remaining $J<c_0,\ r<a_0$ in **physical** units by changing prefix. The restricted theorem alone does not cover that case. The second proof supplies $2b_0\le M$ including equality in [positions/final_three](../positions/final_three.md). The other two branches need separate extended bounds. The active algebra in t4leader extends to larger $a,b$ but its interval domain does not. [strong_suffix](../strong_suffix/README.md) has its own active certificate.

Normalize by $c_0$, with $a=a_0/c_0<b=b_0/c_0<1,\ t=c_0^2,\ \kappa=M/c_0,\ T=M^2=t\kappa^2$. Thus $2b\le\kappa,\ tb^2\le1/4$. Fix the prefix ending in $M$. Compare $A=a1b,\ B=b1a,\ E=1ba$ by $U=(V(B)-V(A))/(b-a)$ and $W=(V(E)-V(A))/(1-a)$ with $V$ conditional correctness divided by $c_0$. These differences are invariant under simultaneous changes of units. The support formulas for ability $d$ in current units use $D_d(x)=2+tx(d-x)$, $K_d(x)=(d+x)/D_d(x)$ and $P_d(x)=(d+x)D_d(x)/(4d)$ on active inputs, with the corresponding scale in other units. At threshold the opposite sign has zero probability.

Reflect the opener to plus. $h,r,R,J$ label $+++-,+--+,+-+-,++--$ respectively. Only $h$ favors the trailer among live 3–1 histories. On opening agreement or split the magnitudes in $M$ units are bounded by $3/4$ and $1/2$ even if the second voter copies. Third-voter confirmations preserve order including the copy extension. Their upper bounds are $7/8,3/4$. Third dissent leaves at most $1/2$. The strongest is active. Thus $h\le r\le R$ on present histories and
$$
 h\ge\frac{\kappa/16}{1-105T/128}\ge\frac{1/16}{1-105t/128},\qquad
 r,R\ge\frac{\kappa/8}{1-21T/32}\ge\frac{1/8}{1-21t/32}.
$$
Opening copying removes both split histories. Copying after a split removes only $R$. If $J$ exists, $J\ge\kappa/2\ge b$. The mass comparison $p_h\ge p_r\ge p_R$ includes vanished paths with zero mass.

## Counterexample and choice of one coefficient

Set $(x,y,z,M,a_0,c_0,b_0)=(15,20,60,80,37,53,39)/100$. The [independent checker](q4_suffix.py) integrates signal likelihoods under both states. At $++--$ it finds positive mass, $r<a<b<J<1,\ U(J)<-7/1000,\ W(J)>0$ and
$$
 U(J)+\left[6(1-a)/(5(a-r))-1\right]_+W(J)<-4/1000 .
$$
Either small voter would copy if first. The unit voter can then dissent and make the last observation valuable. For $Y=K_1(-J)$ and $p=P_1(-J)$, $U(J)=-p[g(b,Y)-g(a,Y)]/(b-a)$ where $g(d,v)=(d-v)_+^2/(4d)$. Thus $U(J)=0$ for $Y\ge b$ or $J\ge1$ (all copy). The witness violates an intermediate bound, with positive corrected paired contribution.

Spacing leaves $15(b-a)<8(1-a)$. If $r$ is absent or $r\ge a$, $a$ copies on every tie. Sorting gives $W\ge0$ everywhere, strictly wherever $a$ observes. In particular the weak inequality suffices when $a$ never observes. Otherwise $h\le r<a$. For $\theta=6/5$ or $5/4$ let $\lambda_l=[\theta(1-a)/(a-l)-1]_+$ and use $S=U+\lambda_r W$ on **every** history. Write $G(l)=(1-l)C(l)$ with the respective nonincreasing heights. Both tables in [verify.cpp lines 3–14](../q4suffix/verify.cpp) match their proofs.

* At an informative split tie $l$ the test gives $U+\lambda_l W+G(l)>\max(G(l)/2,L(l))$. If $R<a$, interpolate using $U(R)>0$ by suffix_all and $0\le\lambda_r\le\lambda_R$, obtaining $S(R)>-G(R)/2$. If $R\ge a$, use $S(R)\ge-L(r)$. In either case $p_rS(r)+p_RS(R)>-p_hG(h)$ by mass and height ordering. This also holds when $R$ is absent.
* At $h$ the trailer gives $S(h)>G(h)$ since $W(h)\ge0,\lambda_r\ge\lambda_h$. Other leader histories have $U,W\ge0$. For absent $J$ or $J\ge1$ this finishes the comparison. In the remaining case the first proof pays for $J$ with the leader history $++-+$ under its extra prefix hypotheses. The second charges the loss to the trailer in the same inequality. In each case $\mathbb E S>0$, so a fixed competitor strictly wins.

## Shared interval tests

[verify.cpp lines 16–86](../q4suffix/verify.cpp) use the [conditional calculations](q4_thirdA.md) with these differences.

* The trailer variables are $u=(a-h)/(1-h),v=(b-h)/(1-h)$. Write the two-confirmation bias mass as $Q(h)+(1-h)^2uR(u)$. The additional last-vote gain is $(1-h)^2G_0(u,v)$. The symbolic checker verifies both the expansion of $Q$ and the argument of the positive square in $G_0$. When $a<K_1(h)$ and $R(u)<0$ throughout the box, the correction $[\theta-u/(1-u)]_+[-R(u)]$ is available by comparison through $1ab$. Omitting it otherwise is safe.
* For informative ties $k=(a-r)/(1-r),v=(b-a)/(1-a),w=k\lambda_r$. The checker verifies the moment difference and both posterior secants, including the dissent probability slope $r[2-t(r^2+ab)]/(4ab)$. The final observation after a unit dissent has gain $N_b(j)=(1-j)[bD_1(-j)-1+j]_+^2/(16bD_1(-j))$. The two evaluations at lines 76–86 first omit both extra nonnegative terms for $E$, then restore them. The positive factors $(b-s)_+$ on both signs prevent extrapolation through a second copy. If $w=0$ throughout, $U$ suffices. Otherwise $k=1$ in the enclosing upper endpoint forces further subdivision. For $a_{\rm hi}>7/8$ use the direct descending secant only when $a_{\rm lo}\ge1/2$. Then $K_1(-r)\le1/2\le a<b$, and after second dissent the last voter faces at most $1/2$. For confirmation, clipping the second-vote slack and its normalized counterpart at zero clips their slopes below by $-(1-K_a(r))/(1-a)$, exactly the growth formula in [suffix_ordered lines 62–96](../suffix_ordered/verify.cpp).
* For copying $R$ use six bins $s_j=j(1-a)/12,\ j=0,\dots,5$ and prefactor $(1-a)/48$ instead of twelve bins and $(1-a)/96$ in [the copy derivation](q4_thirdA.md). The supporting functions there remain convex up to $t=1$. The bound on $aD_b(-s)-b+s$ requires only $tab\le tb^2\le1/4$. The constrained maximum decreases in each of the two inputs collapsed to its lower endpoint. In the final bin $q\le(1-a)/2$ still holds.

Lines 88–132 cover all closed $1/32$ slabs from $2/32$ for trailers or $4/32$ for ties. Upper scale limits invert the magnitude bounds and impose $tb^2\le1/4$ using a clamped ratio. The trailer intersects $u\le v$, the tie uses $v\le8/15$ rounded up. The extra large-$t$, large-$b$ refusal is a request to subdivide. Weights are $(4,3,2,6)$ and $(7,7,4,1)$. Each right-side height at a step is verified by the next slab. [q4credit/tie.cpp](../q4credit/tie.cpp) selects only the alternative heights and coefficient.

## Restricted repair by pairing two histories

Use $M$ units with suffix $a,C,b$ and $a<b\le1/2<C$. Condition on $++-$ of magnitude $d\le1/2$. Fourth dissent gives a leader history of magnitude $k=K_1(-d)$ with probability $p=P_1(-d)$. Confirmation gives $J=K_1(d)$. Only $J<C$ needs a comparison. Since $g$ has ability derivative at most $1/4$, the loss is at most $(1-p)P_C(-J)/4$.

* For $k<a$, let $s_i=K_i(-k),p_i=P_i(-k)$ and $F(s,e)=g(C,s)+P_C(-s)g(e,K_C(-s))$. The gain starting $i,C,e$ is $g(i,k)+p_iF(s_i,e)$. Split $p_bF(s_b,a)-p_aF(s_a,b)$ at $p_aF(s_b,a)$ and $p_aF(s_b,b)$. The first term is at least $(p_b-p_a)g(C,s_b)$. The last-ability loss is bounded by its derivative at $b$. On $[s_a,s_b]$, the gain after dissent is nondecreasing in input and bounded by $b/4$. Therefore $\partial_sF(s,b)\ge -(C-s_a)/(2C)-(2+TC^2)b/(16C)$. The secants for $p_i,s_i$ give exactly the lower bound in [t4leader lines 23–36](../t4leader/verify.cpp). This uses no rank restriction on the opener. The interval test includes $k=a$ by continuity, imposing $a\ge k\ge1/4$.
* For $k\ge a$ the first vote of $A$ settles the election. Now assume $x,y\le1/2<z,\ \max(z,C)\ge8/13$. With $X=x/2$ and the split present, $v+m=4y(1-TX^2)/(4(1-TX^2)-T^2X^2(y^2-X^2))\le120/239<126/250$. Thus $K_z(m)\le\min(5/8,d+63/250)$ since $z\le2d+v$. As $v\le3/8$, $d\ge1/16$ and $C<8/13$ forces $d\ge25/208$. Denote the induced lower bound for $r$ by $r_*$. Only $\Delta=k-r_*>0$ is possible. With $u=C-k>0$ we have $W(k)\ge u^2/[4C(C-a)]$ and $\lambda_r/(C-a)\ge6/(5\Delta)-1/u$. Multiplication by $20C\Delta$ gives exactly the copy test in lines 17–22. Its strict success also certifies the latter lower bound is positive. The equality $k=a$ is covered.

The initial boxes in lines 51–57 and contractions in lines 6–27 preserve both cases. Floored tests for $8/13,25/208$ enlarge the disjunction. $J_{\rm lo}\ge C_{\rm hi}$ discards only all-copy ties. [first_d_below lines 9–51](../first_d_below/verify.cpp) implement monotone active magnitudes and probabilities. The dissent probability decreases in prior magnitude and $T$, increases in ability, and is clamped to $[0,1/2]$. Dissent magnitude increases in $T$ and is at most half the ability. The input intervals are intersected before using these properties. Split weights $(7,2,5,5,5)$ include two constant coordinates on the copying branch.

## General repair by charging the trailer

Use the [joint notation](../q4credit/joint.md), with $V,z,s,q$ in $M$ units the opening agreement magnitude, third ability and its two posterior magnitudes. The tie requires $V<z$, hence $q>0$. Write $H=K_1(-s)$ in these units. Then $h=\kappa H,\ J=\kappa K_1(q)$. Since $J<1$, $\kappa<2$. The posterior formulas imply $s-q\le V$ and $2s-1\le V[1-Ts(1-s)]$ via $V\le s\le K_1(V)$. The second bound alone gives the upper bound on $q$ in [joint.cpp lines 51–63](../q4credit/joint.cpp). The mass ratio is
$$
 \frac{p_J}{p_h}=\frac qs\left(\frac{D_z(-V)}{D_z(V)}\right)^2
 \frac{(1+q)D_1(q)}{(1-s)D_1(-s)} .
$$
The ratio inside the square decreases in $z$. Insert $2s-V\le z$. The resulting $(1-TVs)/(1+TV(s-V))$ decreases in $s,T$ and in $V$ by derivative numerator $-T(2s-2V+TsV^2)$. Both lower estimates on $V$ evaluated for the lower endpoint are at most $s_{\rm lo}$, so the positive part in the denominator is safe.

The joint bound on $W(h)$ uses $E$ directly. On confirmation by 1 the next two votes yield at least $Q(h)+P_1(h)g(b,K_1(h))$ in total gain over the leader. The second term covers the terminal bonus of $A$ by the two-vote probability inequality and $K_1(K_a(h))\ge K_1(h)$. Together with $W(h)\ge0$ this permits the trailer correction even when $a\ge K_1(h)$. Lines 17–45 evaluate two lower bounds for $S_h(h)/(1-h)$ before subtracting credit. In the second use
$$
 v[R]+\max(R(u),\ell R(u))+[G_0],\qquad
 \ell=\min(1,1-5/4+u/(1-u)).
$$
The cap at $5/9$ avoids division at $u=1$ and retains the same capped $\ell$. The checker verifies the expanded numerator of $[R]$. Its only potentially ambiguous coefficient divided by $(1-h)^2$ is at least $2-5th^2+7t^2h^4>0$. Thus clipping below by zero and using $v_{\rm lo}/(h_{\rm hi}+(1-h_{\rm hi})v_{\rm lo})$ for $v/(h+(1-h)v)$ preserves a lower bound. The wide-box early return of $-1$ cannot certify a nonnegative cost.

At $J$ in suffix units $Y=K_1(-J)$, $p=P_1(-J)$. For $Y<b$ the extra gain for $E$ over $A$ is $pP_b(-Y)g(a,K_b(-Y))$. Set $D=D_b(-Y)$,
$$
 P_*=\min(1,\lambda_h(aD-b+Y)_+^2/[8aD(1-a)]),\qquad Z=\min(1,Y/b).
$$
Then $-\min(0,S_h(J))\le p(1-Z)(1+Z-2P_*)_+/4$ by the increasing ability derivative of $g$. For $Y\ge b$ both sides vanish. Lines 83–96 maximize the quadratic using $\max(Z_{\rm lo},P_{*,\rm lo})$. Its maximum decreases in both arguments. Also $(1-J)/(1-h)\le1-v$ by $J\ge b$. The comparison is strict against mass times this loss divided by $1-h$. Raising $\lambda_h$ to $\lambda_r$ preserves both bounds since $W(h),W(J)\ge0$.

Lines 51–112 cover $s\in[0,7/8]$ by 14 closed sixteenths, $q\in[0,1/2],\kappa\in[1,2],T,u,v\in[0,1]$. The full invocation supplies no slab filter. Solving $b=\kappa H+(1-\kappa H)v\le\kappa/2$ gives both contractions
$\kappa\ge v/[1/2-(1-v)H]$ and $v\le\kappa(1/2-H)/(1-h)$. The first increases in $H,v$ and the second is used only for positive lower denominator. The other cuts use $r<a,\ 2b\le\kappa,\ J<1$ and spacing. Weights $(6,2,4,2,5,5)$ affect efficiency only. A box crossing a credit step uses the higher left value.

## Arithmetic and reproducibility

Both integer kernels use signed 64-bit arithmetic at scale $2^{24}$. Truncated division minus the negative remainder indicator gives floor, negation gives ceiling. Mixed-sign multiplication takes all four corners. Division checks a positive lower denominator and chooses the adverse endpoint by sign. For ratios clamped to $[0,1]$ the branches test saturation before dividing by a zero endpoint. Actual denominators are positive in the strict cases. The [secant kernel](../suffix_ordered/verify.cpp) uses $[fg]=[f]g_1+f_0[g]$ and $[f/g]=([f]-(f/g)_0[g])/g_1$. For the positive square the multiplier is bounded by zero and the sum of endpoint positive parts, equal to that sum on nonnegative inputs. All traversals share the midpoint, check unsplittable sides, use explicit failure guards and compile with signed-overflow traps. The rounded interval arithmetic and compiler behavior remain computational dependencies.

After the root and seven-voter gates run `.venv/bin/python3 -B n7/audit/q4_suffix.py tmp/n7/independent_audit q4suffix/obstruction`. This passed the symbolic identities, 21 baseline file comparisons, the pyextra01 obstruction record and 570 distinct rational profiles. They include 84 with $r=a$, 46 each at $J=c_0$ and $k=a_0$ in physical units, 33 with the second voter exactly copying and 120 each with third-voter copying equality after agreement or split. There were 61 active and 31 copying paired checks, and 140 exact joint comparisons with freshly compiled lower-margin probes. These finite checks support the source review.

The four full01 jobs had not reached completed transcripts at review time. Use `.venv/bin/python3 -B n7/audit/q4_suffix.py tmp/n7/independent_audit` to require all five transcripts, including exit statuses, commands, baseline, driver and log hashes, complete panel labels and visit, leaf and depth totals. Jobs may also be named separately after the evidence path. Expected totals below are acceptance criteria from the source reports. Full-run validation belongs in the coordinator's ledger.

| Job | Panels | Visits | Accepted leaves | Max depth |
|---|---:|---:|---:|---:|
| q4suffix/run | 2 | 39,747,715 | 19,869,134 | 39 |
| t4leader/run | 2 | 3,394 | 1,698 | 17 |
| q4credit/tie | 2 | 153,820,249 | 76,904,970 | 32 |
| q4credit/joint | 14 | 22,969,144 | 11,299,382 | 41 |
