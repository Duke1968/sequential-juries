# Two reversed endings with the strongest third

Normalize to $(x,y,1,w,c,d,e)$, $t=M^2$, with
$$
 1/2<c<d<\min(x,w),\qquad \max(x,w)<y<1,\qquad 0<e<c.
$$
The rank words are $3564120,4563120$. Both are strictly suboptimal. The condition $w<y$ separates them from $3465120$, which can maximize.

## Three tests

The [verifier](verify.cpp) starts comparisons at depth four. From depth seven try the two exchange bounds before the centered comparison.

1. Call the [conditional suffix bound](../secondhigh7/third.md#histories-and-copying) with $b=c/d,\theta=td^2$. Only the score function is reused. Its derivation needs no comparison between $w$ and $d$. After the increasing pair, the strongest voter is active and the fourth voter may copy. The ratio bound is intersected with $b\le1$. Positive lower endpoint for $4(\rho_{\rm swapped}-\rho_{\rm old})/[M(d-c)]$ proves strict improvement. An inconclusive bound proceeds to the other tests.
2. With $d_U-c_L\le1/9$, enclose both fifth and sixth coordinates over $[c_L,d_U]$. Integrate a strict lower bound $\partial_c G-\partial_d G>0$ along the swap, with $G=4(\rho-1/2)/M$.
3. Apply the [centered comparison](../thirdlate7/README.md#proof-by-intervals) using the same seven ranked rivals and three single swaps, fifth with sixth, second with fourth, or first with fourth. The midpoint selects one fixed permutation of the incumbent roles. The unit-strength voter stays fixed at third in all three swaps. All but the final voter remain above half, so the second uses its signal. The derivative evaluator retains the fourth-copy continuation and the last voter's actual ability.

## Replay

Initialize $(x,y,w,c,d,e,t)$ with the five high roles in $[1/2,1]$, $e,t$ in $[0,1]$. Split by eighths of $w$ and halves of $e$. Intersect with the order constraints. Use the largest adverse centered term when available or a longest side weighted by $(5,6,6,5,5,2,3)$. Boxes include both sides of every cut. Scale $2^{-26}$ with outward rounding and signed overflow traps. Guards terminate in failure on any unresolved box.

Run `sh n7/thirdreverse7/run.sh`, optionally with the $w$ eighth index and $e$ half index. All eight products passed in 50,513,165 visits at depth at most 42. The suffix bound closed 11,568,280 leaves and the exchange derivative 1,172,752. Use `diagnostics` for 672 independent rational score checks, 336 directional checks and 336 gradient enclosures. The [conditional audit](../secondhigh7/third_check.py) checks the suffix implementation separately.
