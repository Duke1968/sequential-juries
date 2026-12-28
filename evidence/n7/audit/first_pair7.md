# First-pair audit for seven voters

**Verdict.** Under $C=a_7/a_6\ge2$ and strongest fourth, every descending first pair loses strictly to a fixed order. The suffix may have to be sorted as part of the comparison. The global assertion about optima additionally requires the [position exclusions](positions.md), including the [third-position cut](third_cut.md). The exchange itself uses no subdivision. No defect found.

**Inputs.** The proof below reconstructs the continuation, support, moment, odds and secant estimates needed from earlier lemmas. The base inputs are the signal law, [stopped gain and convex observation](../opening/README.md), and [last-pair and copying dominance](../suffix/README.md). In particular a tail comparison permitting weak equality is followed by a strict pair reversal. The full three-voter moment ordering is unnecessary. The argument uses its single-observation formula and opening weights. The stronger split estimate is checked as well, since the diagnostic and later exchanges use it.

## Common identities

Let $p=a_6,t=p^2<1/C^2\le1/4$, and divide abilities and signed biases by $p$. The tail $z,C,c,d,e$ has all abilities except $C$ at most one and $d>e$. A reversed last pair can be sorted without loss before starting. Write $D(v,h)=2+tv(h-v),P(v,h)=(h+v)D/(4h),K(v,h)=(h+v)/D$ for active votes, obtained by integrating the two linear signal densities at threshold $-v/h$. Copying at $|v|\ge h$ preserves the signed prior. At equality the vanishing branch has zero mass.

With $v\ge0$ and $v<h$, write $r,s=K(\pm v,h)$ and $P,Q=P(\pm v,h)$ in sign order. Direct multiplication gives $Pr-Qs=v$ and $Pr+Qs=(h^2+v^2)/(2h)$. Thus the gain in expected half-magnitude is $g(h,v)=(h-v)_+^2/(4h)$. Also $r+s\ge h$, $0\le r-s\le v$ since the differences $r+s-h,v-r+s$ multiplied by $D(v,h)D(-v,h)$ equal $t^2v^2h(h^2-v^2)$ and $tv(h^2-v^2)(2-tv^2)$. Confirmation by $C$ leaves at least $C/2\ge1$, allowing no subsequent gain. Dissent has magnitude $k=(C-u)/D(-u,C)$ at incoming $u$ and scaled weight $W=(C-u)D(-u,C)$ under scaling $4C[(\rho-1/2)/p-C/4]$. The scaled value through $C$ is $u^2$. We shall use
$$
 Wk=(C-u)^2,\quad W'=-2-t(C^2-3u^2),\quad W''=6tu,\quad
 k'=-(1-t(C+2u)k)/D(-u,C).
$$
For $0\le u\le7/8$, $k'<0$ since $C^2+2Cu-u^2<2C^2$. Also $-k'\le1/2$ by the formula for $K_v$ in firstseven §2 since $3u^2<C^2$.

A lower support $\alpha K+\gamma$ of a convex next value gives, after weighting by $P(v,h)$, second derivative $(\alpha-3tv\gamma)/(2h)$ and tangent intercept
$$
 \alpha(h^2-v^2)/(4h)+\gamma(1/2+tv^3/(2h)).
$$
The opposite branch substitutes $-v$. In particular posterior averaging preserves even convexity for the functions used here. The two slopes satisfy $\alpha\ge\beta\ge0$ and the intercepts $\gamma\le\delta$. Summing gives curvature $(\alpha+\beta+3tv(\delta-\gamma))/(2h)\ge0$. At zero a common support gives a minimum, with strict increase for a strictly increasing next function. At $v=h$ Jensen joins this continuation from above to the copy branch. These claims also apply to nondifferentiable convex functions by supporting lines.

The second moment at squared input $s$ is $s+(h^2-s)m$ for $s<h^2$, with $m=(1-ts)^2/[(2-ts)^2-t^2sh^2]$. The checker reproduces its positive second derivative in physical squared coordinates and minimum slope $(3-th^2+t^2h^4/4)/4$. Since $m$ decreases and $m\ge(1-ts)/4$, the slope is at most $(3+ts)/4$. In particular it is at most $.76$ when $s\le.16$, and at least $(3-t)/4$ when $h\le1$. The copy branch is the identity and the join is continuous.

## Agreement continuation

In [agreeseven §§1–2](../agreeseven/README.md), let $B(l)=P(l,d)f(K(l,d))$ for $l<d$ and $l$ otherwise, where $f(h)=h+g(e,h)$. Supports of $f$ have slopes in $[1/2,1]$ and intercepts $(e^2-h^2)_+/(4e)$. Consequently $B$ is convex up to $d$ and joins the identity with slope one since $e<d$. Its slopes are between $1/4$ and one and its intercepts between zero and $B(0)\le9d/32$. Indeed $P_v\ge0$, $(PK)'=(1+l/d)/2$ and the support curvature is positive. Since $K(l,d)-l\ge(d-l)/3$ and $f'(h)\ge(1+h/d)/2$ for $h\le d$, the lower slope at $l\ge9/16$ sharpens to $(25/32)(41/48)>2/3$.

At a 3–1 tally favoring the trailer, only successive trailer ballots can matter. Relative to locking in the leader the value is $B_c(k)=P(k,c)B(K(k,c))$ for $k<c$ and $B(k)$ otherwise. On the active piece support curvature is positive since $1/4-3(9/32)/4>0$. Its slope when $k\ge9/16$ is at least $(25/32)(2/3)>1/2$. At $k=c$ the right derivative minus the left equals $-(1-tc^2)I/(2c)$ where $I=B(c)-cB'(c)$. It vanishes if $c\ge d$. Otherwise for $h=K(c,d)$ the inner intercept is at most $(d-h)/2\le(d-c)(1+t)/4$. Substitution into the support intercept gives $0\le I\le(d-c)[1/2+(1+t)^2/8]$.

For a leader-favored 3–1 tally, dissent by $c$ followed by confirmation by $d$ is required to reach $e$. The value above chance is $M(k)=k/2+P(-k,c)B(K(-k,c))$ for $k<c$ and $k/2$ otherwise. It is convex up to the join and meets the line from above. The weighted supports have nonnegative intercepts. For $k\ge3/4$, $P_v(-k,c)\le1/(2c)$ in signed-prior notation, so $M'\ge k/(2c)-9/(64c)\ge15/64$ on activity, also bounded below by $15/64$ on copying.

After agreement and a third confirmation the scaled continuation is $F_0(u)=2Cu+W B_c(k)-C^2$. After agreement and third dissent it is $F_1(u)=(C+u)^2/2+WM(k)-C^2$. In the first case use $u\le7/8,k\ge9/16$. In the second use $u\le1/2,k\ge3/4$. The support formula at signed prior $-u$ gives $F_0''\ge1$, sharpened to $4/3$ when $k>c$, and $F_1''\ge47/32$. The only potential downward jump is at $k(u_*)=c<d$. Its size is
$$
 D(-u_*,C)[1-t(C+2u_*)c](1-tc^2)I/2\le5(d-c)/8\le5u_*/16 .
$$
Here $(C+2u_*)c\ge1$, $c\ge1-u_*/2$ and $(1-t)[1/2+(1+t)^2/8]\le5/8$. Both values vanish at zero and dominate $u^2$, giving nonnegative initial slopes. The $4/3$ curvature before this jump pays for the entire possible drop since $4/3-5/16>1$. Thus $F_0'\ge u$, and $F_0-uF_0'\le0$ since its decline before the jump is at least $u_*^2/2$ and the possible rise at most $5u_*^2/16$. Also $F_1'\ge47u/32$.

For $v<z$ the agreement value is $A=P F_0(r)+Q F_1(s)$ at ability $z$. With respective slopes and intercepts $\alpha,\gamma,\beta,\delta$, differentiation on any smooth piece gives
$$
 A''\ge[\alpha+\beta+3tv(\delta-\gamma)]/(2z)+P(r')^2+(47/32)Q(s')^2 .
$$
Here $\gamma\le0,\delta\ge-s\beta$, $vs\le2v(z-v)/3\le1/6$. Hence the bracket divided by $2z$ is at least $1/2$ from $r+s\ge z$ and $(7/8)(47/32)>1$. Further $r'\ge7/16$ and $|s'|\ge3/8$ by direct differentiation, so the last two terms give at least $49/256$. Their sum exceeds $11/16$. At $v=z$ the derivative jump adds $(1-tz^2)[F_1(0)-F_0(z)+zF'_{0,-}(z)]/(2z)\ge0$ to the jump of $F_0$. For $v>z$ use $F_0(v)$. Thus $A-11v^2/32$ is convex on each closed side of the unique possible separator $k(r(w))=c<d$, with $r(v)=v$ on copying. If this separator is absent the conclusion is global. The optional hinge correction also holds, since the downward jump bound is multiplied by $P r'$ below $z$ and at most one otherwise. Applying Jensen to the corrected function gives the stated minimum of the two affine losses using $P(U-V)=\delta(V-a)$ in opening notation.

The exception is genuine. Independent conditional state likelihoods at the rational profile of agreeseven lines 18–21 give a centered second difference strictly between $-2/10000$ and $-1/10000$ at $v=2/3$, with $k(v)=150/223$. This is a counterexample to unrestricted convexity. The opening argument below never invokes it across that threshold.

## Split continuation

For the [split argument](../splitseven/README.md), the 3–2 leader value is $M(w)=w/2+P(-w,d)f(K(-w,d))$ on $0\le w<d$, extended by $w/2$ and then evenly. Support curvature is positive on the active piece and the continuation joins the line from above. Its initial derivative is zero if $e\le d/2$. For $e>d/2$ put $\theta=d/(2e)$. Then
$$
 M'(0)=(1-\theta)[4-(e/d+1/2)(2+td^2)]/16>0.
$$
Thus the required strict increase and convexity follow without another stopped-continuation theorem. At a tie the next side leads and is favored, so $V=T_cM$. After an initial split, $E=4C[T_zT_CV-C/4]$, since on confirmation by $C$ the remaining voters all copy. Hence $V,E$ are even convex and strictly increasing in magnitude.

For $u\le.7$, let $G(k)=V(k)-k/2$ and $H=WG(k)$. Then $G$ is convex, nonnegative, vanishing for $k\ge1$, and $G'\ge-1/2$. When $k<1$, $k\ge1-u/2\ge.65$. Ignoring stops and raising all three abilities to one increases the value by convex observation. Applying the upper moment update $s\mapsto(1+3s)/4$ twice and the final half-magnitude formula gives
$$
 G(k)/(1-k)\le1/2-9(1+k)/64<.27 .
$$
Since $G'\le-G/(1-k)$, the weight identities give
$$
 H'\ge[2(C-u)+W']G/(1-k),\qquad 2(C-u)+W'\ge 1-2u+3u^2/4 .
$$
For the latter replace $t$ by $1/C^2$ then minimize the increasing $2C-3+3u^2/C^2$ at $C=2$. Consequently $H'\ge0$ through $2/3$ and $H'\ge-.01$ through $.7$. Also $H''=6tuG+(2-6tuk)G'+W(k')^2G''\ge-1$ on smooth pieces. Jumps in $H'$ are nonnegative even under the decreasing map $k$.

At $v<z$ and $v\le.4$ both outputs are at most $.7$. We have $Q|s'|\le(1-v/z)/4$ since $K_v(-v,z)\le1/D(-v,z)$, and $Pr'+Qs'=v/z-P'(r-s)\ge0$ since $P'\le(2+t)/(4z)$ and $r-s\le v$. Write $\eta=0$ for $r\le2/3$, $.01$ otherwise. The secant of $H$ and $H'(r)$ are at least $-\eta$, so
$$
 (T_z H)'\ge-\eta v/z+Q|s'|[H'(r)-H'(s)]\ge-\eta v/z-(1-v/z)v/4\ge-v/4.
$$
Indeed $\eta>0$ implies $v>1/3$. Adding the moment gives slope at least $11/16-1/8=9/16$ in $v^2$. For $v\ge z$ on this interval, $H'\ge0$ gives slope at least one. Integration through the continuous switches proves firstseven (2).

**Stronger bound.** [Stronger.md](../splitseven/stronger.md) improves this slope to $5/8$. In units of $d$ write $x=w/d,L=td^2,\lambda=e/d,D=2-Lx(1+x),s=(1-x)/D,q=(1-x)D/4$. Then $M(w)/d=(1+x^2)/4+qg(\lambda,s)$. For $\lambda\ge s$ the derivative of the last term in $x$ is concave in $\lambda$ because the coefficient of $1/\lambda$ is $(qs^2)'/4\le0$. Its endpoint at $\lambda=s$ vanishes. At one the term itself equals $(1-x)(1+x)^2 U/32$ with $U=2(1-Lx)^2/D\le1$ and $U'/U\ge-2/3$. The derivative is at least $-x/8$ by $(1-x)[1+3x-2(1+x)^2/3]\ge0$, giving $M'(w)\ge3w/8$ through one, including copies.

At $k<c$, use monotonicity of $M'$ and $M(r)-M(s)\ge3(r^2-s^2)/16$. Then
$$
 V'(k)\ge(3/8)[k h_{c^2}'(k^2)-Q|s'|(r-s)]\ge3k(2-t+k)/32
$$
using the moment slope and $1-k/c\le1-k$. For $k\ge c$ the preceding $M'$ bound suffices. Thus $H''\ge-(1-3tuk)[1-3k(7/4+k)/16]$. For $t\le1/8$ the bracket is below $.71$. Otherwise $k\ge1-u/2+tu(4-u^2)/4\ge1-.4u>2/3$, so the product is at most $(1-2tu)(31/64+9u/32)\le1-2t$. At $t=1/4$ the margin is $(2-5u+18u^2)/128>0$ and at zero it is immediate, with affine dependence. Replace one by $1-2t$ in the preceding curvature cost. Since $.01<(1-2t)v/4$ whenever needed, the resulting slope is $(3-t)/4-(1-2t)/8=5/8$.

## Comparing the two continuations

In [firstseven §§1–3](../firstseven/README.md) set $M_\pm(v)=g(d,v)+P(\pm v,d)g(e,K(\pm v,d))$, zero for $v\ge d$. If the second term for $+$ is positive then so is its counterpart for $-$. Their ratio increases with $e$ up to $d$, where it equals
$$
 \frac{d-v}{d+v}\frac{D(-v,d)}{D(v,d)}
 \left(\frac{1+tdv}{1-tdv}\right)^2\le1
$$
because $tdv\le(v/d)/4$. The cleared margin after discarding the denominator ratio is $s+s^3/8$ at $s=v/d$. Hence $M_-\ge M_+$. For $I=WP(k,c),B=WP(-k,c)$ and their posteriors $H,L$, write $J=Wg(c,k)+I M_+(H),N=B M_+(L)$ with the usual copies. After a third confirmation on agreement, only confirmation by $c$ keeps the trailer live. After third dissent only a further dissent by $c$ continues. On a split each sign of $c$ can continue and dissent by $d$ is required. Thus
$$
 A(v)\le T_z(u^2+J)(v)+Q_v N(s_v),\qquad
 E(v)\ge T_z(u^2+J)(v)+P_v N(r_v)+Q_v N(s_v).
$$
Here $P_v,Q_v$ denote probabilities, not derivatives. This proves $A\le E$.

**Curvature bound on $J$.** Write $J=W S(k)$ with $S$ built on successive confirmations through $c,d,e$. For $u\le.7$ each active input $v$ in this chain satisfies $1>v\ge k\ge.65/(1-.945t)$. On confirmation $1/2\le K_v\le(1+t)/2$, using $3v^2-h^2-t v^2(h-v)^2/2>0$ there. The log derivative of probability is at most $1/(2v)$ since $h<2v$. A positive summand has at most two previous observations. The final bias has derivative at least $1/4$ and its gain has logarithmic decline at least $1/[2(1-v)]$. The previous log probabilities contribute at most $13/(16v)$, with a copy contributing zero and passing slope one. Hence
$$
 -S'\ge \{1/[2(1-v)]-13/(16v)\}S\ge4.2t S/(2-4.2t).
$$
Using $v(1-v)\le.2275$ and the lower endpoint for $v$, the last inequality follows from the concave polynomial $13/160+.4095t-2.321865t^2$, positive at both endpoints.

On activity $P''\le0$ and $2P'K'+PK''=(PK)''-P''K>0$. Dropping nonpositive terms in the recursion gives $S''\le1/(2h)+P(K')^2S_{\rm next}''$. Copying skips that step. Thus $vS''\le(1+l+l^2)/2$, $l=(1+t)^2/4$. The only possible nonzero jump in $S'$ is $(1-tc^2)[M_+'(c)-M_+(c)/c]/2\le0$ at $c<d$. Differentiating $J$ as for the split uses the previous slope estimate to discard $6tuS+(2-6tuk)S'\le0$. Since $W(k')^2=k[1-t(C+2u)k]^2$, remaining curvature is bounded by $(1-1.3t)^2(1+l+l^2)/2\le21/32$. The derivative is nonpositive since $l'(1+2l)<1.12$. The jumps of $J'$ are nonpositive. With $J(0)=J'_+(0)=0$ the difference $(21/64)u^2-J$ is convex and nondecreasing through $.7$. Extend it linearly and evenly and average through $z$. This proves (4) with factor $85/64$ times the one-step moment difference on $0<b<a\le.4$.

**Dissent correction.** For $z\le a$ there is no first adverse term since $Q_a=0$. Otherwise assume $N(s_a)>0$ so that $k<c$ throughout $[s_a,r_b]$. Put $D_0=2-tk(c+k)$. Then $4cB=W(c-k)D_0$ and
$$
 4cB'\ge [cW'+2(C-u)]D_0\ge(1-2u+3u^2/4)D_0 .
$$
Here $W'<0,\ D_0'\ge0$. This confirms the needed weight comparison independently of sixlead. Since $s_a\le s_b\le.5$ and $r_b\le.7$, the increase on $[.5,.6]$ pays for any decrease through $.7$ by $1.5(.07)>2(.0325)$. Hence $B(s_a)\le\min(B(s_b),B(r_b))$. Also $B(s_a)\le4L(s_a)<4d$ from $W\le4k$, and $0\le L'\le3/8$ from the two posterior slopes.

For $F(v)=\sqrt{M_+(v)}$ the gain at $d$ decreases at rate $(d-v)/(2d)$ on activity. The positive probability derivative times the final gain is at most $(2+t)(d-v)^2/(16d^2)$, so $F$ is decreasing up to $d$ and then zero. Dropping that probability derivative in the upper bound on $-F'$, Cauchy–Schwarz on the two gain square roots gives the Lipschitz constant $1.2/(2\sqrt d)$ since $P(v,d)d/e\le D(v,d)^2/4$ when the final gain is positive, and $K_v\le.625$.

Set $w=F(L(s_b)), l=F(L(s_a))-w, j=w-F(L(r_b))$. These are nonnegative. Using $P_b\ge Q_b\ge Q_a$, the residual is at most $4d\,l(l+j)$ by $Q_a\le1/2$ and
$$
 (w+l)^2-w^2-(w-j)^2=2l(l+j)-(w-l-j)^2 .
$$
Both posterior slopes in absolute value are below $.55$ since $3v^2-z^2\le2v^2$ on activity, $v\le.4$, $D\ge1.5$. Apply the Lipschitz bounds to the interval $[b,a]$ for $l$ and $[-a,b]$ for $l+j$. With the active moment slope $.76$ this gives
$$
 A(a)-E(b)\le[.76(85/64)+(1.2\cdot3\cdot.55/8)^2](a^2-b^2)<(85/64)(a^2-b^2).
$$
With $z\le a$ use the full moment slope one and a weak inequality.

## Opening Jensen step and copying seams

Let the descending pair be $Y,XY$, $0<X<1$, and reverse it. In [firstseven §4](../firstseven/README.md) write $Q,V,f$ for descending agreement probability and two magnitudes, $P,U,b$ for ascending. Set $\delta=Q-P,\ a=(QV-PU)/\delta,\ R=(1-Q)/\delta$. For $X\le1/2$ the second voter copies, $Q=1,V=Y/2<U$, and $f$ has zero mass. Here $PU=Y(1+X/2)^2/4<Y/2$ and $PU+(1-P)b=Y/2+YX^2/8$ give $0<a<b$. This includes the exact second-vote threshold.

For $X>1/2$, use $Y$ units temporarily. Put $T=tY^2$, $E_0=8-T(1+X^2)$, $F=8-TX(2+X)$, $D=8-T(2X+1)$. Direct substitution gives
$$
 \delta=(1-X^2)E_0/(32X),\quad a=2(X^2+X+1)/[(1+X)E_0],\quad
 R=(2X-1)D/[(1-X^2)E_0],\quad b=2(2-X)/F,\quad f=2(2X-1)/D .
$$
The numerator for $U-V$ over the posterior denominators is $(1-X)[1-T(X^2+X/2+1)/4]>0$. Hence $0<a<V<U$. Also $f\le8/29<7/24\le a\le.4$ by monotonicity of $a$ in $X,T$. We have $b-f=2(1-X)[24-T(2X^2+7X+2)]/(FD)>0$ and $a/b\le3/2$ since $a$ increases and $b$ decreases in $X$. If $a>b$, write
$$
 J_0=(a-b)(1+X)E_0F/2
 =(8-5T)(2X^2-1)+T(1-X)(2X^3+4X^2-4X-3).
$$
The cubic is negative on $[1/2,1]$ by convexity and its endpoints. Using $b+f\ge2(1+X)/F$ since $D\le F$, we get
$$
 \frac{R(b^2-f^2)}{b(a-b)}
 \ge\frac{(1+X)(2X-1)(24-11T)}{(2-X)J_0}
 \ge\frac{2(24-11T)}{8-5T}\ge6.
$$
The middle step follows from $(1+X)(2X-1)-2(2-X)(2X^2-1)=(1-X)(3+2X-4X^2)\ge0$. All ratios here are unchanged on restoring the original units.

If $c<d$ and $X>1/2$ with $c>k(r(f))$, then $a>f$ places $[a,U]$ strictly on one side of the separator since $k\circ r$ decreases strictly, including through the third copy point. Otherwise for $c<d$ first sort the suffix in descending order. Indeed after agreement a tied four-ballot input requires strongest confirmation, leaving magnitude at least one. After a split of the original pair the tied magnitude is at least $k(r(f))$ on strongest dissent, or at least one on confirmation. Therefore $c$ copies on every such tie whenever $c\le k(r(f))$, including equality. If $X\le1/2$ there is no split. The suffix lemma gives weak dominance on ties and sorting on every 3–1 path. Keep the same sorted suffix on both sides of the reversal. Thus in every case $A$ is convex on the full Jensen interval for the order actually compared.

Finally $QV=PU+\delta a$ gives a gain divided by $\delta$ of at least $E(b)-A(a)+R[E(b)-E(f)]$, omitting the last term when $R=0$. For $b\ge a$ this is positive by $A\le E$, strict increase of $E$ and either $b>a$ or $R>0,b>f$. For $b<a$, $R(b^2-f^2)\ge6b(a-b)\ge(12/5)(a^2-b^2)$ and $.554(12/5)>85/64$. Hence the strict reversal survives all equality cases and any initial weak suffix improvement.

## Reproduction

After the root and seven-voter gates run `.venv/bin/python3 -B n7/audit/first_pair7.py tmp/n7/independent_audit`. The opening, posterior, rational bounds, conditional likelihood and evidence panels passed. The script also matched seven file digests against the recorded baseline and checked all three pydep01 commands, exits and diagnostic counts. Exact likelihood tests use the state-conditional signal tails directly and include 24 reversals at and around copying thresholds. The three original diagnostic scripts report 850 exchanges, 1,279 stopped agreement values and 144 exact split recursions. These tests do not enter the analytical proof.
