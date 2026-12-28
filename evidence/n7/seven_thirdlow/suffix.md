# Continuation gains with one to three ballots left

Use the [normalization](../sorted_three/README.md) with $M=a_7$, $t=M^2$. For the derivative calculations here scores are four times those in the verifier. Thus $g_h(v)=(h-v)_+^2/h$ is the immediate gain, $p_i$ the probability of sign $i$ and $K_i$ the next magnitude. At $v\ge h$ take $p_+=1$, $K_+=v$, and zero for the unused branch. For $h=0$ take $g_h=0$. The vote lead $m$ of the current posterior favorite becomes $1+im$.

## Last pair

Let $d\ge e$. At 3–2 write $\sigma$ for the sign creating a tie, so $\sigma=-$ for $m=1$, $\sigma=+$ for $m=-1$. The remaining gain
$$
 J_\sigma(v)=g_d(v)+p_\sigma(v,d)g_e(K_\sigma(v,d))
$$
increases weakly with $d,e$ by the [pair theorem](../sorted_three/pair.md). At fixed $v$ it decreases weakly with $t$ for $\sigma=-$, and increases weakly for $\sigma=+$, by the two factors in the last term. Both gains decrease weakly with $v$.

* For $J_-$, [convexity of $2v+J_-$](../sorted_three/slopes.md) and the zero tail of the gain give $-35/16\le J_-'\le0$.
* For $J_+$ use $J_+'\ge-4(1-v/d)$ below $d$ by the [slope bounds](../sorted_three/slopes.md). Put $u=v/d$. The positive term from differentiating $p_+$ is at most $3(1-u)^2/4$ since $K_+\ge v$ and $\partial_v p_+\le3/(4d)$. The other two terms are at most $-2(1-u)$ in sum. Thus $J_+'\le0$. Both gains vanish from $d$ onwards.

## Last triple

Let $c$ act before $d,e$. The remaining gain at four votes is
$$
 \begin{aligned}
 R_0 &= g_c+p_+ J_-(K_+)+p_- J_-(K_-),\\
 R_2 &= g_c+p_- J_+(K_-),\\
 R_{-2} &= g_c+p_+ J_+(K_+).
 \end{aligned}
$$
For $m=0,2$ the gains decrease weakly in $v$ **even when $c<d$**. For $m=-2$ assume $c\ge d$. To verify these claims put $u=v/c$, $T=tc^2$. At $v<c$,
$$
 p_-(-\partial_v K_-)=
 \frac{1-u}{4}\frac{2-T(1+2u-u^2)}{2-Tu(1+u)}
 \le (1-u)/4 .
$$
In the first two rows the derivative of the probability contributes a nonpositive amount, since $p_+$ increases, $K_+\ge K_-$ and $J_-$ decreases. The confirmation derivative is nonpositive. Dissent costs at most $1-u$ by the slope bounds. This is dominated by $g_c'=-2(1-u)$. For the last row $J_+(K_+)\le2c(1-u)^2$ by the [same bounds](../sorted_three/slopes.md), and the probability derivative contributes at most $3(1-u)^2/2$. Continuity and the copying formulas finish the proof.

For $R_0$ take the lower $t$ endpoint for an upper bound and the higher for a lower bound. Indeed $2v+R_0$ is the expectation of the convex function $2s+J_-(s)$ at the two outgoing magnitudes. With increasing $t$ this function falls pointwise and the magnitudes move inward with constant mean. For $R_{-2}$ the gain increases with $t$ by factorwise monotonicity. For $R_2$ bound $p_-$ and $K_-$ at low $t$ for an upper bound but use high $t$ inside $J_+$, reversing both choices for a lower bound.

## Enclosures

For decreasing tails use [monotonicity](../sorted_three/README.md) to lower all three abilities for a lower bound. For an upper bound take $d_U,e_U$ and also $c_U$ if $c_U\ge d_U$, by the [cap theorem](../sorted_three/cap.md). Otherwise keep the $c$ interval and enclose the first two rows directly, putting the most mass on the branch with the larger upper bound. This last case occurs only in the incumbent. All estimates include equality at copying. Bounds at zero ability use the gain formulas or one-sided limits.
