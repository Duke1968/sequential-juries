# Strongest fifth after a strong fourth and an informative agreement

**Theorem.** Normalize by the maximum $M$ and set $t=M^2$. Let $u$ denote the magnitude after agreement of the first two votes. If $u\ge1/4$ and $b\ge3/4$, then the fixed change
$$
 (x,y,z,b,1,c,d)\longrightarrow(x,y,z,1,b,\max(c,d),\min(c,d))
$$
strictly improves the probability of majority correctness. The proof uses integer interval arithmetic.

Sort $c\ge d$ first by the [last-pair lemma](../suffix/README.md). Use the [posterior updates](../seven_latest/certificate.md). All gains below are differences in expected final normalized posterior magnitude divided by $\delta=1-b>0$. Correctness differences are obtained by multiplying by $M\delta/2$.

**Why the opening matters.** With increasing abilities $(1,20,400,3200,6000,7500,10000)/100000$, $0125643$ beats $0126543$ by more than $1/10000$ despite all seven voters being informative. Replacing the third voter by the old fourth in $0156432$ improves on the incumbent. The [exact tests](check.py) verify the same rankings at fourth abilities $8000,9000,9900$ in the numerator.

## Two conditional inequalities

Let $P$ denote opening agreement probability and $s$ the split magnitude. Then $1/4\le u\le3/4$, $P\ge\max(u,1/2)$ and
$$
 \frac{1-P}{P}\le\frac{s}{u},\qquad s\le\min(u,1/2).
$$
Indeed at an active second ballot use $P_i=K_iD_i^2/(4y)$ and $D_+\ge2\ge D_-$. On a copy take $P=1$ and $s=0$.

Use $A(v),B(v),C(v)$ for the gains at magnitude $v$ after three votes, according to the signed margin toward the posterior favorite.

| Margin | Symbol | Range of $v$ |
|---:|---|---|
| $1$ | $A$ | $[0,3/4]$ |
| $-1$ | $B$ | $[0,1/2]$ |
| $3$ | $C$ | $[0,7/8]$ |

These ranges follow from the opening split or agreement and the third-vote updates. Let $p,r,w$ be the confirmation probability and the two posterior magnitudes at the third voter after opening agreement. The conditional gain there is $I=pC(r)+(1-p)B(w)$. After an opening split let $V$ denote the magnitude left by the third voter, so $J=\mathbb E A(V)$ is the conditional gain.

The [effects checker](effects.cpp) gives uniform bounds $A\ge-\alpha$ and $B\ge-\beta$ in the charts below, with $v^2/8$ added to each bound in chart zero. All charts have $b\in[3/4,1]$ and $0\le t\le1$ unless restricted further. The endpoint $b=1$ encloses limiting secants.

| Chart | $c$ | Extra conditions | $\alpha$ | $\beta$ |
|---:|---|---|---:|---:|
| 0 | $[0,5/8]$ | none | .128 | .128 |
| 1 | $[5/8,13/16]$ | none | .100 | .130 |
| 2 | $[13/16,7/8]$ | none | .101 | .130 |
| 3 | $[7/8,1]$ | $t\ge1/2$ | .102 | .130 |
| 4 | $[7/8,1]$ | $t\le1/2,\ b\ge13/16$ | .108 | .130 |
| 5 | $[7/8,1]$ | $t\le1/2,\ b\le13/16$ | .112 | .130 |

Put $h=\min(u,1-u)$. Then $(1-P)u/P\le\min(s,h)$. In chart zero, the [moment formula](../seven_halffifth/README.md#the-second-moment-cost) gives $\mathbb E V^2\ge z^2/4+s^2/2$ even on copying. The function $a\mapsto a[\alpha-(z^2/4+a^2/2)/8]$ increases through $a=1/2$. Therefore
$$
 -\frac{1-P}P uJ\le
 \begin{cases}
 h[\alpha-(z^2/4+h^2/2)/8],&\text{chart zero},\\
 h\alpha,&\text{otherwise}.
 \end{cases}
$$
For $s\le h$ use that monotonicity, and for $s>h$ use the decreasing bracket. The [combination checker](combine.cpp) proves that $uI$ strictly exceeds the applicable right side, using the lower bound on $B(w)$ and the [unanimous-history estimate](secants.md). Thus $PI+(1-P)J>0$ in every case, including deterministic opening agreement.

The [certificate and reproduction commands](secants.md#4-verification) cover all six charts.
