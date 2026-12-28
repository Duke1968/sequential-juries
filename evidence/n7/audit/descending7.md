# Descending suffix for $C\ge5/2$

**Result.** Given prefix $3456$, descending $210$ maximizes, with the ties below. The stand-alone seven-voter conclusion also needs compulsory $3456$ from [between](../between/README.md#L3) up to $21/8$ and [late](../late/quarter.md#L3) thereafter. The suffix calculation needs neither the sharper threshold nor its witness.

## Histories and opening estimates

Line numbers refer to [descending/README.md](../descending/README.md). In lines 7–23 normalize by $p=a_6$, $t=p^2$, prefix $X,Y,1,C$, $c<X<Y<1$. The first three ballots are active. Confirmation by $C$ leaves at least $C/2>1$. Its dissent after a third dissent leaves at least $(C-1/2)/2\ge1$. All suffix ballots then copy. Only $+++-$ (trailer bias $k$) and $+--+$ (tie bias $l$) can matter up to reflection. Both masses are positive, their ratio tie over trailer is $R$ in line 20, and $l>k$ since $U>M$ gives $u>s$. The [last-pair comparison](../suffix/README.md#L78) reduces challengers to $bcw$, $b,w<c$. At $b\le l$ use conditional dominance on $3:1$ and [copying on the tie](../suffix/README.md#L103).

Lines 27–77 need only $l<c$, which implies $k<1$. Since $u\le7/8$,
$$t<\frac{u-1/2}{u(5/2+u)}\le\frac{3/8}{(7/8)(27/8)}<.127.$$
The first fraction increases on $[1/2,7/8]$. The split bound [between lines 73–76](../between/README.md#L73) with opening lower endpoint $X$ gives $l\ge7/8+X/16$ and $X>14/15$. Directly, $M\le K(-X/2,1)$ and $s\le(1+M)/2$. The excess over $(1-X/2)/2$ in this bound on $M$ is at most $.2t$, absorbed by $ts(C^2-s^2)/4$ in the dissent lower bound.

* Maximize $s$ at $Y=1$. $M\le(1-7/15)/(2-.127(7/15)(1+7/15))<.28$ uses the same endpoint in both terms. At $Y=1$, $M\ge1/4$, $s>.61$, and $.106<.61(.25)(.75)$, hence $s\le s_0=.75-X/8$. Then $l(1-125t/128)\ge7/8+X/16$ gives $l\ge L=(14/15)/(1-25t/24)$ and $t<.064$. Also $C\le.75+1.875X-1.89tX<21/8$, so $l<c$ is impossible above or at the upper seam.
* The exact secant of $K$ is line 49. Its three deficit coefficients are nonnegative and at most $.201,.08,1.45$. The middle quadratic subtraction is at most $.75^2+.75(.28)+.28^2<1$ and the added term at most $t/32$. In the third use $s(C+s)<2.067$, $us(C+u)(C+s)/2<3.17$. The cleared slack has positive coefficients in $.064-t$. Multiplying the lower slopes gives $l-k\ge X(.125-.435t)$.
* For $R$, first odds increase in $Y$ by $P_b(v,b)=-v[2-t(b^2+v^2)]/(4b^2)$. Second odds increase since $M_Y\ge U_Y$ and $(\log P(v,1))'$ is positive decreasing for $0\le v\le.75$ ($P''\le0$). At $Y=1$, $M\le M_0+.103t$, $U\ge U_0-.095t$ where subscript zero means $t=0$. The relative correction to $(1+M)/(1+U)$ is at most $1+.14t$ since $(.103/1.25+.095/1.73)/(1-.095(.064)/1.73)<.14$. The remaining denominator ratio costs $1+.01t$. Final odds use $u-s\le X/4$, $C-u\ge13/8$. Product and concavity checks yield $R\le.28+.49(1-X)<.28+.49(1-c)$.

## Comparison when $l<b$

**Benefit, lines 81–110.** Scale by $c$, $x=b/c,r=l/c,h=k/c,\theta=tc^2$, and rescale $w$. Now $r-h\ge.125-.435t>1-r$, $13/16\le h$, $h/x\le J=.875+.435t$. Thus $K(h,1)<r<x$ and both two-confirmation events use active formulas. [Suffix lines 38–45 and 65–74](../suffix/README.md#L38) with physical scale $pc$ give $\Pi>.19$, $Q<.04$ after division by $1-x$ and, for bias mass, $pc$. Use $2(1+x)/x\ge4$, $h(1-h)<.153$, $B\ge16-16t$. In the smaller ability units line 97 increases from $A=1$ termwise. Hence
$$Q\ge Q_*=(1-J)(6+2J)(1-tJ^2)^2/[16(2+.153t)^2].$$
The terminal correction is the perspective of $(w-z)_+^2/(4w)$ at ascending bias $z$. It is convex and differentiable through $w=z$. For $w>z$, $13/16\le z<.976$ gives tangent coefficient $\ge.19(1+13/16)/4-.04/(2\cdot13/16)>.06$. This gives (2).

**Cost, lines 114–158.** The sign reverses to ascending minus descending. Write $D,U,E,F$ as in line 121. On an opposite pair the probability is $[UD/(4a)][EF/(4bD^3)]$ and signed output $ED/F$, giving all three masses including the algebraic extension. Before clipping, the first gains are $g_a(r)+\sum_{\pm}P(\pm r,a)(b-K(\pm r,a))^2/(4b)$, equal to line 116 by the posterior second moment.

* Only descending confirmation can induce copying on the second ballot. For $d=K(r,1)\ge x$, $0\le d-x\le(1-x)/2$. If $w\ge1/2$, every live opposite pair leaves at most $1/2$. The spurious conditional gain is at most $(d-x)[d-x-D(-d,x)w/4]/(4x)\le0$. Thus $\Delta N\le N_*(w)$. Its derivative $A-B/w^2$ is positive and below $.17$ on $[.976,1]$.
* If $w<1/2$, removing the fictitious first gain costs at most $(1-x)/(16x)$. Ascending leaves higher magnitude on each live opposite pair by monotonicity of $K$. Since $\Delta P_-=4A-\Delta P_+<0$, only the plus branch can add cost, at most $.78w/4$. Replacing a negative extrapolated probability by zero reduces this bound. Thus $\Delta N<.014$, below (4).

**Independent certificate.** [coefficients.py lines 13–82](../descending/coefficients.py#L13) computes seven rational differences, cancels $j=1-x$ exactly, divides through degree two and bounds each residual with positive denominator lower bounds. The linear majorants are valid for $0\le j\le i=1-r\le1/15$, $0\le\theta\le1/15$ since $j\le i$ and every remaining factor is at most $1/15$. The weights and signs include $A,B$ divided by four. 

[descending7.py](descending7.py) instead clears a single denominator
$$16x\prod_{\text{orders}}D_+^2 D_-^2 F_+F_-.$$
Each $F/D^2=2-\theta(U/D)(b+U/D)>0$ since $0\le U/D\le1$. After exact cancellation of $j$ substitute $i=s/[15(1+s)]$, $j=iy/(1+y)$, $\theta=z/[15(1+z)]$. Clear the positive powers using degrees $\max(\deg_i+\deg_j),\deg_j,\deg_\theta$. All **62,664 coefficients** of the eight cleared strict inequalities (3) are positive, including leading face coefficients for the upper endpoints.

Lines 162–170 use $a=1-c$, $r\ge L+(14/15)a$, $\theta\ge t(1-2a)$. The product majorant decreases since its derivative at zero is negative and its quadratic coefficient negative. If the cost itself is negative the comparison is immediate. Also $.17R<.06$. Independently clearing the last scalar inequality and substituting $t=.064v/(1+v)$ gives strictly positive coefficients. Thus $\Delta G>R\Delta N$, including $C=5/2$.

## Maximizers and scope

* At $l\ge c$ the tied history copies. On $3:1$, an inversion costs strictly iff the weaker is informative on the positive-mass trailer path. With $a<b<c$, the successive cases $k\ge b$, $a\le k<b$, $k<a\le K(k,c)$ and $k<a$ with $a>K(k,c)$ yield all six, $acb,cab,cba$, $cab,cba$, and $cba$ respectively.
* At $l<c$ put $v=K(-l,c)<c/2<k$. For $bca,acb$ to tie, the first voter must copy on $3:1$, hence on the tie. Confirmation then requires $K(l,c)\ge b$. Dissent requires $v\ge b$ for $bca$, and $v\ge b$ or $K(-v,b)\ge a$ for $acb$ when $v<b$. Sorting $cab$ is strict on the tie iff $v<b$, otherwise also an equality on $3:1$. Neither $abc$ nor $bac$ ties since a tied sorted version would expose $-l\in(-c,0)$ before its last inversion. This recovers lines 174–186 with equality assigned to copying. Fifteen exact six-suffix comparisons at $5/2,21/8,23/8$ independently integrate both signal tails.
* [critical lines 7–9, 82–99, 201–205](../critical/README.md#L7) imports the identities and clipping signs below $5/2$, with sums instead of quarter-sums and separate constants. Its threshold $C_*$ and [sharp limiting family](../sharp/README.md#L49) are downstream. See [critical_ratio.md](critical_ratio.md) for the scalar, strict profiles and equality at $C_*$. No inference of sharpness from the $5/2$ certificate.

**Replay.** Repository gate and separate core, last-high and rank gates passed. Run `.venv/bin/python3 -B n7/audit/descending7.py --replay tmp/n7/independent_audit`. Fresh `sym01/descending--coefficients` and `pydep02/descending--check` match source set `a37a164e21a633b945c9f61adcefcc2aa332a54b7d58e2369035610402a52244`. The latter uses the hashed rebuild wrapper plus the queued Python dependency. Its numerical scans are diagnostic only.
