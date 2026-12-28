# Excluding 2456130 by two comparisons

**Theorem.** If $2a_4\le M=a_7<2a_5$, an optimum with seven informative ballots cannot be $2456130$. It suffices to keep $2456310,3456210,3456120$ among prefixes $i456$. Other completions can tie through copying.

For $13a_6\le8M$ use the strict comparisons at prefix $2456$ in the [four-order proof](../four_close/README.md) and its [larger-ratio case](../four/README.md). There a tied $2456130$ requires the fifth voter to copy throughout.

Otherwise divide by $M$, and write the order as $(x,y,H,1,b,c,a)$ with $a<b<x<c\le1/2<y<H$, $t=M^2$, $B=b/c$. At the least tied magnitude $r_0$ after four votes, if $b\le r_0$ then [sorting](../suffix/README.md) suffices, strictly if $b$ is informative. Assume $b>r_0$.

| Conditions | Cutoff |
|---|---:|
| $t\ge1/2$ or $(y\ge4/5,\ H\ge9/10)$ | $83/100$ |
| $t\le1/4,\ H\le3/4$ | $88/100$ |
| Otherwise | $85/100$ |

At or below the cutoff, [sorting](sorting.md) gives $2456310$. At or above it, [promoting voter six](../r4lastpromote/README.md) gives $3456120$. Both improve strictly wherever applied. Each comparison chooses a fixed rival before any votes. [Examples](../fortyfour/rivals.md) show why each alone fails.

The [previous table](../fortyfour/README.md) supplies the remaining exclusions. The proof uses computer-assisted bounds.
