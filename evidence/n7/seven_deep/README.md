# A stronger restriction when the strongest voter is second

Let $M=a_7$, $t=M^2$, scale abilities and absolute posterior biases by $M$, and put
$$
K(v,h)=\frac{h+v}{2+tv(h-v)},\qquad
U=K(x/2,1),\quad V=K(-x/2,1).
$$

**Theorem.** Suppose the opening of a [canonical optimizer](../opening/README.md) is $(x,1,z,w)$ in these units. Then
$$
z>U+1/16\ge 9/16,\qquad w>K(-U,z)>1/32.
$$
The [six-vote exclusion](../six_second/README.md) implies that any such optimizer must in fact have seven informative voters. The comparison here is computer-assisted.

**Stronger local conclusion.** For $a_7/a_6\le6/5$ and $V\le z\le U+1/16$, every order $(x,1,z,w,c,d,a)$ loses strictly to one of the following **truncated** values in zero-based ranks
$$
34562,\quad34652,\quad345621,\quad245631 .
$$
A truncated value stops at four votes for either side, or takes the current posterior favorite at the end of the displayed list. Continuing to seven can only add value by the [gain identity](../opening/README.md).

**Implications.** In a canonical optimum, the first four voters are informative somewhere. Hence $z>V$. The [large-ratio theorem](../early_lower/sixths.md) excludes $a_7/a_6\ge6/5$. The local comparison below gives $z>U+1/16$. In particular the third voter is active after either opening. The smallest posterior magnitude after three votes is then $K(-U,z)$, attained by dissent after agreement, since $U\ge V$ and dissent gives the smaller magnitude. The fourth voter must exceed this input. The denominator of $K(-U,z)$ is at most two, giving the stated bound. Likewise, a six-observation optimizer with strongest second satisfies the same inequalities by [appending a sufficiently weak seventh voter](../single/README.md). Alternatively, each comparator above uses only the six strongest, and the old seven-vote value is at least its truncation through six.

## Local comparison

The [extension to intermediate third abilities](middle.md) proves that at least one of $z,w$ exceeds $5/6$ and gives a further tail restriction.

[Sorting the last two](../suffix/README.md) allows $d\ge a$. As $U\le3/4$, $z\le13/16<5/6$. Thus $\max(x,w,c,d)\ge5/6$. Measure the score as $(\rho-1/2)/M$.

**Upper bound for the original list.** Use a box in $(x,z,w,c,d,a,t)$. The last ballot at any live history adds $(a-v)_+^2/(4a)$ for absolute input $v$, increasing weakly in $a$. For the upper bound alone, replace the last ability by $\min(d,a_H)$ where $a_H$ denotes its upper endpoint. Its interval becomes $[\min(d_L,a_H),a_H]$ after intersecting $a_H$ with $d_H$. This sharpens the loss bound when the original interval reaches zero. The comparator always uses the original intervals.

Ignore stopping and apply the [convex observation bound](../early_two/README.md) at upper ability endpoints and lower $t$. Subtract the expected omitted gain. At the first majority after $n=4,5,6$ observations, that loss is exactly the unstopped gain of the remaining $7-n$ voters starting at the current magnitude. Bound this gain below by using upper magnitude and $t$, and lower remaining abilities. A tie after six has no loss. Recurse backward, keeping counts $(r,l)$ for the current favorite and the other side. On confirmation use $(r+1,l)$, on dissent $(l+1,r)$, with confirmation probability
$$
P(v,h)=\frac{(h+v)(2+tv(h-v))}{4h}.
$$
On a copy set $P=1$ and leave the magnitude unchanged. The [posterior monotonicities](../five_last/last.md) give endpoints for $P,K$ including copying boundaries. For a lower expectation take the probability endpoint with more weight on the smaller lower bound.

**Lower bounds for competitors.** Sort the original ability endpoints separately, giving valid intervals for every rank. Use the reverse unstopped bound and subtract an upper loss. Through five the only loss occurs at four unanimous ballots, so multiply an upper probability of unanimity by an upper one-vote gain there. Through six apply the [stopped six-observation bound](../six_positions/bounds.md). Strict superiority of any lower bound over the old upper bound certifies the box.

## Coverage and checks

All coordinates range over $[0,1]$ except for the indicated initial $z$ intervals. Intersect $z$ with the appropriate posterior range. Its upper endpoint uses upper $x$ and lower $t$ in $U$. The lower endpoint uses the same arguments in $V$ on the first chart and lower $x$, upper $t$ in $U$ on the second. Enforce $a\le d$ and the $5/6$ condition, raising the sole possible maximizer's lower endpoint when necessary. Bisect the longest side after weighting by $(5,3,8,3,3,1,2)$, including shared endpoints. All rounding is outward at denominator $2^{26}$ with trapped signed overflow.

| Chart | Initial $z$ | Nodes after contraction | Maximum depth |
|---|---|---:|---:|
| $V\le z\le U$ | $[1/4,3/4]$ | 345,087,625 | 43 |
| $U\le z\le U+1/16$ | $[1/2,13/16]$ | 101,174,449 | 41 |

Run `sh n7/seven_deep/run.sh` from the project root. The [integer traversals](verify.cpp) prove the comparison. The first chart accepts 92,640,945, 235,611, 70,223,504 and 9,443,753 leaves by the four respective truncated competitors. The second accepts 13,065,397, 425, 33,549,693 and 3,971,710. The [separate checks](check.py) integrate conditional signal tails at rational inputs, including the copying thresholds, and test the five enclosures on each profile.

**Limit of the local exchange.** At $(14,17,39,42,91,93,100)/500$ in increasing order the word $2635140$ beats its sorted opening $2365140$ by more than $7718\cdot10^{-8}$. The third voter copies on agreement and learns on disagreement. Both [likelihood and gain recursions](../core/exact.py) check the strict reversal, and a full scan finds $3456210$ uniquely optimal.

**Why only the last ability is raised.** For the order $4620153$ and sorted $(41,43,r,490,872,965,1000)/1300$, changing $r$ from $400$ to $401$ decreases accuracy by more than $346\cdot10^{-8}$. All seven ballots are informative somewhere for both profiles. The third voter learns only on disagreement in both. Consequently, raising the third ability would give an invalid upper bound for a stopped order.
