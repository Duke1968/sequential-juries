# Promoting the sixth voter with five weak abilities

Use units of $M=a_7$, $t=M^2$ and $K(v,h)=(h+v)/(2+tv(h-v))$. Let $H=a_6/M\ge8/13$ and
$$
 0<a<b<c<y\le1/2,\qquad 0<x<c,\qquad
 r=K(-K(K(-x/2,y),H),1).
$$

**Theorem.** If $b>r$ and either $x<b$ or $b/c\ge4/5$, then
$$
 \rho(c,y,H,1,b,x,a)>\rho(x,y,H,1,b,c,a).
$$
Multiply each argument by $M$ to obtain physical abilities. The retained suffix argument below makes no assumption on the order of $a$ and $x$.

If $b\le r$, the descending suffix $cba$ is at least as good as $bca$ by [copying dominance](../suffix/README.md). Indeed $r$ is the least tied magnitude. After opening agreement a tie requires fourth confirmation, giving at least $1/2$. After a split, the third confirmation followed by dissent minimizes the magnitude. Since the split magnitude is at most $1/4$, we have $r\ge3/16$.

**Proof.** Apply the [secant formulas](../first_b_below/README.md) with third ability $H$ and fourth ability one. The [bounds](bounds.md) verify the parameter changes. Three interval traversals show strict gain, including both sides of each panel boundary. This is a computer-assisted result.

| Panel | $X=x/c,\ \beta=b/c$ | Visits | Accepted | Depth |
|---:|---|---:|---:|---:|
| 0 | $X\le\beta$ | 24,611,409 | 12,298,246 | 34 |
| 1 | $X\ge\beta\ge17/20$ | 20,837,102 | 10,417,392 | 38 |
| 2 | $X\ge\beta,\ 4/5\le\beta\le17/20$ | 51,080,377 | 25,519,721 | 55 |

From the project root run `sh n7/half_firstb/run.sh` with optional panel number. The [rational tests](check.py) compare independent likelihood and gain computations on 699 profiles, including 403 strict exchanges and 65 copying equalities.
