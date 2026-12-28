# Increasing the opening pair for \(7/4\le a_7/a_6\le2\)

The main result is in [active.md](active.md). If voter four is strongest,
the second strongest belongs to the opening triple, and voter three
remains at least as able as the bias magnitude after agreement, a
strictly decreasing opening pair with an informative second voter
cannot be optimal. The proof permits equality at the copying boundary
for voter three. It uses [agreement.md](agreement.md) and
[signed.md](signed.md), with exact rational checks in
[support.py](support.py) and [net.py](net.py).

Run `sh n7/open_pair/run.sh` from the project root for the proof
checks and the independent exact diagnostics, using `PYTHON` to set
the Python interpreter if desired.

The special case below is independent of those interval checks.

## Increasing opening pair when confirmation by voter four freezes the suffix

**Theorem.** Suppose $a_7/a_6\ge7/4$. Any order with the strongest voter fourth, a descending opening pair and all three suffix abilities at most $a_7/2$ is strictly suboptimal. One may reverse the opening pair, possibly sorting the suffix in descending order first. This includes equality at the suffix bound.

Use units $p=a_7/2$, so voter four has ability 2, $t=p^2<1/4$, the opening abilities are at most $\mu=8/7$, and the suffix abilities at most one. The proof extends the [first-pair argument](../firstseven/README.md) by retaining a positive curvature term in the comparison of the two agreement histories. It requires no interval certificate.

Write $D(v,b)=2+tv(b-v)$, $K(v,b)=(b+v)/D(v,b)$ and $P(v,b)=(b+v)D(v,b)/(4b)$ for an informative ballot of ability $b$ at signed prior $v$. At the copying threshold and beyond, use deterministic agreement with the favorite. Write $g(b,v)=(b-v)_+^2/(4b)$ for nonnegative $v$. Use the score $8[(\rho-1/2)/p-1/2]$.

## 1. The comparison to prove

By the [last-pair theorem](../suffix/README.md) take the original order to be
$$
 Y,XY,z,2,c,d,e,\qquad 0<X<1,\qquad d>e.
$$
After two votes at magnitude $v$ let $A(v)$ be the scaled continuation for agreement and $E(v)$ for a split. Let $P_0,U,b$ be the agreement probability and magnitudes on agreement and split under the ascending pair $XY,Y$. Use $Q,V,f$ for the descending pair. For $X\le1/2$ take $Q=1$, $V=Y/2$, and omit terms in $f$. Set
$$
 \delta=Q-P_0,\quad a=(QV-P_0 U)/\delta,\quad R=(1-Q)/\delta.
$$
The [opening identities](../moment/README.md#2-reduction-to-a-two-vote-swap) give $\delta>0$, $a<V<U\le3Y/4\le6/7$, $b>f$ when present, and $a<b$ when $X\le1/2$. When $X>1/2$, with $T=tY^2\le16/49$,
$$
 \frac fY=\frac{2(2X-1)}{8-T(2X+1)}<\frac7{24}\le
 \frac aY=\frac{2(X^2+X+1)}{(1+X)(8-T(1+X^2))}\le\frac{49}{120}.
$$
In particular $a\le7/15$ in this case. Also
$$
 \frac Va=\frac{(2X+1)(1+X)}{X^2+X+1}\frac{8-T(1+X^2)}{8+T(2X-1)}
 \ge\frac{12}7\frac{8-32/49}{8+16/49}>\frac32 .
$$
The first factor increases. These bounds apply before any optional suffix rearrangement.

Put $r_v=K(v,z)$ for $v<z$, $r_v=v$ otherwise, and $k(u)=K(-u,2)$. When $c<d$, retain the suffix if $X>1/2$ and $c>k(r_f)$. In every other case with $c<d$ sort it in descending order. This cannot lower the old value, since $c$ copies on all ties after vote four by [conditional suffix dominance](../agreeseven/README.md). Indeed confirmation by 2 leaves magnitude at least one and a tie reached by dissent requires an initial split. With the retained suffix $c<d$, we have $c>k(r_v)$ on $[a,U]$ since $a>f$.

We prove the following three comparisons for the chosen suffix.
$$
 \begin{aligned}
 &A(v)-15v^2/64\text{ is convex on }[a,U],\\
 &E\text{ increases strictly},\quad E(b)-E(f)\ge.54(b^2-f^2)\quad(0\le f<b\le7/15),\\
 &A(v)\le E(v),\quad A(a)-E(b)\le(85/64)(a^2-b^2)\quad(0<b<a\le7/15).
 \end{aligned} \tag{1}
$$
By $QV=P_0U+\delta a$, Jensen bounds the scaled increase divided by $\delta$ below by
$$
 E(b)-A(a)+R[E(b)-E(f)]+(15/64)(V-a)(U-a).
$$
This is positive when $b\ge a$. Otherwise $X>1/2$, and the [opening inequalities](../moment/README.md#2-reduction-to-a-two-vote-swap) give $a/b\le3/2$ and $R(b^2-f^2)\ge6b(a-b)\ge(12/5)(a^2-b^2)$. Moreover $(V-a)(U-a)\ge a^2/4\ge(9/20)(a^2-b^2)$. Thus strictness follows from
$$
 .54(12/5)+(15/64)(9/20)>85/64 .
$$
This is where the extra curvature is used.

## 2. Agreement

Here and below cited identities with strongest normalized to 2 remain unchanged. We check the estimates affected by the larger opening range. In particular the magnitude before 2 is at most $(6/7+8/7)/2=1$ and $k\ge1-u/2\ge1/2$. When the third voter dissents it is at most $4/7$ and $k\ge5/7$.

Use $B,B_c,M,F_0,F_1$ as defined in [the agreement calculation](../agreeseven/README.md#1-tail-continuations-at-a-31-tally). The suffix-only bounds there on convexity, tangent intercepts and copying jumps apply unchanged since $c,d,e\le1$. For $l\ge1/2$,
$$
 B'(l)\ge(1+l/d)(2+l/d)/6\ge5/8\quad(l<d),
$$
and $B'=1$ on copying. Thus $B_c'\ge(3/4)(5/8)=15/32$ for $k\ge1/2$ on the active piece, at least $5/8$ on copying. For $k\ge5/7$, the leader continuation satisfies
$$
 M'\ge1/2-(1-k/c)/2-9/(64c)\ge5/14-9/64>1/5
$$
when active and $M'=1/2$ on copying. Consequently $F_0''\ge15/16$, improved to $5/4$ for $k>c$, and $F_1''\ge7/5$. These follow by the supporting-line second derivative formulas at $-u$ with nonnegative intercepts. The only possible negative derivative jump is that of $F_0$ where $k(u_*)=c<d$. Its magnitude is at most $(5/8)(d-c)\le5u_*/16$ as before.

Both functions vanish at zero with nonnegative right slopes by $F_i(u)\ge u^2$. The stronger $F_0''$ estimate up to the jump gives $F_0'\ge15u/16$ everywhere since $5/4-5/16=15/16$. Its tangent intercept stays nonpositive since its decrease up to the jump is at least $5u_*^2/8$ and its upward jump at most $5u_*^2/16$. Also $F_1'\ge7u/5$.

For $v<z$ use $r=K(v,z)$, $s=K(-v,z)$, $p_v=P(v,z)$, $q_v=1-p_v$. Then $A=p_vF_0(r)+q_vF_1(s)$. On the required interval the negative jump is absent. With the same support calculation as [the agreement lemma §3](../agreeseven/README.md#3-including-voter-three), dropping two nonnegative terms,
$$
 A''\ge\frac{(15/16)r+(1-3tvs)(7/5)s}{2z}\ge15/32.
$$
Indeed the intercept for $F_1$ is at least $-sF_1'(s)$, $r+s\ge z$, and $vs\le z^2/[4(2-2tz^2)]<1/4$. For $v>z$ use $A=F_0$. At $v=z$ the extra jump beyond that of $F_0$ is nonnegative by the sign of its tangent intercept. This proves the first part of (1).

## 3. Split slope

The identity $E=8[T_z T_2 V-1/2]$ from the [split lemma](../splitseven/README.md) remains exact. Here $T_b$ denotes expectation after observing voter $b$, and $V$ in this section alone denotes the conditional value above chance in normalized units at a tie after four votes. In particular $E$ is even convex and strictly increasing in magnitude. For the quantitative estimate on $v\le7/15$, all magnitudes $u$ after $z$ are at most $169/210<.81$, so $k\ge.595$. Put
$$
 W=(2-u)D(-u,2),\qquad G(k)=V(k)-k/2,\quad H(u)=W G(k).
$$
Then $E(v)=T_z(u^2+H(u))(v)$. The nonnegative convex $G$ vanishes for $k\ge1$ and $G/(1-k)\le1/2-9(1+k)/64<.28$ by the [unstopped three-vote estimate](../late/early.md). As in the split lemma, $G'\ge-1/2$ gives
$$
 H''\ge-1,\qquad H'\ge(1-2u+3u^2/4)G/(1-k).
$$
The lower derivative bound uses $Wk=(2-u)^2$ and $G'\le-G/(1-k)$. All jumps of $H'$ are nonnegative. Thus $H'\ge0$ up to $2/3$ and $H'\ge-.037$ up to $.81$.

For $v<z$, put $\eta=0$ if $r\le2/3$, $.037$ otherwise. Using $r-s\le v$, $q_v|s'|\le(1-v/z)/4$ and $p_v r'+q_v s'=v/z-p_v'(r-s)\ge0$, differentiation gives
$$
 (T_z H)'\ge -\eta v/z+q_v|s'|(H'(r)-H'(s))
 \ge -\eta v/z-(1-v/z)v/4\ge-v/4 .
$$
Indeed $\eta>0$ requires $v>4/3-z\ge4/21$ and so $\eta<v/4$. The identities follow directly from $K,P$ with $tz^2\le16/49$. By the [one-step moment formula](../moment/README.md) the slope of $T_z(u^2)$ in $v^2$ is at least $(3-16/49)/4$. Subtracting $1/8$ leaves more than $.54$. When $v\ge z$ in this range $H$ is nondecreasing. Piecewise integration proves the second part of (1).

## 4. The secant between agreement and split

Apply the [two continuation inequalities](../firstseven/README.md#1-two-continuation-values) with the same notation $J,N$ used there. They rely on the ordering of the final-pair gains at the two orientations of a 3–2 tally, unchanged since $d,e\le1$. They give $A\le E$. For the quantitative secant we need two estimates up to $u=.81$.

### Curvature

Let $J(u)=W(u)S(k(u))$, where $S$ is the gain along successive confirmations of $c,d,e$. We show that $(21/64)u^2-J(u)$ is convex and nondecreasing. It suffices to check $J''\le21/32$ on each piece and exclude upward derivative jumps, since $J(0)=J'_+(0)=0$ by the quadratic gains. Write
$$
 S(v)=g(b_0,v)+P(v,b_0) S_{\rm next}(K(v,b_0))
$$
at each active step, skipping copies, and use $v\ge k\ge.595$. On these confirmations $1/2\le K_v\le(1+t)/2$ and $P_v/P\le1/(2v)$. The first lower bound uses $3v^2-b_0^2\ge tv^2(b_0-v)^2/2$.

All three gains as functions of input magnitude are nonincreasing, as are the gains on shorter tails. To verify this for the final pair, let $M_+(v)=g(d,v)+P(v,d)g(e,K(v,d))$. For $v<d$ we have
$$
 M_+(v)\le (1+.625^2)(d-v)^2/(4d),\qquad
 M_+'(v)\le-(d-v)/(2d)+(2+t)(d-v)^2/(16d^2)\le-.44(d-v)/d.
$$
Indeed $d-K(v,d)\le.625(d-v)$ and $e\le d$. Thus $-M_+'/M_+\ge3$ where positive. This also makes the weighted continuation at the first step nonincreasing by the bounds on $P_v/P$ and $K_v$. The only possible nonzero derivative jump of $S$ is at $v=c<d$. It is nonpositive by the [confirmation jump formula](../firstseven/README.md#2-curvature-of-the-unanimous-continuation).

Since $P''\le0$ and $2P'K'+PK''=(PK)''-P''K>0$, the recursion gives $vS''(v)\le(1+l+l^2)/2$, $l=(1+t)^2/4$, as in the same formula. Also $S\le3(1-k)^2/4$ and $W(k')^2=k[1-t(2+2u)k]^2$. Therefore
$$
 \begin{aligned}
 J''&=6tu S+(2-6tuk)S'+W(k')^2 S''\\
 &\le .62t+(1-1.18t)^2(1+l+l^2)/2\le21/32 .
 \end{aligned}
$$
Here $k\le1$ on the active portion, $1+l+l^2\le21/16+1.12t$ by differentiation, and $(1-1.18t)^2\le1-2t$. Derivative jumps stay nonpositive on composition with the decreasing $k$.

Evenly extend the convex difference, using linear extensions beyond $\pm.81$. By [convexity under observation](../opening/README.md),
$$
 T_z(u^2+J)(a)-T_z(u^2+J)(b)
 \le(85/64)[T_z(u^2)(a)-T_z(u^2)(b)] .
$$
The bracket is at most $a^2-b^2$ and, if $z>a$, at most $.77(a^2-b^2)$ since $(3+ta^2)/4<.77$.

### Extra dissent

It remains to bound the [extra dissent term](../firstseven/README.md#3-the-extra-dissent-term)
$$
 q_aN(s_a)-q_bN(s_b)-p_bN(r_b).
$$
If positive, $z>a$ and $c>k(s_a)$. Write $N(u)=B(u)M_+(L(u))$, where $B=W P(-k,c)$ and $L=K(-k,c)$. As in the cited estimate, $B\le4L$, $0\le L'\le3/8$. We need $B(s_a)\le\min(B(s_b),B(r_b))$. For $D_0=2-tk(c+k)$ we have
$$
 4cB'\ge D_0(1-2u+3u^2/4),\quad 1.5\le D_0\le2 .
$$
This follows by differentiating $4cB=W(c-k)D_0$. It proves increase up to $2/3$, including $s_b\le4/7$. If $r_b>2/3$, then $a>b>4/21$, so $s_a\le K(-4/21,8/7)<1/2$ even at $t=1/4$. For $I(u)=u-u^2+u^3/4$,
$$
 1.5[I(2/3)-I(1/2)]+2[I(.81)-I(2/3)]>0 .
$$
Integrating proves the desired comparison.

The square root of $M_+$ has Lipschitz constant $1.2/(2\sqrt d)$ by the [same final-pair estimate](../firstseven/README.md#3-the-extra-dissent-term), whose inputs here also include small $L$. The estimate uses only $d,e\le1$ and $t\le1/4$. For $0\le v\le a\le7/15$ the update derivatives $|s'_v|,r'_v$ are at most $.56$ since
$$
 K_v(\pm v,z)\le1/2+3tv^2/[2-tv(z+v)]^2 .
$$
Consequently the same completion of the square bounds the extra dissent by $(1.2\cdot(3/8)\cdot.56)^2(a^2-b^2)$. With $.77(85/64)+(1.2\cdot(3/8)\cdot.56)^2<85/64$, this proves (1).

## 5. Diagnostics and limits

[The independent stopped-tree checks](check.py) use rational arithmetic. Run `PYTHONDONTWRITEBYTECODE=1 python3 n7/open_pair/check.py`. They exercise 640 comparisons including 208 with $a>b$, copying thresholds and both sides of the suffix decision.

When a suffix ability exceeds $a_7/2$, the following stronger intermediate claims fail at $C=7/4$ in units $p=a_6$, now using the scale $4C[(\rho-1/2)/p-C/4]$. Each row still has a profitable first-pair exchange. Thus these witnesses limit this proof only.

| Failed inequality | $X$ | $Y$ | $z$ | $c$ | $d$ | $e$ | $p$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| $P_0A(U)+\delta A(a)\ge QA(V)$ | .79534 | .010646 | .007477 | .872784 | 1 | .823887 | .115 |
| $E(a)\ge A(a)$ | .08 | .294 | .546 | 1 | .102 | .101 | .37 |
| $A(a)-E(b)\le(85/64)(a^2-b^2)$ | .98588 | .090574 | .004776 | .864158 | 1 | .07286 | .0975 |
