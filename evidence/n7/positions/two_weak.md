# Exactly two weak voters

Write $M=a_7$. Assume $2a_2\le M<2a_3$. In units of $M$ call a voter
weak at ability $\le1/2$. Thus the weak ranks are $0,1$ and the other
nonmaximal ranks are $2,3,4,5$.

**Six fixed orders suffice, falling to three when $2M\ge3a_6$.**
$$
 \mathcal S=\{3456210,2456310,2356410,3465210,3564210,4563210\}.
$$
Every fully informative maximizing order lies in $\mathcal S$. Outside orders can tie through copying. When fourth is forced retain the first three.

## Removing weak openers

A voter who always copies at live histories is covered by the
[copier reduction](../six_positions/seven.md), with a representative
among the eight. The [position constraints](README.md) require the
strongest third or fourth and force fourth for $2M\ge3a_6$.
At $8M\ge13a_6$, use the [four-order theorem](../four_close/README.md).
Otherwise $\max_{i<7}a_i/M>8/13$.

In the fully informative case use [last-pair sorting](../suffix/README.md)
and the [opening restrictions](openings_seven.md). Positions two through
four already exceed half. Suppose $x$ is weak.

**Strongest third.** Write the order as $(x,y,1,w,c,d,e)$ with $d>e$.
Exactly one of $c,d,e$ is weak. If it is $e$, then the [lower](../q2low/README.md)
and [upper](../q2weak/README.md) proofs, meeting at $w=13/16$, exclude
all 48 words. If it is $c$, then $d>e>1/2$ and [the fifth-voter
comparison](../q2last/README.md) excludes the other 24. An always-copying
fifth voter was already covered.

**Strongest fourth.** Write $(x,y,z,1,c,d,e)$. The [last-three
theorem](final_three.md) forces the weakest remaining voter to act
last. Thus $e\le1/2<c,d$. The following partition uses no assumption
on the order of $x,e$.

| Condition | Words removed | Proof |
|---|---:|---|
| $z<y$ | 24 | [Middle reversal and alternatives](../q2middle/README.md) |
| $y<z<c$ | 8 | [Third and sixth comparisons](../q2promote/README.md) |
| $y<z,\ c<z$ | 16 | [High third voter](../q2down/README.md) |

## Counting the survivors

Take distinct $i,j,k,h$ ranging over ranks $2,3,4,5$.

* Strongest third gives $ij6k$ with suffix $h10$, $1h0$ or $0h1$,
  hence $24\cdot3=72$. The weakest rank can still act fifth.
* Strongest fourth gives $ijk6$ with [increasing first pair](../u7yx/both.md)
  $i<j$ and suffix $h10$ or $1h0$, hence $12\cdot2=24$.

This gives $216-(48+24+24+8+16)=96$ before the final exclusions.

## From 96 to six

| Strongest | Condition | Removed | Proof |
|---|---|---:|---|
| Fourth | suffix $1h0$ | 12 | [Moving a late high voter](../q2late/README.md) |
| Fourth | suffix $h10$, $j>k$ | 8 | [Middle reversal](../q2early/README.md#decreasing-middle-pair) |
| Fourth | $2346510$ | 1 | [Third–fifth comparison](../q2early/README.md) |
| Third | suffix $1h0$ or $0h1$ | 48 | [Lower](../q2sixlow/README.md) and [upper](../q2sixhigh/README.md) fourth ability, meeting at $7/8$ |
| Third | suffix $h10$, $i>j$ | 12 | [Opening reversal and alternatives](../q2open/README.md) |
| Third | suffix $h10$, $i<j<k$, $i<h$ | 3 | [Exchange ballots three and four](../q2top/README.md) |
| Third | suffix $h10$, $i<j$, $k<j$, $\min(i,k)<h$ | 6 | [Lower range and $k<i$](../q2third/README.md), [upper range with $i<k$](../q2swap/README.md) |

For the strongest fourth the surviving ranks satisfy $i<j<k$ and $h<k$, so $k=5$. For the strongest third, $i<j$ and $h<\min(i,k)$ force $h=2$. These give the first and last three words of $\mathcal S$ respectively. This is precisely the [six-list family](../six_positions/seven.md) with a final zero. Thus deletion and slot expansion cover the entire copier case, including threshold ties.

The comparisons use integer interval certificates. Each linked report includes replay instructions. The conclusion covers all strict real abilities on this domain. It does not assert that each of the six can win here.

Run `python3 -B n7/positions/two_weak.py` for a separate audit against
all 5,040 permutations at 115 rational profiles. It checks the two
filters, the short selector and exact tie recovery, with half-ability equalities included. Three unique winners are $3456210$ at $(1,6,7,10,11,12,13)/19$, $2456310$ at $(1,4,6,7,8,9,10)/20$ and $2356410$ at $(1,8,9,13,14,15,17)/34$.

## Limit of a further opening exchange

On $(49800,49938,50009,50011,56249,99995,100000)/10^6$, reversing
the first two voters of $3264150$ loses more than $29/10^9$, yet
$3456210$ beats it by more than $37/10^4$. The [audit](two_weak.py)
checks both inequalities by rational integration. This obstruction
concerns an attempted local exchange in the remaining list.
