# Exactly one weak voter

Write $M=a_7$, $2a_1\le M<2a_2$. The [full rank theorem](../EIGHT_ORDERS.md) leaves seven representatives, three when $2M\ge3a_6$. As an intermediate step, for zero-based ranks the following 120 words contain a maximizer:
$$
 ijk6hl0,\quad ij6khl0,\qquad
 (i,j,k,h,l)\text{ a permutation of }(1,2,3,4,5),\quad i<j .
$$
If $2M\ge3a_6$ only the first 60 are needed. For $8M\ge13a_6$ use the [four-order theorem](../four_close/README.md). All optimal fully informative words satisfy the displayed restrictions. The [six-list theorem](../six_positions/seven.md) places all copier representatives in the same pool and [slot expansion](../six_all/slots.md) restores their tied placements.

For the fully informative case use the [opening restrictions](openings_seven.md). The strongest voter acts third or fourth. Voters two, three and four exceed half, and the final pair decreases. The following exclusions partition the earlier 400 words.

| Strongest | Additional restriction on the word being removed | Removed | Proof |
|---|---|---:|---|
| Third | Rank 0 opens | 60 | [High suffix](../q1third/README.md) |
| Third | Rank 0 is fifth | 60 | [Suffix comparison and fixed rivals](../q1fifth/README.md) |
| Third | Rank 0 last, opening decreases | 60 | [Opening reversal and alternatives](../q1down/README.md) |
| Fourth | Rank 0 opens | 40 | [First–last and middle exchanges](../q1four/README.md) |
| Fourth | Rank 0 last, opening decreases | 60 | [Opening reversal and alternatives](../q1open/README.md) |

When the strongest acts fourth, [the weakest remaining voter must go last](final_three.md), so rank 0 cannot act fifth in this case. At this stage the count at each position is $5!/2=60$. The linked proofs use exhaustive integer intervals. The [rank audit](one_weak.py) checks the final seven words, the selector and full tie recovery against all 5,040 scores on 112 rational profiles, including the half-ability boundary.
