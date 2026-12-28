# Two suffixes when the strongest acts fourth and the rest are weak

**Theorem.** Fix any ordered first three voters, then the strongest $M=a_7$. If the remaining abilities are $ca<cb<c\le M/2$, a best completion is either $E=(c,cb,ca)$ or $B=(cb,c,ca)$. The alternative $A=(ca,c,cb)$ loses strictly if its first voter ever uses the signal on a live history.

**Proof.** Work in units of $c$, with $t=c^2$. By [last-pair sorting](../suffix/README.md) it suffices to exclude $A$. By [spacing](../suffix_all/README.md) assume $15b<7a+8$. Write $V$ for conditional correctness divided by $c$ and
$$
 U=\frac{V(B)-V(A)}{b-a},\quad W=\frac{V(E)-V(A)}{1-a},
 \qquad \lambda_l=\left(\frac{6(1-a)}{5(a-l)}-1\right)_+ \quad (l<a).
$$

Use the [path identities](paths.md). Unless the split tie $r<a$ occurs with positive mass, $E$ dominates $A$ on all ties and 3–1 histories, strictly when the first voter of $A$ is informative. Otherwise set $S=U+\lambda_r W$ **before voting**.

* At the trailer-favored history $h$, $S>G(h)$ by the [conditional checks](bounds.md). Other 3–1 histories have $U,W\ge0$.
* At $r$, $S>L(r)-G(r)$, where $L(r)\ge0$ bounds a possible loss at the second split tie $R$. If $R<a$, interpolate the positive bounds for $U$ and $U+\lambda_R W$ using $\lambda_r\le\lambda_R$. Otherwise apply the [copying bound](copy.md).
* The other tie and unanimity contribute zero.

As $G$ decreases, $h\le r$ and $p_h\ge p_r\ge p_R$, the total is strictly positive. Thus at least one fixed alternative wins.

**Consequence.** For $2a_5\le a_7$ the [ten openings](../seven_twohigh/top.md) require only **20 scores**. To restore $A$ from a winning $E$, test the copying equalities in [suffix_ties](../core/select_order.py) before expanding reversed final pairs. The proof is computer-assisted. Run `sh n7/suffix_half/run.sh` from the project root.
