# Position bounds with exactly four weak voters

Suppose $2a_4\le M<2a_5$ where $M=a_7$. Write an optimal order with
strongest third as $M(x,y,1,w,\ldots)$. Then
$$
 y>2/3,\qquad w>13/16.
$$
Both restrictions apply to tied maximizers. No comparison between the
opener $x$ and the last three abilities is assumed.

## Reductions

By [the high opening theorem](../q4third/README.md) and
[the order of the pair](../q4thirdinc/README.md), $x\le1/2<y,w$.
Write $a<b<c\le1/2$ for the remaining normalized abilities.
The [position theorem](../third_halves/README.md) gives $\max(y,w)>2/3$.
[Sorting the last pair](../suffix/README.md) allows the three completions
$cba,bca,acb$. If $a$ is informative in $acb$, the
[fixed-prefix](../q4thirda/README.md) and
[changed-prefix](../q4thirddirect/README.md) results exclude it.
If it always copies, $cba$ is at least as good by the conditional
suffix comparison. Thus an optimal prefix must admit an optimal completion
among $cba,bca$.

## The fourth voter

For $w\le13/16$, put $s=\min(y,w)$ and $h=\max(y,w)$.
The fixed rival $(x,s,h,1,c,b,a)$ strictly beats both remaining completions.
Use the [four-vote difference and curvature bound](../q4thirddirect/README.md#cancelling-the-common-leading-terms)
with $t=M^2$, in units of $(\rho-1/2)/M$. That computation depends only
on the four-vote prefix. In particular it includes copying of the fourth voter.
For the remaining gains use the [stopped continuation](../q4thirddirect/README.md#stopped-tails-and-replay)
at each live history. The following endpoint choices sharpen these bounds.

* For $cba$, sort the endpoints by propagating $a\le b\le c$.
  Raise the three abilities to the respective upper endpoints for the
  incumbent and lower them to the respective lower endpoints for the rival.
  This uses [conditional monotonicity](../sorted_three/README.md) at fixed
  input, tally and scale.
* For $bca$, raise only $a$ to its upper endpoint. The last gain
  $(a-v)_+^2/(4a)$ increases weakly with $a$. Keep $b,c$ in their
  intervals. For each order compute its own full upper bound for the
  continuation before taking the maximum.

At zero endpoints use continuous limits. The
[direct verifier](verify.cpp) starts $x,a,c,b\in[0,1/2]$, $y\in[1/2,1]$,
$t\in[0,1]$. It enforces the rank and ratio conditions above and bisects
unresolved closed boxes with weights $(3,5,6,4,3,2,1)$ on
$(x,y,w,a,c,b,t)$. Each accepted box requires strict separation.
Signed overflow is trapped and the outward integer unit is $2^{-26}$.

| $w$ | Visits | Accepted leaves | Maximum depth |
|---|---:|---:|---:|
| $[1/2,3/4]$ | 71,487,467 | 35,743,734 | 48 |
| $[3/4,13/16]$ | 34,108,463 | 17,054,232 | 35 |


## The second voter

For $w\ge13/16$ a stronger restriction is available. Write
$v=K(x/2,y)$ and $m=K(-x/2,y)$ for the opening agreement and split
magnitudes. Then
$$
 v>11/24\qquad\text{or}\qquad m>1/3 .
$$
Indeed, if both inequalities fail, exchange the strongest and the fourth
voter, keeping the other five positions fixed. Vote three leaves at most
$(1+11/24)/2=35/48<13/16$ in either order.
The [conditional exchange](../q4thirdinc/README.md#exchange) already proves
strict improvement for $v\le7/16$ on agreement and $m\le1/4$ on a split.
These conditional tests depend on the signed lead and starting magnitude,
so their comparison applies independently of the two opening abilities.
Both remaining suffix orders satisfy the required $d\ge e$ and
$15e\le7c'+8d$ when their coordinates are denoted $(c',d,e)$.

[Three further slabs](exchange.cpp) use the same secants,
integer unit $2^{-24}$ and coordinate weights $(5,6,1,3,3,2)$ on
input magnitude, $w,t,c',d,e$. Start $w\in[13/16,1]$, $t\in[0,1]$,
$c',d,e\in[0,1/2]$. Each test proves a strictly positive
conditional difference divided by $1-w$.

| History | Starting magnitude | Visits | Maximum depth |
|---|---|---:|---:|
| Split | $[1/4,5/16]$ | 3,515,659 | 30 |
| Split | $[5/16,1/3]$ | 1,987,939 | 30 |
| Agreement | $[7/16,11/24]$ | 4,563,556 | 31 |

This proves the disjunction. If $y\le2/3$, then
$v\le(x/2+y)/2\le11/24$ and $m\le y/2\le1/3$, a contradiction.

## Reproduction and limits

Run `sh n7/r4third/run.sh`. Append `0`, `1` or `exchange`
to isolate one traversal group. [Likelihood checks](check.py)
test the four-vote difference and all three continuation bounds on
488 profiles, including 112 with $x>c$. [Exchange diagnostics](check_exchange.py)
compare both suffixes on 150 more profiles.

The rank of the first voter is still unresolved. [Exact examples](obstructions.py)
show why single exchanges need additional arguments. Each incumbent has
seven informative votes and also loses to a different order.

| Ability numerators | Denominator | Incumbent | Strictly worse alternatives | Better alternative |
|---|---:|---|---|---|
| $(140,150,370,380,742,980,1000)$ | 10000 | 2465310 | 3465120, 3465210 | 2456310 |
| $(331,1050,1954,1955,9695,9743,10000)$ | 100000 | 2465130 | 3465120 | 3465210 |
| $(11,18,19,20,85,99,100)$ | 1000 | 2564310 | 2546310 | 3456210 |

All three examples satisfy the new position bounds and the disjunction
on the two opening magnitudes.
