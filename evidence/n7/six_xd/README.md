# The weakest opener when the strongest is fourth and the second strongest third

**Claim.** In normalized units a maximizing six-list of the form $(x,y,z,1,c,d)$ with $x<y<z$, $d<c<z$ requires $x>d$. The [separated rules](../single/README.md) imply this for $z\le8/13$. The remaining cases use computer-assisted comparisons.

## Interval verification

All 12 charts passed in 59,505,915 visits at maximum depth 43. Entries count visited boxes.

| Rank case | Quarter 0 | Quarter 1 | Quarter 2 | Quarter 3 |
|---|---:|---:|---:|---:|
| 0 | 926 | 149,208 | 666,996 | 4,710,076 |
| 1 | 593 | 172,573 | 1,659,011 | 37,028,345 |
| 2 | 41,057 | 495,890 | 2,217,630 | 12,363,610 |

The [driver](run.sh) consolidates the separate rank and chart runs. The [quadratic comparison](small.md) resolves the small-endpoint cases. The count for rank 2, quarter 3 uses the successful rerun with that comparison. The [audit](audit.md) checks the derivation. The [rational tests](check.py) are independent diagnostics.

## 1. Necessary conditions

Suppose $x<d$. Append a sufficiently weak seventh voter by the [weak-voter theorem](../single/README.md). The first vote is informative, so [rank separation](../six_all/README.md) requires $d$ informative. Since $c>d$ it too must be informative. The largest magnitude after three ballots is at most $7/8$. After the strongest it is at least $1/16$ on every live history. Thus $c>1/16$.

Use $K(v,h)=(h+v)/(2+tv(h-v))$, $t=M^2$ in strongest units. Enumerate histories through four with the first vote positive and each subsequent sign $i$ relative to the posterior favorite. Update the margin toward the favorite by $m\mapsto1+im$. Discard unanimity. At magnitude $u\ge c$ the final voter cannot gain. Otherwise its lowest live incoming magnitude is
$$
 \begin{cases}
 K(u,c) &m=-2,\\
 K(-u,c)&m=0,2.
 \end{cases}
$$
For $m=-2$ dissent by $c$ would stop the tally. For $m=0,2$ dissent stays live and gives the lower magnitude. Raise the lower endpoint of $d$ to the smallest of these lower bounds. Include the clipping equality for every box meeting the active side.

## 2. Moving the last voter to the front

When $d\le 2y$ compare $(d,y,z,1,c,x)$ with the incumbent. Take the expected normalized magnitude as score. The second voter may be exactly at the copying threshold, with the dissent mass then zero. The other two ballots before vote five are active.

Write dots for changes divided by $d-x$. The [moment lemma](moment.md) bounds the score secant through ballot four below by $(d+x)m_y m_z/8$, where $m_h=(12-4th^2+t^2h^4)/16$. Indeed the strongest yields expected magnitude $(1+v^2)/2$ at input $v$. Start at $x/2,d/2$ with secant $1/2$. Apply the [fixed-ability secants](../six_thirdx/exchange.md) at $y,z,1$ successively, differencing products as $\dot p\,q+p'\dot q$ with primes for new values.

For each live fourth output with mass $P$ add $P\dot R+\dot P R'$ for future gain $R$ by [weighted recursion](../six_front/README.md#2-propagating-weighted-secants) with the [sixth-ballot change](../six_thirdx/terminal.md). Start its mass-to-output ratio at $P_3D(eu,1)^2/4$, where $P_3,u$ are old mass and magnitude through three and $e$ is the fourth sign.

The [quadratic bound](small.md) uses $d^2-x^2$ and accounts for unanimity and a possible sixth-ballot loss. It is tried before the secant in the middle rank region and in the top quarter of the last region.

## 3. Whole-score comparisons and coverage

Test [stopped scores](../six_positions/bounds.md) with $345621,245631,235641,346521,356421,456321$, also using four ballots of $345621$. Try the [centered comparison](../six_zc/README.md#3-comparing-scores-at-a-common-center) with the first three rivals.

For the center, the chart determines fixed voter identities before the contraction on $d$. Increasing its lower endpoint can put the center outside the prescribed rank order. The needed inequalities still hold. Each surviving lower bound on $d$ is at most the lower endpoint of $c$ because the active input is clipped at $c$. Also if $d\le y$ on the chart, the upper endpoints satisfy $d_U\le y_U$. The lifted midpoint therefore satisfies $d_{\rm mid}/2\le y_{\rm mid}$. Hence even for the rival starting $d,y,z$, the second and third votes stay active, allowing a zero dissent mass at equality. All centered rivals have a decreasing terminal pair. These linear constraints persist on the segment from the center to each point of the chart.

The ranks of $y$ among $y,c,d$ define three charts. In order they have incumbent words $125643,135642,145632$. Start from the unit cube in $(x,y,z,c,d,t)$, restrict to $z\ge8/13$ rounded down, $c\ge1/16$, and each quarter of $c$. Intersect with weak rank constraints and apply §1. Bisect a widest side with weights $(3,4,4,5,4,1)$. Exchanges use $2^{24}$, with exact lifting to $2^{26}$ for the other tests. All divisions round outwards. Signed overflow traps are enabled.

Run `sh n7/six_xd/run.sh`. The [independent audit](audit.md) reviews the bounds and [exact tests](check.py) check eight profiles near the limiting surface and 240 additional inputs.
