# Moving the strongest voter from fourth to third

Write the last three normalized abilities as $(x,1,w)$ with $0<x,w<1$. We prove the strict improvement to $(1,x,w)$, for any two opening abilities in $(0,1)$. Write $A$ for the probability of opening agreement, $U$ for the magnitude upon agreement, $u$ upon disagreement. The [agreement argument](agreement.md) proves $A>(1-A)R$, with $R=\max(1,U/(1-U))$ and $U\le3/4$. Also $u\le1/2$ whenever disagreement has positive probability.

Let $G$ be the conditional gain on agreement and $L$ the conditional loss on disagreement. We show $RG\ge B\ge L$, with
$$
 B=\begin{cases}
 x^2/16+w^2/27,&x<1/2,\\
 (1-x)(1+x+x^2)/(32x),&x\ge1/2.
 \end{cases}\tag{1}
$$
Then $AG-(1-A)L>0$.

## Disagreement

For $x\ge1/2$ use [the small fifth ability argument](smallw.md) and [the large fifth ability argument](largew.md). The former's bound $3(1-x)/32$ suffices since $1+x+x^2\ge3x$.

If $x<1/2$, the new suffix attains at least $(1+u^2)/4$ after the strongest vote. The old suffix attains $(1+\mathbb E k^2)/4$ through vote four, where $k$ is the magnitude after ability $x$. Indeed vote four always acts on a one-vote lead aligned with the posterior. Direct substitution gives
$$
 \mathbb E k^2-u^2=
 \frac{(x^2-u^2)_+(1-tu^2)^2}{(2-tu^2)^2-t^2u^2x^2}\le x^2/4.
$$
The denominator minus $4(1-tu^2)^2$ equals $tu^2(4-3tu^2-tx^2)\ge0$. For each third vote the old fifth-vote gain is $P(-k,1)g(w,K(-k,1))$. Put $d=2-tk(1+k)\le2$, $z=(1-k)/(wd)$. This gain equals $w^2d^2z(1-z)_+^2/16\le w^2/27$. Averaging proves $L\le B$.
