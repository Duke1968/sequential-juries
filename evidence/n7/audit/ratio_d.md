# First and second versus sixth at large ratios

The strict losses follow on the domains below, conditional on the indicated finite certificates. The two exchanges have different suffix orders. All letters in an exchange are in units of $p=a_6$, $t=p^2$, $C=a_7/p$. In the first exchange use $(x,y,1,C,c,d,e)$ with $0<x<y<1$, $0<e<d<c<1$, $x<d$. In the second use $(x,y_0,1,C,c,d_0,e)$ with $0<x<y_0<d_0<1$, $0<e<c<d_0$. In particular $c$ denotes voter five in either formula.

| Verifier pair | $C$ | $y$ minimum | $y_0$ minimum for direct exchange | $c$ floor in certificate |
|---|---|---:|---:|---:|
| [first_d](../first_d/verify.cpp), [second_d](../second_d/verify.cpp) | $[2,5/2]$ first, $[2,123/50]$ second | $1/2$ | $3/10$ | $9/16$ |
| [first_d_below](../first_d_below/verify.cpp), [second_d_below](../second_d_below/verify.cpp) | $[7/4,2]$ | $1/2$ | $1/2$ | $7/16$ |
| [first_d_close](../first_d_close/verify.cpp), [second_d_close](../second_d_close/verify.cpp) | $[13/8,7/4]$ | $15/32$ | $15/32$ | $3/8$ |

In the last row the first exchange additionally requires $d<2y$ and at least one of $y\ge17/32$, $c\le49/50$, $d\ge3/20$. The complement, including $d=2y$, is covered by [small.md](../suffix_close/small.md) and its independent checks of strict suboptimality. These other comparisons need not name the same competitor. In row one the small-$y_0$ alternative below suffices.

## Conditional score and upstream inputs

With prior toward a vote $v$, ability $h$ and $|v|<h$, put
$$D=2+tv(h-v),\quad P=(h+v)D/(4h),\quad K=(h+v)/D,\quad g(h,w)=(h-w)_+^2/(4h).$$
Integration of the affine signal law gives the vote probability $P$ and posterior magnitude $K$. Summing $PK$ over signs gives the gain $g(h,|v|)$ in expected correctness divided by $p$. At $|v|=h$ the confirming formula gives probability one and unchanged magnitude. Dissent has zero probability. At or beyond the threshold use copying. A vote always favors its new posterior side and at stopping the decisive vote favors the majority. Summing gains through stopping gives
$$4C[(\rho-1/2)/p-C/4]=M+R,\qquad M=\mathbb E u^2,$$
where $u$ is the magnitude at three. This follows by adding $g(C,u)$ to $u/2$. Later conditional gains in $R$ use weight $W=(C-a)D(-a,C)$ times the mass through three, $a=nu$, $n=1$ for dissent by $C$, $n=-1$ for confirmation, $k=K(-a,C)$.

Let $i,j,l$ be relative signs at two, three and five. Then $v=K(ix/2,y)\le3/4$, $u=K(jv,1)\le7/8$, also after exchange by $d<2y$. Hence $k$ is at least the table floor by $(C-u)/2$ on dissent or $C/2$ on confirmation. For smaller $c$, in the first exchange only $M$ matters and strictly increases. In the second, raise $c$ to the floor with no effect since it always copies. If $d_0$ also lies below the floor then again only $M$ matters.

The four absolute ballots up to reflection are $(1,i,ij,-ijn)$. Only $i=j=1,n=-1$ already stops. For $\sigma=in=-1$ the tally is tied and either $l$ reaches six. For $\sigma=1$ the tally is 3–1 and only $l=j$ on fourth dissent or $l=-1$ on fourth confirmation reaches six. The required relative sixth sign for reaching seven is always $\sigma$. The independent ballot count gives six fourth-dissent paths and four fourth-confirmation paths to six before pruning. At $C\ge2$ all confirmations have $k\ge1$. At $C\ge7/4$, $j=1,n=-1$ gives $k\ge(9/4)/(2+12/49)>1$ by monotonicity, putting $u=1/2,C=7/4$ first, hence $u(C-u)=5/8<3/4$.

For squared input $a$ and squared ability $b$, the [moment lemma](../moment/README.md) reduces to
$$H_b(a)=a+(b-a)(1-ta)^2/[(2-ta)^2-t^2ab],\quad a\le b.$$
The companion checker derives it from $PK^2$, checks $\partial_b H_b\ge(1-ta)/4$ by the denominator bound $4(1-ta)$, and checks $H_b''\ge0$ since its numerator after substitution $s=t(b-a)/(1-ta)\in[0,1]$ is $2t[s^3+16-8s+4ta(1-s)]$. Thus $H_b'(a)\ge H_b'(0)=(12-4tb+t^2b^2)/16$.

After subtracting the lower linear slope, the residual as a function of signed bias is even convex. Averaging preserves this property by the [opening lemma](../opening/README.md). Indeed use supporting slopes $\alpha\ge\beta\ge0$ and intercepts $\gamma\le\delta$ at the higher and lower posterior magnitudes respectively. Their expected affine supports have second derivative $(\alpha+\beta-3tv(\gamma-\delta))/(2h)\ge0$ at $v\ge0$. Their supremum is convex and the common support at zero gives a minimum there. Extend linearly at the outer magnitude if necessary. Raising ability spreads the two **signed** outcomes at fixed mean because $K_h=2(1-tv^2)/D^2>0$. This gives the required monotonicity in either prior magnitude or ability.

## Through five in the first exchange

Write $\delta=d-x$, $X=x/d$, $\beta=d/c$. Put $E=cD(-a,C)-C+a$, $J(a)=k E_+^2/(4c)$. For $k<c$,
$$J''=\frac{k}{2c}(E'+Ek'/k)^2+\frac{(k'+tk^2)E^2}{2ckD(-a,C)}-tkE.$$
Both $J,J'$ vanish at $k=c$. For each summand $P(jv,1)J(nu)$ the second derivative is
$$P''J+n(1/2-P''u)J'+PK_v^2J'',\qquad P''=-3tjv/2,$$
since $(PK)''=1/2$ for ability one.

* Row one, lines 69–81 and 144–150. For $t\le1/16$ check curvature directly at signed $v\in[-3/4,3/4]$, then add the reflection. Otherwise [sixend §1](../sixend/README.md) uses $m=1-23t/8$ and $\alpha=(.171m^2+7tm/8)/2$. In fact $-.5\le k'\le0$ by $3u^2<C^2$, and $E\le cu[1-t(2+u)]\le7cm/8$ by $2c-C+(1-c)u\le0$ and increasing $u[1-t(2+u)]$. With $kD=C-u\ge9/8$ this gives $J''\ge-2\alpha$ since $49/288<.171$. The adjusted term $J+\alpha u^2$ starts with derivative zero and is convex increasing. The normalized gain through five divided by $d\delta$ is at least $(1-\alpha)(1+X)(3-t)^2/64$ by the moment slopes, with $\alpha=0$ in the first case.
* Rows two and three, curvature lines 72–90 and 11–29. Sum the three $(j,n)\ne(1,-1)$ terms to $H(v)$. Check $B(v)=H(v)+\lambda v^2/2$ convex for $0\le v\le3/4$, $\lambda=t/5$ or $5/64$ respectively. Inactive pieces give zero in $H$ and possible crossings use the smaller of zero and active curvature. In row two the omitted term vanishes and $B'(0)=0$. Row three needs its separate bound since the retained left curvature at $(v,c,C,t)=(3/4,1,13/8,0)$ is $-9/256$. At zero the dissent terms cancel. For $a=-1/2$ the only remaining term if active has $E\le3/2-C+t(C-1/2)/2<1/10$, $E'\ge7/10$, $k\ge3/8$, $k'\ge-1/2$. Therefore $J'/J>12$ and $B'(0+)=-(2+t)J/4+(2-t)J'/8\ge0$.
* Write $A=K(x/2,y)$, $b=K(-x/2,y)$, $q=P(x/2,y)$, subscript 1 for $x$ replaced by $d$, $L=(1+X)/(8y)$, $T=q_1(A_1-A)/(d\delta)$. The moment and correction give $(1+X)(3-ty^2)(3-t-2\lambda)/64$ after division by $d\delta$. Row two weakens $y^2$ to one. Apply tangents at $A,b$ to their two displacements and at $b$ to $B(A)-B(b)$ with coefficient $q_1-q\ge0$. Since the change of expected magnitude is $Ld\delta$, the further gain is at least $TB'(A)+(L-T)B'(b)$, hence at least $\min(L,T)B'(A)+(L-T)_+B'(b)$. The second bonus can be dropped. Row two lines 165–181 and row three lines 120–143 bound $T$ below with the upper endpoint of $d$, and divide by the interval $d$ for the second bonus only when its lower endpoint is positive.


## Paired tails in the first exchange

See first_d lines 82–143, first_d_below 93–164, first_d_close 31–119. If old $k\ge c$ or old $r=K(lk,c)\ge d$, all old gains from six vanish, so dropping that comparison is safe. Replace $k_1$ by $\min(k_1,c)$ in the fifth update only. A clipped confirmation leaves $c$ above $x,e$ and dissent has zero mass. The clipped secant lies between the original and zero. When $ijn>0$, $k_1\le k<c$, so clipping cannot occur.

Write $s$ for the new magnitude at five, $M_0,N_0$ for the corresponding masses weighted by $W$ through vote five. Define
$$z=r/d,\quad w=\min(1,s/x),\quad \gamma=(s-r)/\delta,\quad
\eta=(Xw-z)/(1-X)\le\gamma,\quad
m=M_0/(4d),\quad f=(M_0-N_0)/(4\delta),\quad m_1=m-(1-X)f.$$
The checker expands the probability and magnitude secants. In particular $[W(a)-W(b)]/(b-a)=2+t(C^2-a^2-ab-b^2)$, so the code's neg is the through-four mass difference divided by $4\delta$. The fifth factor gives $f$ by the product rule for differences. The sixth loss divided by $d\delta$ is
$$m[1-zw+\eta(2-z-w)]+fX(1-w)^2,$$
bounded above by replacing $\eta$ by $\gamma$ or dropping the new gain. Denote old and new probabilities of the required sixth sign by $P_6,Q$, the magnitudes by $h,h_1$. The exact secant $L=d(P_6-Q)/\delta$ is
$$\frac{\sigma}{4}\{td^2w[1+X+\eta(z+Xw)]-(w+\eta)[2+td^2(1-z^2)]\}.$$
Its slope in $\eta$ has sign $-\sigma$. Use $\gamma$ at $\sigma=-1$. At $\sigma=1$ either $\eta=\gamma$ or copying gives $L\le0$, covered by taking the positive part when necessary.

At weak voters $K_v\le B=3/4$ in rows one and two, $13/16$ in row three. For negative inputs use $1/D\le1/(2-2t)$, for positive use $(1+t)/2$ by the derivative identity. At $C$ use $K_v\le1/2$. Thus $|\gamma|\le B^3/4$. When new six is active,
$$R_*=(h-h_1)/\delta\ge 2(1-td^2)/(2+td^2/4)^2-B|\gamma|>0.$$
This follows along the active segment. Row three also inserts $K(\sigma s,d)$ and uses the exact secant in the checker. On new copying, $\sigma=-1$ gives $Q=0$. For $\sigma=1$ on ordinary paths $s\le r$ by sign $-ijnl=-1$, so $h_1\le h$ and zero rate suffices.

The omitted row-three history $i=-1,j=1,n=-1$ requires $l=-1$. Here $k_1\le k$. For $U(w)=K(K(w,1),13/8)$ at $t=64/169$, direct rational substitution gives $U(15/128)>.97$, $U(17/64)>1$, $U((15/32-3/40)/2)>.98$. These are lower bounds by monotonicity. The first gives $c-k\le d/5$ when $d\ge3/20$ since $K(-x/2,y)\ge y/4$. The third excludes activity when $d<3/20,c\le.98$. Otherwise $y\ge17/32$ and the second gives $k>1$ at $x=0$, with $|\partial_x k|\le B^2/4<1/5$. Thus the extra fifth loss divided by $d\delta$ is at most the positive part of neg times $(1-k/c)\min(1/5,(1-k/c)/\beta)$. Also $z\le1/[5D(-k,c)]$ and $s/d\le z+|\gamma|<1/2\le h/d$ on copying.

For $Q>0$, $h_1\le h$ makes the positive seventh loss largest at $e=d$. Indeed for $e>h$ factor out $g(e,h)$ and note that $(e-h_1)/(e-h)$ decreases. For $e\le h$ there is no positive loss. Thus for any certified lower rate $R\le R_*$ the cost is bounded by
$$[(mL+fQ)(1-h/d)^2-2m_1QR(1-h/d)]_+.$$
The same bound holds for $Q=0$. Each old gain alone is a second upper bound where $X_{\rm hi}<1$. The code takes the positive part after combining both tail estimates by history.

## Varying second and sixth

Use $y=y_0+\ell,d=d_0-\ell$ for $0\le\ell\le d_0-y_0$. With $v=x/2$, the moment slope and spreading of the second posterior imply
$$\dot M\ge (12-4t+t^2)(1-tv^2)y/32\ge(.375-.32t)y.$$
For the last inequality even $(12-4t)(1-t/4)$ suffices. The verifiers prove $-\dot R$ strictly below the respective lower bound minus $.34(y-d)$, using the stronger lower bound in row three. Integrating gives strict gain since $\int(y-d)\,d\ell=0$. At isolated threshold crossings use continuity of the stopped tree, including the disappearing dissent. An equality holding on a segment follows its copying formula.

Row two lines 62–134 implement both fourth signs, reused in row three. Row one omits fourth confirmation. For $B$ equal to prior mass through three times $W$, set $A=-\dot B$, $s=-\dot k$. Differentiating $W$ gives $W_a=-2-t(C^2-3a^2)$. Vote-five cost is $(c-k)_+[A(c-k)/2-Bs]/(2c)$. For a live fifth sign set $X=K(lk,c)$, $b=BP(lk,c)$, $L=-\dot X=lsK_v$, $H=-\dot b=AP+lsBP_v$. At fifth copying use $X=k,b=B,L=s,H=A$ only if confirmation continues. For $X<d$ put $z=(1-X/d)/2$. The sixth cost is $z[H(d-X)/2+b(1-z-L)]$. Put $V=K(\sigma X,d)$, $Q=P(\sigma X,d)$, $D_y=K_h+\sigma LK_v$, $D_w=HQ+b(P_h+\sigma LP_v)$. The seventh cost is bounded by
$$\frac{(c-V)_+}{2c}[(c-V)_+D_w/2-bQD_y]_+.$$
Indeed $K_v\le1$ at weak voters, $K_h$ at two is at most $2/(2-3t/4)^2<.7$, so $|L|\le.35$ and $D^2D_y\ge2(1-t)-.35(2+2t)>0$. Positive loss then increases up to $e=c$, even for $e>d$. For $X\ge d$ only $\sigma=1$ can continue. On fourth dissent $l=j$ gives $L\ge0$, also for a continuing fifth copy. On fourth confirmation $l=-1$ forces $X\le(3/16)/(2-2t)<15/32$ in rows two and three. Hence use $H_+g(c,X)$ on sixth copying. At $k\ge1$ all gains vanish. A box crossing one retains zero through the fifth-copy case or a stopped branch.

The [small second](../second_d/README.md) alternative in row one is unnecessary for [three](../three/README.md) after its opening bounds. For completeness, $y_0\le.3$ implies $u\le1/2+3y_0/8$, $k\ge s=111/160$. At $d_0\le s$ only the moment matters. Otherwise, with $b=11/16$, a new opening $a,d_0,1$ gains at least $bd_0^2/4+b^2a^2/4-21y_0^2/64$ in moment by the slopes and $H_B(z)\le B/4+3z/4$. With $j$ observations left, [late/early](../late/early.md) gives the bound $f_j(r)=r(1-r)[2-(3/4)^{j-1}(1+r)]$ in units $d_0^2$ at $r=k/d_0<1$. Raise all abilities to $d_0$, ignore stopping, iterate the squared moment upper bound $j-1$ times, then use $W\le4k$. For $j=2,3$ the derivative $2-4r+(3/4)^{j-1}(3r^2-1)$ is negative on $[s,1]$ by convexity and both endpoints. For $c\ge s$ choose $a=c$. On unanimous opening mass at least $1/4$, [suffix sorting](../suffix/README.md) permits descending suffix. Only confirmations continue, $h-K(v,h)\le(5/8)(h-v)$ by $t\le1/4$, and $g$ increases with ability, hence use the geometric upper bound in constants(). For $c<s$ choose $a=y_0$. Five copies. On agreement at two, six either never gains or is the sole gain since a continuing confirmation leaves magnitude at least $k>e$. Splits have mass at most $1/2$. The checker verifies the resulting strict gaps $.192<.199$ and $.111<.132$.


## Directed arithmetic and replay evidence

* All six verifiers use signed 64-bit grid $S=2^{24}$ with trapped signed overflow in the drivers. For positive denominator, down subtracts one on a negative remainder, up negates down of the negative. Multiplication uses four corners or monotone nonnegative products and division chooses denominator by numerator sign. Squaring by self-product is safe across zero. Rational caps compare grid integers. The checked divisions, nonempty intersections, midpoint progress and visit/depth failures abort on error. No floating-point comparison decides acceptance.
* For bias and probability endpoints, compare the prior at fixed physical $h,t$ first. $K_v\ge0$ since its numerator $2-t(h^2-2vh-v^2)\ge2(1-th^2)$. $P_v\ge0$ likewise. $K_h>0$ and $P_h=-v[2-t(v^2+h^2)]/(4h^2)$. For $P(-x,h)$ decrease $t$ before raising $h$, lower $h$ before increasing $t$. The same directional reasoning holds for $K$ with its sign-specific $t$ monotonicity. If $x>h$ at an endpoint of an overwide box, dissent lower bounds use zero. For confirmation use $K(x,h)-x=(h-x)(1-tx^2)/D$ and $K(x,h)-h=(x-h)(1+thx)/D$, clipped to $[x,h]$ on physical inputs. At vote two in the second exchange, scale the already differentiated $K_h,P_h$ to $w=x/(2y),1,ty^2$, dividing $P_h$ by $y$.
* The first box uses $(X,y,c,\beta,t,C)$, $X,\beta\in[0,1]$, the table floors and $t\le C_{\min}^{-2}$ rounded up. Intersect with $tC^2\le1$, $y\ge X\beta c$ and additionally $y\ge\beta c/2$ in row three. The extra-history inequality applies only to the stated subdomain, even though its enclosing box is larger. Curvature uses $(v,t,C,c)$ as above. Row three parts 1–6 cover $c$ with cuts $(12,24,28,29,30,31,32)/32$, part 4 split further at $(116,117,118,119,120)/128$. Part 0 covers curvature. All shared endpoints remain. In the inner $z$ subdivision the integer endpoints floor a common affine mesh, preserving coverage. Intersect direct $w$ with $\min(1,[z+\gamma(1-X)]/X)$, retaining the upper endpoint one when the denominator can vanish. To enclose $m$ without dividing by a vanishing $\beta$, use $W/4=k(D/2)^2$ and, on fifth dissent, $P(-k,c)/\beta=z[D(-k,c)/2]^2$. On confirmation $r/c$ bounds $\beta$ below for a live old tail. Possible small denominators in optional improvements only weaken or disable them.
* The second box uses $(w,y,d,t,C,c)$, $w\in[0,1/2]$, $y,d$ from the $y_0$ floor to one, remaining bounds as above. Pruning follows from $y,d\ge y_0\ge\max(2wy,\text{floor})$ and $y+d=y_0+d_0\ge y_0+c$. Each ambiguous copy/active branch takes an upper maximum. The recursive partitions in all six jobs share their midpoints.

Run from the root with SymPy and a C++17 compiler.

    .venv/bin/python3 -B n7/audit/ratio_d.py tmp/n7/independent_audit first_d second_d first_d_below second_d_below
    .venv/bin/python3 -B n7/audit/ratio_d.py tmp/n7/independent_audit first_d_close second_d_close

The first command passed. The checker matched 33 files to the initial archive by digest, checked the four fresh full01 receipts with their evidence and driver hashes, and compared bound routines in all six programs to independent rational likelihood recursion. For 702 fixed exchanges it checked the scaled lower margin, including 526 choices with a fifth copying equality. For 1,416 short path segments it compared the upper tail cost with the integral average from endpoint scores, including 420 starts with $e>d$. These are diagnostics. The certificates require the entire traversals.

| Job | Fresh evidence checked here |
|---|---|
| first_d | 518 curvature leaves at depth 17 and 638,249 exchange leaves at depth 39 |
| second_d | 381,037 leaves, 762,073 visits, depth 30 |
| first_d_below | 7,804 curvature leaves at depth 24 and 4,902,703 exchange leaves at depth 63 |
| second_d_below | 1,655,567 leaves, 3,311,157 visits, depth 33 |
| first_d_close, second_d_close | Central receipts pending at review time. The second command checks all ten parts and the derivative traversal when available. |

## Dependency edges and scope of pruning

[Four](../four/README.md) and [four_close](../four_close/README.md) need the ordered prefixes from positions/openings and positions/threshold respectively. The uniform six-way rule already gives 3456 when applicable. Else small_open/second and small_close supply the respective second-voter floors. Apply suffix_ordered or suffix_close to the remaining sorted $a<b<c$ at fixed prefix. Some winning completion is descending $cba$ or $bca$ if that prefix wins at all.

* On $cba$ the first exchange with $d=b$ forces $x>b$. On $bca$ the second exchange with $d_0=c$ forces $y>c$. For the latter, at or below the least tied magnitude $r$ ($b\le r$), suffix copying dominance makes $cba$ at least as good. For $b>r$, first_b_below or first_b_close separately excludes $x<b$. Those arguments reuse the curvature or through-five bound above, without reversing the dependency.
* Independent rank enumeration then leaves 2356410, 2456310, 2456130, 3456210, 3456120. Removing 2456130 for the maximum needs copying dominance when $b\le r$ and the respective low_b and first_b comparisons across $b/c=17/20$ otherwise. Exact ties still require the fixed-prefix suffix rules. For $C\ge2$, [three §2](../three/README.md) additionally uses lower_open at $C\ge123/50$, weakfive/wedge, smallpair, second_c and first_b in their stated cases. Hence no use of row-one certificates beyond their endpoints. All strict losses concern preselected orders. The separate global witnesses in second_d_below/witnesses.py are unnecessary for these inequalities.
