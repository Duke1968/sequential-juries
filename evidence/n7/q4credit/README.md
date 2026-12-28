# Two suffixes when the median remaining ability is weak

Fix any ordered first three voters, then the strongest $M$. Let $a_0<b_0<c_0$ remain with $2b_0\le M$. Write $a=a_0/c_0,\ b=b_0/c_0,\ t=c_0^2$ and use units of $c_0$. Put $A=a1b,\ B=b1a,\ E=1ba$.

**Theorem.** At least one of $B,E$ beats $A$ strictly if $a$ is informative after any live history. Otherwise $E$ weakly dominates $A$. Together with [sorting the final pair](../suffix/README.md), two fixed scores suffice. The proof imposes no restrictions on opening ranks.

## Proof

Use the [suffix comparisons and path notation](../q4suffix/README.md). By [spacing](../suffix_all/README.md) it suffices to take $15(b-a)<8(1-a)$. If $r$ is absent or $r\ge a$ use conditional sorting. Otherwise $h\le r<a$, and the [path masses](../suffix_half/paths.md) satisfy $p_h\ge p_r\ge p_R$. Use
$$
 \lambda_l=\left(\frac{5(1-a)}{4(a-l)}-1\right)_+,\qquad
 S_l=U+\lambda_l W.
$$
For every history take $l=r$ in the final sum. This compares fixed orders ex ante.

Set $G(l)=(1-l)C(l)$ with the decreasing step function below, using the right-hand value at a jump.

| Left endpoint | $1/16$ | $3/16$ | $6/16$ | $7/16$ | $8/16$ | $9/16$ | $10/16$ | $11/16$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| $1000 C$ | 80 | 61 | 58 | 55 | 48 | 38 | 20 | 0 |

* The [joint bound](joint.md) gives $p_hS_h(h)+p_JS_h(J)>p_hG(h)$ when $++--$ exists and $J<1$. It charges the potential loss at that tie explicitly. Since both $W$ are nonnegative and $\lambda_h\le\lambda_r$, the same holds with $S_r$. For absent $J$ or $J\ge1$ the ordinary trailer estimate suffices. Other leader-favoring histories have $S_r\ge0$.
* At either informative split tie $l=r,R$, the [tie calculation](../q4suffix/bounds.md) yields $S_l(l)+G(l)>\max(G(l)/2,L(l))$. Here $L$ is the [copy-loss bound](../q4suffix/copy.md) with the new $\lambda$. If $R<a$, interpolate between $U(R)>0$ and $S_R(R)$ to obtain $S_r(R)>-G(R)/2$. The two losses cost at most $p_hG(h)$ by mass and credit ordering.
* For $R\ge a$ the loss there costs at most $p_RL(r)$. Combine this with $S_r(r)>L(r)-G(r)$. The same works for absent $R$ with $p_R=0$.

Thus $\mathbb E S_r>0$. The two score differences have nonnegative coefficients, proving the claim.

## Integer replay

The trailer and tie algebra uses the coefficient only through $k\lambda_l=[5(1-k)/4-k]_+$ with $k=(a-l)/(1-l)$, or the trailer factor $[5/4-k/(1-k)]_+$. [The driver](tie.cpp) selects this coefficient and the table above in the [shared verifier](../q4suffix/verify.cpp). It uses the expanded bounds $h\ge(1/16)/(1-105t/128)$ and $r\ge(1/8)/(1-21t/32)$, including $t b^2\le1/4$. Closed boxes, outward rounding and overflow traps apply throughout.

| Calculation | Visits | Leaves | Depth |
|---|---:|---:|---:|
| Ordinary trailer | 271,599 | 133,662 | 24 |
| Informative ties | 153,548,650 | 76,771,308 | 32 |
| Joint estimate | 22,969,144 | 11,299,382 | 41 |

Run `sh n7/q4credit/tie.sh` and `sh n7/q4credit/joint.sh` from the workspace root. The [history audit](joint_check.py) and [negative example](../q4suffix/obstruction.py) distinguish the corrected inequality from the failed zero claim.
