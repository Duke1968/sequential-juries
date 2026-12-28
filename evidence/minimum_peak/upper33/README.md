# A certified late strongest voter at 33

**Claim.** At $n=33$, $k=16$, some strict rational profiles make every optimizer place the strongest voter later than position 17. This provides an upper bound on the minimum.

## Strict witness

Put $\eta=2^{-128}$. Multiply every entry below by $\eta$ to obtain the true ability. Subscripts label the two low voters of nearly equal ability.

| Voters | Count | Normalized ability |
|---|---:|---|
| Fillers | 12 | $i\eta^2,\ 1\le i\le12$ |
| $a,d$ | 2 | $5/64,\ 5/64+\eta^2$ |
| $b$ | 1 | $10/64$ |
| $e$ | 1 | $13/64$ |
| $c$ | 1 | $24/64$ |
| Ordinary high | 15 | $1+i\eta^2,\ 1\le i\le15$ |
| Strongest | 1 | $1+\eta$ |

Use $a,b,c$, then all 16 high voters with the strongest in absolute position 18 and the others increasing, then $d,e$, then fillers in increasing order. This fixed order beats every order with the strongest in positions 1 through 17 by more than $2^{-271}$ in reliability.

## Reduction

Take states $\pm1$ with equal priors and conditionally independent signal densities $(1\pm a s)/2$ on $[-1,1]$. Voters publicly name the posterior favorite. At quota 17, the decisive vote agrees with the posterior. With normalized posterior mean $x$ (true mean divided by $\eta$), the score $(2\rho-1)/\eta$ is therefore the expected terminal $|x|$.

First remove the fillers, keep quota 17, stop at quota or exhaustion, and use the limiting update. For voter $h$ in normalized units, an active sign $s=\pm1$ has probability $(1+sx/h)/2$ and produces $x'=(x+sh)/2$. At $|x|\ge h$ the voter copies and $x'=x$. Set $a=d=5/64$ and all highs equal to one. Name the earlier of the two equal copies $a$ and the later $d$. The 21 remaining positions have $21!/(16!\,2!)=1{,}220{,}940$ distinct type orders.

[Integer certificate](certificate.md) proves that the type word $abcU^{16}de$ beats all other types by more than $2^{-24}$ in score. Within this word the derivative for increasing the high at position 18 exceeds all high derivatives through 17 by more than $2^{-12}$. [Transfer to the true profile](transfer.md) makes the conclusion strict over the original 33 voters.

## Reproduction

From this directory run the following, using a C++17 compiler supporting signed 128-bit integers and Python 3 with the standard library. The grid program reads the same list of exceptions checked by the tree program. Compare the [results](check.log).

```sh
c++ -std=c++17 -O3 -ftrapv grid.cpp -o /tmp/peak33-grid
/tmp/peak33-grid < exceptions.txt
python3 -B tree.py
```
