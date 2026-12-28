# Opening and uniform ties

[Independent exact checker](weak_ties.py). Use units $p=a_6$, $C=a_7/p$, $H=a_5/p$, $Q=a_4/p$, $t=p^2$. The upper-scale and clipping arguments are given in [small openings](small_caps.md). This proof does not require the older multi-case fourth-ability criterion.

### Before fixing the prefix

For $C\ge7/4$, if all three preceding abilities are at most $5/8$, then $v\le35/64$. Lower scale to zero for an unrestricted upper score. Both $(C\pm v)/2$ exceed $1/2$. By the gain chord, lowering $C$ to $7/4$ raises that upper score. If $H$ occurs in front, cap the opening by a permutation of $(\min(H,5/8),w,w)$ and the suffix by $(1,Q,Q)$ in any order. Otherwise use $(w,w,w)$ and permutations of $(1,H,Q)$, $w=\min(Q,5/8)$. Last-pair sorting is weak. Apply the single-voter [moment slope](moment.md) twice to obtain the ADO lower score $(1+\beta H^2+\beta^2 Q^2)/4$ with $\beta=27/40$. This exclusion and the small pair bound are available before the ordered opening theorem.

### After fixing the prefix

Assume the prefix $x<y,1,C$ and $8C\ge4+2H+17Q$. If $y=H$, dissent by $C$ leaves magnitude at least $(C-1/2-H/4-Q/8)/2\ge Q$. Since $H$ has voted, the remaining abilities are at most $Q$. The suffix copies. Four-rank replacement forces $x=Q$. If $y\le Q$, put $\delta=H-Q$ and $i=(C-1/2-3Q/8)/2\ge Q+\delta/8$. Only $H$ can initiate learning. If $H\le i$, all copy and the same rank argument applies.

* For $\delta\le Q/16$ any nonunanimous triple yields at most $1/2+Q/4$ before $C$, so even dissent leaves more than $H$. After unanimity only dissent is live. Before $H$ any copies support the trailer, leaving the old leader on three votes. Dissent by $H$ stops, confirmation leaves at least $Q$. For $k=K(-u,C)<H$ the entire remaining score gain is bounded by $kD^2(H-k)^2/(4H)\le\delta^2$. To bound the cost of omitting $H$ from the opening, write $Y=y^2$ and $U,m$ for the confirmation and dissent magnitudes at the second vote. At fixed opener $v=x/2<y/2$, both magnitudes increase with $Y$. The adverse probability term satisfies $|P_Y|(U^2-m^2)\le v(yv)/(4y^3)\le1/16$ using $U\le(y+v)/2,\ m\ge(y-v)/2$. Even the looser $1/8$ with moment slope range $[(3-t)/4,(3+9t/16)/4]$ gives derivative at least $(3-t)(1-t/4)/16-25t/512>.129$ on $t\le64/169$. Raising $y$ to $H$ gains more than $.129(H^2-Q^2)\ge.129\cdot33\delta^2$.
* Otherwise move $H$ immediately after $C$. Prior suffix voters copy and may be used later without loss in the unrestricted comparison. Raise other abilities to form $Q,Q,1,C,H,Q,Q$. On $Q\in[q,r]$ require $H\ge17q/16$, $H\ge(C_{\min}-1/2)/2-3r/16$ and use $c=\max(C_{\min},(4+2H_{\min}+17q)/8)$. For $C_{\min}=13/8$ and $C\le7/4$ use [Joint](small_caps.md), keeping both signs even below $1/2$. For $C_{\min}=7/4$ use the exact joint tree, with $q\le Q<16/17$. Require $c\ge3/2+3r/8$ before lowering $C$ since $\partial_C[(C+v)D(v,C)(1-K(v,C))]=2(1-C-v+tCv)\le0$ for either sign whenever $C\ge1+|v|$. The gain chord now applies. The lower moment uses $q,H_{\min},1$ at upper scale.

Equality is included throughout. For the converse fix $C,H,Q$ violating the test. As $p\downarrow0$ and the lowest three approach $Q$ from below, the first dissent on $+++-$ in $3456$ has limiting magnitude below $Q$. A weakest confirmation also leaves less than $Q$, on a positive-mass 3–2 history. Strict last-pair sorting separates $3456021$ from $3456012$ for interior profiles close enough. This proves necessity for the **uniform** criterion. Taking suprema over the strict intermediate ranks gives the fourth and fifth ability projections.

### Tree reconstruction

Integrate each normalized signal interval using mass $L+tvJ$ and bias numerator $vL+J$, $L=(1\pm v/b)/2,\ J=\pm b(1-v^2/b^2)/4$. Evaluate the full unrestricted terminal score $2C\,\mathbb E|v_{\rm end}|-C^2$ directly. Independently generate every box and then compare the visited sets to fresh calls of the three original routines extracted from the pinned archive. The older [fourth projection](../weakfive/fourth_below.md) uses $C\le2$, $Q\le10/17$, $H\ge(1+7q)/8$ and $c\ge(6+17q)/8$. Linking the lower and upper scale endpoints to the same box is essential. The independent evaluator also reproduces the original obstruction to the unlinked estimate.

| Certificate | Nodes | Positive leaves | Depth |
|---|---:|---:|---:|
| small_open/verify | 153 | 77 | 20 |
| weakfive/fourth_below | 825 | 413 | 15 |
| weakfive/joint | 12,501 | 6,251 | 22 |

All three reconstructed trees have zero empty leaves. The initial diagnostic used a mutable source box as a set key. The corrected trace normalizes the outer sequence to a tuple.
