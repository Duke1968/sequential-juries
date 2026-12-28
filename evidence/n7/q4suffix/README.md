# A high voter remaining after the strongest

The [general two-suffix theorem](../q4credit/README.md) now covers every prefix. The argument below gives an independent proof in the indicated cases and supplies the path estimates used there.

**Theorem.** Let the strongest voter of ability $M$ act fourth. Suppose the remaining physical abilities $a_0<b_0<c_0$ satisfy $2b_0\le M$. For this fixed prefix compare
$$
 A=a_0c_0b_0,\qquad B=b_0c_0a_0,\qquad E=c_0b_0a_0.
$$
Let $J$ denote the magnitude at $++--$ in units of $c_0$, identifying reflected histories. Assume any one of these conditions.

* $++--$ is absent or $J\ge1$.
* In units of $M$ the prefix is $(x,y,z,1)$ with $x,y\le1/2<z$ and $\max(z,c_0/M)\ge8/13$.
* The first suffix voter copies on every tie after four.

Then an informative fifth voter in $A$ implies strict improvement by $B$ or $E$. Otherwise $E$ weakly dominates $A$. For four weak voters the [strong-second comparison](../t4y/README.md) covers the outstanding $A$ with only voter two high among the opening three, and [the opener theorem](../q4opener/README.md) excludes a sole high opener.

**Correction.** The earlier fixed-prefix proof dropped the contribution of $++--$ whenever $J\ge b$. At $(15,20,60,80,37,53,39)/100$ this contribution is [strictly negative](obstruction.py). We restrict the fixed-prefix conclusion here. The separate strong-second comparison changes the prefix.

**Proof.** Use units of $c_0$, with $a=a_0/c_0,\ b=b_0/c_0,\ t=c_0^2$, so $tb^2\le1/4$. On each history write $V$ for conditional correctness divided by $c_0$, and put
$$
 U=\frac{V(B)-V(A)}{b-a},\quad W=\frac{V(E)-V(A)}{1-a},\quad
 \lambda_l=\left(\frac{6(1-a)}{5(a-l)}-1\right)_+\quad(l<a).
$$
By [spacing](../suffix_all/README.md) assume $(b-a)/(1-a)<8/15$. The same result gives $U>0$ on ties with magnitude below $a$. On a 3–1 history favoring the leader $U,W\ge0$, and on any 3–1 history $W\ge0$ by [suffix sorting](../suffix/README.md).

## History constraints

Use the [four labeled histories and mass comparison](../suffix_half/paths.md). In our units their magnitudes satisfy $h\le r\le R$, with $h$ favoring the trailer, $r,R$ the ties after opening disagreement and $J$ the tie after opening agreement. Omit absent histories. We have $J\ge M/(2c_0)\ge b$, so $a,b$ copy there. If $J\ge1$, all copy. Otherwise dissent by the unit voter can leave the last vote live. The cited mass argument depends only on the first four voters and yields $p_h\ge p_r\ge p_R$.

Temporarily use units of $M$. Opening agreement and disagreement leave at most $3/4$ and $1/2$. Since an active confirmation is at most the mean of its input and ability, after voter three the upper bounds are $7/8$ and $3/4$, also valid for copying or dissent. By monotonicity of dissent at four, $M\ge c_0$ and $M^2\ge t$, returning to units of $c_0$ gives
$$
 h\ge\frac{1/16}{1-105t/128},\qquad
 r\ge\frac{1/8}{1-21t/32}.
$$

If $r$ is absent or $r\ge a$, $a$ copies on all ties, and $E$ dominates $A$ by [conditional suffix sorting](../suffix/README.md), strictly if $a$ is informative on a 3–1 history. In all other cases $h\le r<a$.

## One fixed mixture

Take $S=U+\lambda_rW$ on every history. When $J<1$ is present in this case, the [paired-history argument](../t4leader/README.md) proves that $++-+$ and $++--$ together contribute nonnegatively. All other leader-favoring 3–1 histories contribute nonnegatively individually.

Define $G(l)=(1-l)C(l)$ with decreasing step heights

| Left endpoint | $1/16$ | $4/16$ | $5/16$ | $6/16$ | $7/16$ | $8/16$ | $9/16$ | $10/16$ | $11/16$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $1000 C$ | 85 | 78 | 73 | 65 | 55 | 45 | 34 | 20 | 0 |

The [interval proof](bounds.md) gives the following two bounds.
* At $h$, $U+\lambda_hW>G(h)$, hence $S>G(h)$.
* At each informative tie $l\in\{r,R\}$,
$$
 U+\lambda_l W+G(l)>\max(G(l)/2,L(l)),
$$
where the [copy loss](copy.md) ensures $S(R)\ge-L(r)$ if $R\ge a$.

If $R<a$, interpolate from $U(R)>0$ to the second bound using $\lambda_r\le\lambda_R$, obtaining $S(R)>-G(R)/2$. As $G$ decreases, $p_h\ge p_r\ge p_R$ pays for both possible losses. If $R$ copies in $A$ or is absent, its contribution is at least $-p_R L(r)$ and the bound at $r$ suffices. In either case the expectation of $S$ is strictly positive. Its weights on the two fixed score differences are nonnegative, proving the claim.
