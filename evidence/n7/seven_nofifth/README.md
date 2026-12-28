# The strongest voter never votes fifth

**Theorem.** For $0<a_1<\cdots<a_7<1$, equal priors and conditionally independent linear signals, every fixed honest voting order with $a_7$ fifth loses strictly to another fixed order. This includes ties in optimal reliability and all copying thresholds.

Normalize by $M=a_7$, write $t=M^2$, and let the incumbent be $(x,y,z,b,1,c,d)$. Assume $c>d$ by the [last-pair lemma](../suffix/README.md). Sorting the pair first can only improve the incumbent. With $a=x/2$, put
$$
 u=\begin{cases}
 a,& y\le a,\\
 (y+a)/(2+ta(y-a)),&y>a.
 \end{cases}
$$
This is the magnitude of the normalized posterior bias after opening agreement. It is known before voting.

Apply the first applicable row. Every comparison is strict. The notation $\downarrow$ means descending order.

| Condition | Improving comparison | Proof |
|---|---|---|
| $M/a_6\ge6/5$ | ADO | [Large ratio](../late_lower/fifth.md) |
| $b\le9/16$ or $(b\le3/4,\ z\le3/8)$ | $x,y,\max(z,b),1,\downarrow(\min(z,b),c,d)$ | [Promotion](../seven_halffifth/README.md) |
| $u\le1/4$ | Better of two five-vote prefixes, completed arbitrarily | [Opening pair](../seven_smallpair/README.md) |
| $b\le3/4$ | $x,y,z,1,\downarrow(b,c,d)$ | [Middle fourth ability](../seven_midfifth/README.md) |
| Otherwise | $x,y,z,1,b,c,d$ | [Strong fourth ability](../seven_highfifth/README.md) |

The residual after the first two rows has $b>9/16$ and either $b>3/4$ or $z>3/8$. This is exactly covered by the last three rows. None of the choices depend on the observed votes. This proves the assertion subject to the finite calculations in the linked lemmas.

## Why the opening must sometimes change

In zero-based ranks at $(1,20,70,350,620,920,1000)/1100$, the order $0145632$ is informative at every position on some live history. It beats all 144 orders retaining voters 0 and 1 among the first three with 6 fourth. The best of those orders, $0146532$, loses by more than $1/5000$. ADO beats the incumbent by more than $1/100$. The [rational check](obstructions.py) verifies scores independently by gains and joint likelihoods. This example motivates the third row, which can replace both opening voters.

## Reproduction

From the project root, `sh n7/seven_nofifth/run.sh` verifies the last three rows and the counterexamples. It compiles the five integer traversals with signed overflow traps. The [full driver](../run.sh) also calls the prerequisite checks for the first two rows. The proof is computer-assisted. Rational tests are independent diagnostics.
