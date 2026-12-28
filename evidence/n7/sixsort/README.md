# Sorting the opening triple through six observations

**Theorem.** In the [six-observation problem](../twofold/README.md) normalize abilities and biases by $p=a_6$, and put $C=a_7/p\ge2$, $t=p^2$. Fix distinct abilities in the order $x,y,z,C,c,d$ with $0<d<c\le1$. Assume
$$
 \text{at least two of }x,y,z\text{ are at least }13/20.
$$
Replacing the opening triple by its increasing rearrangement strictly improves expected correctness unless it was already increasing. There is **no lower bound on the smallest opening ability**. The objective stops at four votes for either side or the end of the list, using the posterior favorite there.

The proof uses [scalar derivative and value bounds](tails.md), integer coefficient tests and 66 dyadic boxes in the copying case. Run [verify.py](verify.py) with SymPy to check the finite calculations. The [rational diagnostics](check.py) test individual profiles separately.

Section 1 covers the whole domain. Sections 2–3 handle $z\ge13/20$, allowing either first voter to be arbitrarily weak. The [weak third-voter proof](small.md) treats $z<13/20$ by extending the first-pair argument and distinguishing [copying on agreement](weak.md) from an informative third vote.

## 1. The two continuations

For an informative vote write
$$
 D(v,b)=2+tv(b-v),\quad K(v,b)=(b+v)/D(v,b),\quad P(v,b)=(b+v)D(v,b)/(4b).
$$
At $|v|\ge b$ copy. Write $T_b$ for taking the expected value after one observation. The strongest always acts. Its confirmation leaves magnitude at least $C/2\ge1$. Thus the objective is $1/2+p(C/4+W/(4C))$, where $W$ is the expected value after the initial triple, using
$$
 u^2+H_i(u)
$$
at resulting magnitude $u$. Use $i=0$ for three unanimous votes, $i=1$ for opening agreement and third-vote dissent, and $i=2$ for an opening split. The [tail formulas](tails.md) follow because after dissent by $C$ the tally is respectively 3–1 favoring the trailer, 3–1 favoring the leader, or 2–2. Vote six then occurs only on confirmation by $c$, only on dissent by $c$, or on both outcomes, respectively.

From an initial pair of agreeing votes let the continuation for $W$ be $A(v)$ at posterior magnitude $v$. On a split let it be $E(v)$. By [convexity of the two-vote continuations](../sixstrong/trio.md) $A$ is convex on nonnegative biases, $E$ is even convex strictly increasing on positive biases and $A\le E$. Indeed in physical units $pC\ge2pc$, so $R=pC/2\ge pd$ and $pc\le\theta(pC)$ there. These continuation arguments do not require any omitted voter. The split continuation is unstopped, with
$$
 E(v)=T_z(u^2+H_2(u))(v).
$$

## 2. Sorting the first pair

Let $Y$ and $XY$ be the two abilities, $0<X<1$. Write $U,m$ for the agreeing and split magnitudes of the ascending pair in units of $Y$, with agreement mass $P$. Write $v,d_0,Q$ for the same quantities after the descending pair. For $X>1/2$ use the [opening weights](../moment/README.md)
$$
 \delta=Q-P>0,\quad a=(Qv-PU)/\delta,\qquad R_0=(1-Q)/\delta.
$$
Convexity of $A$ bounds the improvement divided by $\delta$ below by
$$
 E(Ym)-E(Ya)+R_0[E(Ym)-E(Yd_0)] .
$$
For $X\le1/2$ the same Jensen argument holds with $Q=1,v=1/2,R_0=0$. In this case $m>a$ because $PU+(1-P)m=1/2+X^2/8>1/2$. Also $a>0$ since $PU=(1+X/2)^2/4<1/2$. This proves strictness for this range without any slope condition on $A$.

In the remaining range $m>d_0$, so it suffices to treat $m<a$. We have $a\le2/5$, $X>1/\sqrt2$, $m\ge1/4$, $m+d_0\ge(1+X)/4$ and
$$
 R_0(m^2-d_0^2)\ge6m(a-m)\ge (12/5)(a^2-m^2).
$$
These follow from the same opening weights, with $tY^2\le1/4$ so $a\le3/(8-2tY^2)$ and $a/m\le3/2$.

For $0\le v\le2/5$ we have $v<z$. Put $r=K(v,z),s=K(-v,z),P=P(v,z),Q=1-P$. The [two-vote derivative calculation](../topfive/README.md) gives $Q|s'|\le(1-v/z)/4$ and $P'(r-s)+Pr'=v/z+Q|s'|$. Since $s\le1/2$, $r\le7/10$, the tail derivative bounds yield
$$
 -.0725+.0525v/z\le (T_z H_2)'(v)\le .0675+.2025v/z .
$$
Indeed use $-.02\le H_2'\le.27$ throughout $[s,r]$ and $0\le H_2'(s)\le.27$. For $T_z(u^2)$ the slopes in $v^2$ lie in $[11/16,.76]$ by the [moment formula](../moment/README.md), since $tv^2\le.04$.

Consequently the two secant slopes of $E$ in squared argument satisfy
$$
 L_{d_0,m}\ge11/16+.02625/z-.0725/[Y(m+d_0)],\qquad
 L_{m,a}\le.76+.10125/z+.0675/[Y(m+a)].
$$
They obey $(12/5)L_{d_0,m}>L_{m,a}$. Substitute $Y,z\ge.65$ into their difference. For $X\ge.8$ use $m+d_0\ge.45$ and $m+a\ge.5$. Otherwise use $m+d_0>.425$ and $m+a\ge.6$ since $m\ge(2-X)/4$. This proves the opening-pair comparison.

## 3. Moving the largest opening voter to third

Now take $x<y$ and $z<y$. If $z>K(x/2,y)$, the [middle exchange](middle.md) strictly improves value by moving $y$ to third. Sorting the first pair again if necessary preserves the hypotheses and completes this case.

Suppose instead $z\le K(x/2,y)$. Divide by $y$ temporarily, writing $X=x/y$, $w=z/y$, $T=ty^2$. Then $.6\le X\le1$, $.65\le w\le.75$ and $K(X/2,1)\ge w$, using parameter $T$. Compare
$$
 (X,1,w)\quad\text{to}\quad (\min(X,w),\max(X,w),1).
$$
The second moment after the original order exceeds the two-vote moment by at most $w^2/16$. Indeed only a split contributes and the [rotation estimate](../four_rotation/README.md) gives $4P(-X/2,1)(1-K(-X/2,1)^2/w^2)_+\le1$. Inserting $w$ before $X,1$ raises the moment by at least $((3-T)/4)^2 w^2/4$ by applying Jensen and the [moment slope bound](../moment/README.md) twice. Sorting the first two further cannot hurt this moment. Thus the new minus old second moment in units of $y^2$ is at least
$$
 w^2[(3-T)^2-4]/64 .
$$

In order, consider unanimous votes, a split followed by confirmation and a split followed by dissent. Write $V=(A,B,E_0)$ and $U$ for the old and new magnitudes in these units, and $p_i,q_i$ for their respective probabilities. There is no old fourth history, since vote three copies after agreement. The additional new history contributes nonnegative tail value.

The [dyadic check](verify.py) proves $U_i>V_i$ in all three cases and
$$
 \sum_i(p_i-q_i)_+ H_i^* <5w^2/64,\qquad
 H^*=\left(\tfrac5{16}A^2(1-13A/(40w)),\quad \tfrac{125w}{312}B,\quad \tfrac{125w}{312}E_0\right).
$$
Here $(1-2t)H_i^*$ bounds the old tail value divided by $y^2$, since $y\ge.65/w$. Retain the common mass on each paired history. Increasing the magnitude only helps except possibly on split followed by confirmation, only when $t>1/5$, and only beyond magnitude $2/3$. The largest split confirmation is at most $3/4$, so its possible loss in units of $y^2$ is at most $1/(64\cdot12y^2)$. For $t\le1/5$, the moment bound covers the weight loss since $(3-T)^2-4\ge5(1-2t)$. For $t>1/5$ the remaining margin is at least $4tw^2/64>1/(64\cdot12y^2)$ since $wy\ge.65$. This completes the sorting proof.

For the dyadic check, given first three abilities $i,j,k$ put $R=K(i/2,j),S=K(-i/2,j),P=P(i/2,j),Q=P(S,k)$. The three magnitudes are $K(R,k),K(S,k),K(-S,k)$ with masses $P P(R,k),(1-P)Q,(1-P)(1-Q)$. For the old agreement branch replace the magnitude by $R$ and its mass by $P$. Use these formulas on the box for $X,w,T$ above, skipping boxes with $K(X/2,1)<w$ throughout. Round operations outwards to multiples of $2^{-60}$. If the signs are unresolved, bisect the variable with largest width weighted respectively by $1,2,1/2$ and recurse.
