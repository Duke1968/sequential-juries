# Strongest third, restrictions on the opening pair

**Logic.** For any maximizing $(x,y,1,w,c,d,e)$ in units of $M=a_7$, the four stages below establish $y>1/2$. The result includes ties. [Fourth-voter exclusion](../seven_thirdlow/copier.md#L3) already gives $w>1/2$. The argument uses no later rank classification.

1. [third_pair](../third_pair/README.md#L9) proves $y>1/3$ or $x+2y>1$. This uses the [fourth-position exclusion with five weak voters](half_cases.md#L5), not its later ten-prefix refinement.
2. [q4third](../q4third/README.md#L13) excludes $\max(x,y)\le1/2$ using stage 1. This applies on the full domain.
3. [q4thirdinc](../q4thirdinc/README.md#L12) excludes $y\le1/2$ with a weak tail, using stage 2. Thus at $q=4$ the two nonmaximal high positions must be two and four. Indeed stage 2 and $w>1/2$ exhaust the high voters, leaving the tail weak. This gives exactly $i465,i564$, $i=0,1,2,3$, even allowing copying.
4. [high_second](../high_second/README.md#L5) completes the argument. It reuses **both split certificates from stage 2**. The high-$x$, high-$w$ corner requires the independent [seven_thirdinc](../seven_thirdinc/README.md#L3) including chart 10.

## Common hypotheses

Assume $y\le1/2$. The opener and maximum observe on live histories. An always-copying second voter would put the maximum second after [deletion](../seven_thirdlow/copier.md#L5), contradicting [six positions](../six_positions/README.md#L5). Any copier after the maximum would give a maximizing six-list with $y>2/3$ by [six-wtail](../six_wtail/README.md#L3). Thus all seven observe on some live history each. In particular $2y>x$, $d>e$ by [last-pair strictness](../suffix/README.md), and $15e\le7c+8d$ by [spacing](../suffix_all/README.md#L16) when $c<e$, directly otherwise. Also $\max(x,w,c,d)>2/3$ by [third-halves](../third_halves/README.md). If $x\le1/2$ then $\max(c,d)>1/2$ by seven_twohigh.

On an opening split the lead is zero and magnitude $a\le y/2$. On agreement the lead is two and $a\le(x+2y)/4$. These follow from $K(v,h)=(h+v)/D(v,h)$, $D(v,h)=2+tv(h-v)$, $t=M^2$, since $ty(y+x/2)<2$. Write $P(v,h)=(h+v)D(v,h)/(4h)$.

## Complete domain cover

Use case 0 for $c>1/2$ with unrestricted $d$ and case 1 for $c\le1/2<d$. The exchange columns give the split and agreement caps for **one** fixed swap of $1,w$.

| Stage | Hypothesis | Exchange region | Split | Agreement |
|---|---|---|---:|---:|
| [1](../third_pair/exchange.cpp#L5) | $y\le1/3,\ x+2y\le1$ | $w\ge7/8,\ \max(c,d)\le5/8$ | $1/6$ | $1/4$ |
| [2](../q4third/exchange.cpp#L5) | $x,y\le1/2$ | $d\le5/8,\ w\ge W$, $W=13/16,7/8$ in cases 0,1 | $1/4$ | $3/8$ |
| [3](../q4thirdinc/exchange.cpp#L5) | $x>1/2,\ \max(c,d)\le1/2$ | $x\le3/4,\ w\ge13/16$ | $1/4$ | $7/16$ |
| [4](../high_second/exchange.cpp#L5) | $x>1/2,\ \max(c,d)>1/2$ | $x\le2/3,\ w\ge7/8,\ d\le5/8$ | stage 2 | $7/16,5/12$ |

The last row's agreement cap is actually $5/12$, so the first case enlarges it. Both stage-2 split domains contain the required stage-4 domains since $e<d\le5/8$. Stage 4 needs only those conditional inequalities. The earlier bound $x\le1/2$ is absent from the conditional state once $a$ and the lead are specified. Each row ensures $a<w$ and $(1+a)/2<w$, so the exchange uses active ballots through four.

* [Stage 1 direct](../third_pair/verify.cpp#L21). $2y>x$ and $x+2y\le1$ imply $x<1/2$. The upper $y$ bound rounds up. The lower $y$ bound and high-ability cut round down. When $w\ge7/8$ and one of $c,d$ cannot exceed $5/8$, require the other at least $5/8$ or use the exchange. When neither exceeds half there is no counterexample. The resulting disjunction implies $y>1/4$ since $x+2y<4y$.
* [Stage 2 direct](../q4third/direct.cpp#L14). In both cases start $1/4\le y\le1/2$ and use $y\ge\min(1/3,(1-x)/2)$, $x\ge1-2y$ when $y\le1/3$. Propagate the sole possible $>2/3$ coordinate. If $d_U\le5/8$ cap $w$ at $W$, and when $w_L\ge W$ raise $d_L$ to $5/8$. The exchange covers the entire removed part including equality.
* [Stage 3 direct](../q4thirdinc/direct.cpp#L14). Since $\max(x,w)>2/3$, raise the sole possible high coordinate. The products $[1/2,3/4]\times[1/2,13/16]$ and $[3/4,1]\times[1/2,1]$ in $(x,w)$ cover the complement.
* [Stage 4 direct](../high_second/direct.cpp#L14). In each case cover all $w\le7/8$ and the product $w\ge7/8,\ x\le2/3,\ d\ge5/8$. At $w\ge7/8,\ x\ge2/3$ the increasing-pair theorem contradicts $x>y$. The integer early exit requires $x_L\ge\lfloor2S/3\rfloor+1$. At $x=2/3$ the tests overlap. The cap on $x$ is rounded up.

## Shared verification routines

**Exchange.** [Kernel](../seven_twohigh/verify.cpp#L29), $S=2^{24}$. For $X=a^2$, set $E_h=(2-tX)^2-t^2Xh^2$ and $J_h=X+(h^2-X)(1-tX)^2/E_h$. Summing $PK^2$ gives $J_h$. Since $\sum PK=(h^2+a^2)/(2h)$ for the two magnitudes, the expected-magnitude difference through four per $1-w$ is

$$
\tfrac12\left(1-J_1/w-4(1+w)(1-tX)^3/(E_1 E_w)\right).
$$

The upper bounds use monotonicity in $X$, the value at $t=0$, and $(4-A)^2(1-A/2)-16(1-A)=A^2(5-A/2)$ with $A=tX$, since $E_h\ge(1-A)(4-A)$. The checker differences $K,P$ for each exchange sign, including the midpoint product formula at four. It verifies the initial mass ratio $P/K=D^2/(4h)$ and the contraction $4-r(2+r-r^2)^2=(1-r)^2(4+4r-r^3)$ for $r=a/h\le1$. This holds through $h=1$, hence [Weighted](../seven_first/high.cpp#L35) extends beyond a weak tail. Across clipping $v<h\le u$ the active portion $(h-v)/(u-v)\le h/u$ compensates the probability slope $3/(4h)$. [Gain slope](../six_front/verify.cpp#L22) averages $(1-v/h)_+$, with update slope hulls containing one for copied confirmation and zero for dummy dissent.

[Alternative bound](../seven_twohigh/verify.cpp#L7) requires $c_L,d_L\ge1/128$. It multiplies the mass difference by the mean gain, adding mean mass times the gain secant. At a copying fifth, advance the lead unless the copy decides the tally. A copying sixth leaves no possible gain at seven since $e\le d$. Differentiate $K,P$ on active segments, taking the hull through copying by continuity. An ending child is omitted before the seventh-gain base case. All 64 relative sign strings check $m'=1+im$ and the stopping test $k+|m|\ge8$ at $k$ votes.

**Direct.** [weak12::compare](../third_pair/verify.cpp#L6), $S=2^{26}$. For the upper bound raise only incumbent $e$ to $\min(d,e_U)$, leaving its lower endpoint $\min(d_L,e_U)$. The structured binding copies the input array. Use the [unstopped upper recursion](../early_two/verify.cpp#L94) then subtract the [lower lost gains](../seven_deep/verify.cpp#L30) on first stops. The rank comparator sorts the original endpoints. Its [lower recursion](../six_positions/bounds.cpp#L30) uses no correction through $3456$ and subtracts upper omitted gains through $345621,245631,235641,346521$. After four unanimous votes the winner is the current favorite and both remaining gains are omitted. At a four-ballot tie neither is lost. Other paths omit only the sixth gain if decided at five. Extending prefixes is nondecreasing by the gain identity. The opening can change, as the two strict reversal failures in [high_second/check.py](../high_second/check.py#L16) confirm.

All four drivers trap signed overflow, use outward interval endpoints, retain shared midpoints and reject unresolved leaves. Signed products and divisions in the exchange use [four corners and positive divisors](../five_positions/fifth.cpp#L10). Direct arithmetic uses [monotone posterior endpoints](../six_positions/bounds.cpp#L9), and both implementations guard empty comparisons. Independent algebra and domain checks passed 24 identities, 23,060 threshold cases, all sign strings, eight $q=4$ prefixes and the two exact reversal examples. The arrangement uses every face and intervening cell of the affine cuts, including the crossings of $x/2,(1-x)/2$ with $1/4,1/3,1/2$ and each other.

    .venv/bin/python3 -B n7/audit/third_pair.py
    .venv/bin/python3 -B n7/audit/third_pair.py --replay tmp/n7/independent_audit/full01

The second command matched the four central receipts and all 19 traversals, 10 conditional and nine direct. These require the earlier exclusions and the separate seven_thirdinc certificates.
