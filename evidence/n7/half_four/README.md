# Four orders when five abilities are at most half the maximum

For $0<a_1<\cdots<a_7<1$ with **$2a_5\le a_7$**, the unrestricted maximum is
$$
 \max\{\rho(3456210),\rho(2456310),\rho(2356410),\rho(3456120)\}.
$$
All four are necessary, even restricting $a_7/a_6<13/8$ and $2a_5<a_7$. Each digit is a zero-based rank. The proof uses interval certificates.

## Proof

If $8a_7\ge13a_6$ use the [ratio theorem](../four_close/README.md). Otherwise normalize by $M=a_7$, so $H=a_6/M>8/13$. The [ten-opening theorem](../seven_twohigh/top.md) gives $(x,y,H,1)$ with $x<y$ for every optimum. Write $a<b<c$ for the unused voters. All five of $x,y,a,b,c$ are at most $1/2$.

The [weak suffix theorem](../suffix_half/README.md) leaves $cba$ and $bca$ for each opening, including when herding is possible. With $K(v,h)=(h+v)/(2+M^2v(h-v))$, put
$$
 r=K(-K(K(-x/2,y),H),1).
$$
The first four votes are active. In particular the second magnitude is at most $3/8$. After a split the third confirmation gives the larger magnitude, so fourth dissent there minimizes the tied input. A tie after opening agreement requires fourth confirmation and hence magnitude at least $1/2$. Thus $r$ is the least tied input, reached on $+--+$ and its reflection. If $b\le r$, [conditional dominance](../suffix/README.md) lets us use $cba$.

1. For $cba$, the [first–sixth exchange](../half_firstd/README.md) excludes $x<b$. Thus at most one unused voter exceeds $x$, so $x,y$ belong to ranks $2,3,4$. This leaves precisely the prefixes $3456,2456,2356$.
2. For $bca$ with $b>r$, the [second–sixth comparison](../half_second/README.md) excludes $y<c$. Hence $y$ is rank 4. If $x>c$, this gives $3456120$.
3. Otherwise $x<c<y$. If $x<b$ or $b/c\ge4/5$, the [promotion bound](../half_firstb/README.md) strictly improves the order by exchanging $x,c$. The only remaining possibility is $b<x<c$ and $b/c<4/5$. This is $2456130$, strictly worse than $2456310$ by the [weighted suffix inequality](../half_middle/README.md).

All replacements compare orders fixed before voting. The two cases at $b/c=4/5$ overlap. This proves sufficiency.

## Equalities

For any maximizing $cba$, an omitted $bca$ can tie only at $b\le r$. An omitted $acb$ must have $a$ copying at every live history. In both cases the descending suffix dominates history by history. Use the [equality table](../four_close/README.md#exact-ties-and-thresholds) at every winning prefix, testing the first row also at $2356$ if needed. The row at $3456$ is redundant since $3456120$ was compared directly. Include any equal reversals of the last pair by testing the signed bias towards the trailer after five votes. This accounts for all ties, including exact threshold inputs.

## Necessity and reproduction

Each row divided by 100000 gives the unique unrestricted winner shown.

| Winner | Numerators in increasing order |
|---|---|
| 3456210 | 1405, 1530, 2922, 4210, 4710, 7769, 10000 |
| 2456310 | 3585, 3658, 4328, 4933, 4995, 7654, 10000 |
| 2356410 | 2722, 2953, 2998, 3749, 3925, 8700, 10000 |
| 3456120 | 2842, 2962, 3004, 3225, 4748, 6790, 10000 |

[The witness verifier](check.py) uses integer lower scores with error strictly below $35/2^{110}$ for all 5,040 orders. It recomputes every possible maximizer with exact fractions and checks the winners separately by joint likelihood. Each witness therefore rules out every smaller universal family in this region. The other tests are diagnostics. Over 70 full scans, 29 with ties, all three selectors return the unrestricted value and the full set of maximizing orders.

Run the following from the project root after the [base checks](../run.sh) for the imported theorems. These commands also run independently.

```sh
for part in half_firstd half_second half_firstb half_middle
do
    sh n7/$part/run.sh || exit 1
done
python3 -B n7/half_four/check.py
```

The four component proofs document the arithmetic and their closed domains. Independent replays passed. Separate reviews covered the sixth and seventh gain secants and clipping, differentiated conditional gains, the opening ratio bounds, and the logic at $b=r$. The finite interval checks remain necessary for this proof.
