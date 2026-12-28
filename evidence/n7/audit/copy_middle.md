# Opening copies and the third–fifth exchange

**Result.** [Copyseven](../copyseven/README.md) and [cmove](../cmove/README.md) hold on their stated domains, with equality included in every copying decision. No new defect found. These two cuts are strict exclusions, so they do not generate extra orders for tie recovery.

Use units of $p=a_6$, $C=a_7/p$, $t=p^2$, with normalized posterior denominator $D(v,h)=2+tv(h-v)$, posterior $K(v,h)=(v+h)/D(v,h)$ and probability $P(v,h)=(v+h)D(v,h)/(4h)$. At $|v|\ge h$ the actual observation is a deterministic copy. At $|v|=h$ the informative formulas agree in expectation with that copy, since dissent has zero weight.

* For the fourth voter $C\ge2$ the incoming magnitude $u$ is at most one, so the fourth vote is active. Its expected half-magnitude in these units equals $(C^2+u^2)/(4C)$. Under scaling $4C[(\rho-1/2)/p-C/4]$ the score through four is therefore $F=\mathbb E u^2$. Confirmation leaves magnitude at least $C/2\ge1$, hence later gains vanish. Dissent permits additional gains weighted by $(C-u)D(-u,C)$, with magnitude $k=(C-u)/D(-u,C)$. This uses [opening](../opening/README.md) for the stopped-gain identity.
* The [strict opening moment theorem](moment.md) is needed for the zero-remainder case of copyseven. The main comparison uses the one-step posterior moment and its convexity alone. Cmove uses only its derivative in the next ability. Neither cut assumes that sorting three opening voters suffices when later observations matter.
* [Ordered](../ordered/README.md) applies the first cut after placing $C$ fourth and obtaining $x<y$. If $z<y$, the threshold $z=K(x/2,y)$ also belongs to [midseven](active_middle.md). The strict conclusions force $x<y<z$. If $z<1$, then $C<5/2$ by the separate large-ratio opening result, and $z>11/20$ by the small-triple exclusion. For each such prefix the two-suffix theorem gives a representative $1,d,e$ or $d,1,e$ with $e<d$. Cmove eliminates the former. If $d\le9/16$, it copies on all ties since $u\le7/8$, so the latter is weakly dominated by the former. At $d>9/16$ the separate dmove cut is required. These dependencies run only toward the ordered-opening result. Among 360 words with $C$ fourth and $x<y$, 240 have $z<y$. Of the 120 increasing triples with ordered suffix still free, 60 have $z<1$ and give ten distinct descending representatives.

## Copyseven

Assume $z\le K(x/2,y)$, $x<y$. Write $b$ for the strongest remaining voter. Since $K(x/2,y)\le3y/4$, $\max(y,b)=1$. In units of $y$, set $X=x/y$, $T=ty^2$, $q=(1-X/2)/2$ and $m=K_T(-X/2,1)$. The second voter is active, and the third copies on agreement. On a split the incoming magnitude is $ym$, where $q\le m\le1/2$. In particular $u\le3/4$ whether the third voter observes on the split or copies. If $b\le5/8$ or $C\ge11/4$, then $k\ge(C-u)/2\ge b$. There are no later gains. Sorting the three original opening voters strictly improves the moment because $z<y$, and any additional gains of this rival are nonnegative.

Otherwise $C=2+2\eta$, $0\le\eta\le3/8$, $5/8\le b\le1$. For $z\ge ym$ put $w=z/y\in[q,1-q]$. Use $j,l,1,C,i$ followed by the two remaining voters, sorting $x,y,z,b$ as $i<j<l<1$. At $z=ym$ the opposite third vote on a split simply has probability zero. For $z<ym$ set $w=i=0$ in the bound only, sort $x,y,b$ as $j,l,1$ and take the actual $z$ fifth. All are fixed orders before voting. In particular the equality at the agreement threshold uses the copying rule even when $w>0$.

**Through four.** For squared bias $s\le B$ at squared ability $B$, add $(B-s)$ times $(1-ts)^2/[(2-ts)^2-t^2sB]$ to $s$. This follows from the two posteriors. The multiplier lies between $(1-ts)/4$ and $(1-ts/2)/4$ by the denominator bound $4(1-ts)$ from above and the nonnegative cleared residual of copyseven §1. For the old first pair this gives the upper bound $y^2(3X^2+4)/16-ty^4 X^2(1-X^2/4)/32$. The third vote adds at most $q y^2(w^2-q^2)_+/4$, using split probability at most $q$. The rival first-pair moment $n'$ lies between $n-tj^2(l^2-j^2/4)/16$ and $n=(3j^2+4l^2)/16\le7/16$. Apply convexity at the third voter of ability one. Since $v(1-v)$ increases up to $1/2$, $F'\ge1/4+3n'/4-tn(1-n)/4$. This reproduces $L_0-tL_1$ exactly.

**Unanimous first three.** Use [conditional suffix sorting](../suffix/README.md) to upper-bound the continuation after $C$ dissents. The trailer is favored at magnitude $k$. Only confirmations keep the tally live. For $a'=(C-u)/2\ge a+\eta$ where $a=1-y(1-q)/2\ge5/8$,
$$
 k-a'\ge tu(C^2-u^2)/4\ge(55t/32)(b-a')
$$
since $b-a'\le u/2$. It suffices to consider $k<b$. After confirmation, $h-K(v,h)=(h-v)(1+tvh)/D(v,h)\le(1+t)(h-v)/2$. Sorted future abilities therefore allow at most $(r^2+r^4)g(b,k)$ beyond the first gain conditional on its confirmation, with $r=(1+t)/2$. A copy leaves no later gain. Multiply by confirmation probability at most $(1+t/8)(1+k/b)/2$, the scale weight at most $4a'$ and agreement probability at most $(1-q)(1+t/8)$.

Set $s=a'/b$ and $\lambda=1-55t/32$. Replacing $k/b$ by $1-\lambda(1-s)$ enlarges both $(1-v)^2$ and $(1-v)^2(1+v)$ terms. The increase of the bracket from its zero-scale value $1+5(1+s)/32$ is at most $1.1t$ by the endpoint secant of $(1+t/8)(r^2+r^4)$ and $1-s\le3/8$. The checker verifies this rational constant and $(1+t/8)(1+1.1t)\lambda^2\le1-2t$. Finally $s(1-s)(37+5s)/32$ decreases for $s\ge5/8$. The other factor $b-a'$ is at most $(1-8\eta/3)(b-a)$ in the active region. This proves bound (1).

**Split after two.** Let $Q$ be the split probability. Direct multiplication gives $Qm=q^2$. With $w>0$, the joint masses of split and third confirmation or dissent are at most $(1+t/8)p_1,p_2$ of §3. The factor $m/q\le(1-3t/8)^{-1}$ bounds confirmation magnitude, while on dissent $D_T(-m,w)\ge2-3t/4$ since $m\le1/2,w\le3/4$. Thus $u\le h_i/(1-3t/8)$ with $h_i=y(w\pm q)/2$. The placeholder case uses only $h_1=yq,p_1=q$. For $a=1-h_i/2\ge3/4$ the previous posterior bound gives
$$
 k\ge1+\eta-(1-55t/32)u/2\ge a+\eta+(43t/32)(1-a).
$$
Ignoring stops and increasing the remaining abilities to $b$ gives an upper bound by convexity of observation. At $k<b$ the incoming magnitude never subsequently exceeds $b$. Iterate the upper moment $v\mapsto b^2/4+3v/4$ twice on squared input, convert to the final expected half-magnitude and subtract $k/2$. Multiplying by $4k$ gives exactly $Z_b(k)$ and covers the actual weight $kD(-u,C)^2\le4k$. The bracket of $Z_b(v)=v(b-v)(23-9v/b)/16$ decreases. The shift $\eta$ supplies the factor $1-8\eta/3$ since $1/(b-a)-1/a\ge8/3$. The scale correction is at most $(1+t/8)(1-43t/32)(1+43t/96)\le1-3t/4$. This proves (2), including the inactive cases of zero gain.

**Rival and scalar bound.** Put $h=\min(x,b)$, so $j,l\ge h$. On the new agreement path the first confirmation produces at least $(3h/4)(1-t/8)$. The second confirmation gives $u'\ge1/2+3h/8-5t/32$ by applying the denominator bound $2+t/4$ again, and $u'\le7/8$. Unanimity has probability at least $(1+h/2)(1+3h/4)(1-t/8)/4$. On $w>0$ one has $i\le z\le3/4$, $k(u')\ge9/16$. Multiplying the fifth gain by the weight and canceling the denominator gives
$$
 \frac{k(u')}{i}[i-1+u'/2-\eta-it u'(C+u')/2]_+^2.
$$
Charging at most $41/40$ for $t$ and $117/100$ for $\eta$ inside the bracket gives (3), using $(3/4)(1-1/32)/4=93/512$. When $i=0$ the right side of (3) is zero without this cancellation.

Combine the three bounds of copyseven §§2–4. Their two upper allowances have coefficients $(1-8\eta/3)(1-2t)$ and $(1-8\eta/3)(1-3t/4)$. Both scale factors after the common term are at least $1/2$. For $0\le p_*\le1.13(\bar H+\bar S)$ use $D_0v_+^2\ge p_*v-p_*^2/(4D_0)$. The remaining $\eta$ coefficient is nonnegative because $1.17\cdot1.13<4/3$, and minimizing over $0\le t\le1/4$ gives (4).

**Integer proof.** In [copyseven/verify.cpp](../copyseven/verify.cpp) lines 14–57 the scale is $S=2^{26}$. Sorting the two endpoint lists separately gives enclosing order statistics. For $L_0$ the new moment uses lower endpoints and the old moment uses upper ones. For $L_1$ the positive factors use upper endpoints with lower endpoints in the subtractions. The last negative term subtracts a lower product. Both $U_b(a)$ and $Z_b(a)$ increase with $b$ by direct differentiation and decrease with $a$ on the domains proved above. In particular A, A1, A2 are lower bounds on the three arguments, with $w+q\le1$. For positive $w$ the code rounds $q/w$ up in P1 and down in the subtraction of P2. In the other branch no division by $w$ is evaluated.

D is a positive lower bound for $D_0$, a is a lower bound for the tangent intercept argument $A$, and slope bounds $2\bar H+3\bar S/4-L_1$ from below. If the slope is negative, the outer maximum sets the selected tangent slope to zero, so truncation toward zero of a negative integer quotient cannot hurt. Likewise when a is nonpositive the linear term vanishes. All other floor and ceiling calls use nonnegative numerators and positive denominators. In particular $W-q\ge0$ in scaled integers after contraction. The return value subtracts rounded-up tangent error and the upper residual penalty. Bounds entering fixed-point products are below $8S$ in magnitude, well inside signed 64-bit products. The compiler also traps signed overflow.

The four starting boxes cover $w=0$ or $1/4\le w\le3/4$ crossed with $b=1$ or $y=1$. In the positive branch contract by $1/2-X_{\rm hi}/4\le w\le1/2+X_{\rm hi}/4$ with outward rounding. Lines 59–85 bisect both closed halves, discard only empty intervals and abort if unresolved weighted width falls below 16. Each returned leaf has strict positive margin.

## Cmove

Along the path $z_0\le z\le1,\ c=1+z_0-z$, $z_0\ge11/20$, the first pair remains fixed. Its magnitude $v$ is at most $3z_0/4$ on agreement or $z_0/2$ on a split. Thus the third vote always observes. Writing $q=\pm v$, $u=K(q,z)$, $P_3=P(q,z)$, the incoming moment derivative is
$$
 8z(1-tv^2)^3/[(2-tv^2)^2-t^2v^2z^2]^2\ge z(1-tv^2)/2 .
$$
The remaining weight is $A=P_3(C-u)M$, $M=2-tu(C+u)$. Direct differentiation with $z'=1,c'=-1$ gives exactly $\alpha=\dot u,\kappa=-\dot k,B=-\dot A$ in [cmove §2](../cmove/README.md). If $k\ge1$ there is no later gain. Otherwise $u\le7/8$, $tC^2\le1$, $C\ge2$ imply $M\ge2-u(2+u)/4>1.37$, $t(C+2u)<1$, $\alpha\le2/(2-21/64)^2<.72$, giving $0\le\kappa<.54$.

**Last two votes without a global convexity assumption.** For $r<d$ let $U_\pm$ denote the continuation gains in cmove §2. Then
$$
 U_+(r)+r=P(r,d)f(K(r,d)),\qquad
 U_-(r)=P(-r,d)f(K(-r,d)),\qquad f(s)=s+g(e,s).
$$
The identities follow from $P(v,d)K(v,d)=(d+v)^2/(4d)$. Each tangent $\alpha s+\beta$ of $f$ has $1/2\le\alpha\le1,\ 0\le\beta\le e/4$, also at $s=e$. Its weighted support has second derivative $(\alpha\mp3tr\beta)/(2d)>0$. The supremum gives convexity on $[0,d]$. Since $d>e$, both gains join zero continuously at $d$, and nonnegativity makes the derivative jump there nonnegative. At zero each is at most $d/4+d/32=9d/32$. The chord to $d$, the tangent there from any $r<d$ and the first gain lower bound therefore yield
$$
 (d-r)/4\le(d-r)/(4d)\le U_\pm(r)/(d-r)\le9/32,\qquad U_\pm'(r)\le-U_\pm(r)/(d-r).
$$
This proves the needed local lemmas independently of the stronger results for agreement and split openings.

**Signs.** When the first pair agrees, fourth dissent leaves a 3–1 tally. If the third ballot confirmed, the trailer is favored and fifth confirmation is needed to continue. If the third ballot dissented, the leader is favored and fifth dissent is needed. In both continuations the sixth sign needed to reach seven is confirmation. A split first pair instead leaves a tie at four, either fifth sign continues and sixth dissent is needed. This gives all three rows of the table in cmove §2. A fifth copy preserves $k$. In the second row it stops the process. In the other two rows the relevant $U_\pm(k)$ gives cost at most $(9/32)[B(1-k)-A\kappa]_+$ by the preceding bound, also covering $k\ge d$.

For $k<c$, differentiate the gain $Ag(c,k)$ to get negative derivative $B(c-k)Y/2+AY(1-Y-\kappa)$ where $Y=(c-k)/(2c)$. Differentiating $Q=P(-k,c),H=K(k,c),L=K(-k,c)$ verifies the three coded negative derivatives $Q_c,H_c,L_c$. Both magnitude rates are positive since $2(1-tk^2)\ge1.5$ and the subtracted part in $L_c$ is at most $2\kappa<1.08$. For $d>H$ the conditional confirmation cost is bounded above by
$$
 \{[B(1-Q)-A Q_c](d-H)-A(1-Q)H_c\}\,U(H)/(d-H).
$$
Replacing the first coefficient by its positive part and $d$ by one in braces gives h of §3. If h is negative, the lower ratio bound preserves a **negative** upper cost $h(d-H)/4$. Otherwise the upper bound gives $9h/32$. For $d\le H$ cost is zero. For dissent a positive cost requires $BQ+A Q_c>0$. Use $d-L\le d(1-L)$ and $d\le1$ on the resulting negative term to bound this by $d\,l$ with l of §3, also valid when $d\le L$. On split histories combine both estimates and maximize on $[0,H]$ and $[H,1]$. The maximum of the affine correction occurs at $H$ or one, yielding exactly the coded maximum. In particular the estimate does not require either $d$ or $e$ to lie below $c$.

**Implementation.** In [cmove/verify.cpp](../cmove/verify.cpp) lines 35–68 kind 1, −1, 0 represent the three rows. The caps on $u$ are $7/8,1/2,3/4$ by the bounds on $v$ and $K(-v,z)\le z/2$. The contraction $k\ge1-u/2$ is valid at $C\ge2$. Arithmetic on boxes including inactive tuples can be wide. Clipping the rates to nonnegative values and taking the larger of applicable copying and active upper bounds preserve enclosures. Copy is initialized at zero, which only enlarges a negative active bound. The boundary $k=c$ is included in copying, $k=1$ has zero continuation, $r=d$ is the zero extension of $U$, and at the last threshold the squared positive part is continuously differentiable. All expressions join continuously under copying because the dissent branch has zero mass and confirmation preserves the bias. An interval identically on a threshold uses the copying derivative. Otherwise finitely many rational pieces suffice.

Lines 69–103 cover both agreement and split, using $2^{-24}$ units with $11/20$ and $31/20$ rounded down. The condition $z+c\ge31/20$ follows from $z_0=z+c-1$. The upper bound on $v$ uses the corresponding upper sum, rounded up. The upper scale is truncated only by an upper enclosure of $1/C^2$. Signed floor division subtracts one for negative remainder, ceiling negates a floor, and multiplication uses four corners or the nonnegative shortcut. Interval division requires positive denominator and uses the sign of each numerator endpoint. Nonempty contracted boxes have $z,c>0$ and positive posterior denominators, and no division by a variable ability gap occurs. The two closed children share their checked interior midpoint. Overflow trapping is enabled and exhaustion guards abort. The accepted inequality is
$$
 \sum_{q=\pm v} -\dot{(AS)}<(7z+43c)/100-ztv^2/2 .
$$
Subtracting this from the moment bound gives strict derivative lower bound $.43(z-c)$. Its integral along the whole exchange is zero, so the actual score improves strictly through every copying seam.

## Reproduction

Run `.venv/bin/python3 -B n7/audit/copy_middle.py tmp/n7/independent_audit` after the verification gates. All five checks passed. The script checks the archive digest and eight individual file digests, exact full01 commands and exit status, and these counts from the completed replays.

| Certificate | Nodes when recorded | Accepted boxes | Maximum depth |
|---|---:|---:|---:|
| copyseven, four domains | | 3,326 + 2,686 + 33 + 38 | 29 |
| cmove, agreement | 6,403 | 3,201 | 19 |
| cmove, split | 3,020,803 | 1,510,371 | 34 |

Independent exact likelihood comparisons exercise both third-position thresholds, fifth copies including $k=1$, sixth and seventh boundaries, ratio and ability endpoints, and the fixed-suffix counterexample of copyseven. These are diagnostics. The proof still relies on the fresh directed-integer traversals and the audited moment and suffix inputs.
