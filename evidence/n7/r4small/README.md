# Two scores suffice on two regions with four weak voters

Let $M=a_7$, $L=a_3/M$, $w=a_5/M$, $H=a_6/M$. Suppose $2a_4\le M<2a_5$ and
$$
 (H\le13/16,\ L\le3/16)\qquad\text{or}\qquad
 (w\le2/3,\ L\le9/64).
$$
Then
$$
 \max_{\pi\in S_7}\rho(\pi)=\max\{\rho(3456210),\rho(2456310)\}.
$$

**Proof.** The [44-order reduction](../fortyfour/README.md) excludes the strongest third in either region. Consider seven informative votes. For two weak opening voters, the [direct comparison](bounds.md) applies since at least two of the first, second and sixth abilities are at most $L$ in normalized units.

This leaves $i456$, $i=2,3$. For unused $a<b<c$, each tied magnitude after four is at least
$$
 r=1/2-H/4-w/8\ \ge\ 25/128\ \text{or}\ 1/6,
$$
respectively. Opening agreement requires fourth confirmation to tie. A split leaves magnitude at most $w/2$, hence at most $H/2+w/4$ after three. Fourth dissent leaves at least $r$. Since $b\le L<r$, [sorting](../suffix/README.md) dominates $bca$ strictly when $b$ is informative, by the [3–1 argument](../r4middle/README.md).

For optima with copiers, only $2356410$ remains to exclude among the [six representatives](../six_positions/seven.md) beyond the stated pair. It loses by the same direct comparison since its opening increases. The [selector](../core/select_order.py) restores ties by [interleaving](../six_all/slots.md).

The proof uses interval arithmetic. [Exact checks](checks.md) establish sharpness.
