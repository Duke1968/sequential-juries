# High fourth and sixth voters with the strongest third

In units of $M=a_7$ take
$$
 (x,y,1,w,a,c,e),\qquad \tfrac12<x,y,c<1,\quad 7/8\le w<1,\quad
 0<a,e\le\tfrac12,\qquad t=M^2 .
$$
**No such order is a fully informative optimum.** Use the [opening cut](../seven_thirdinc/README.md) $x<y$ if $x\ge 2/3$. For both orders of the weak pair, [suffix sorting](../suffix/README.md) requires a tie below $a$. By the [four-history calculation](../v3third/acb.md), all four votes are active and the least tied magnitude is
$$
 K(-K(K(-x/2,y),1),w)\ge (w-3/4)/2\ge 1/16,\qquad
 K(r,h)=\frac{h+r}{2+tr(h-r)}.
$$
Indeed the split after two has magnitude at most $1/2$, and even two successive confirmations give a third-vote magnitude strictly below $7/8$. The closed boxes include $a=1/16$.

## A uniform suffix comparison

Compare the descending suffix $E$ with $A=(a,c,e)$. Divide the conditional correctness difference by $M(c-a)/4$. Let $r$ be the absolute bias in units of $M$, $b=a/c$ and $\theta=tc^2$. For $b\ge1/16,\ \theta\le3/4$ use these lower bounds.

* On a tie use zero for $r\ge a$. Otherwise with $z=r/\max(a,e)$ use $(z^2-4)/16-1/64$.
* At 3–1 take $i=+1$ if the favorite trails and $-1$ if it leads. For $r\le a$ put $z=r/a$ and use the positive part of
  $$ (6-4iz-2z^2)/16-\theta z/d_i-1/64,\qquad d_{+1}=3,\quad d_{-1}=2. $$
  For $r\ge a$ use zero if the favorite trails. If it leads use the [leader bound](../v3late/README.md#three-votes-against-one) with $r/c$ capped at one. At the cap this is zero.

The [conditional inequalities](../v3late/README.md) and [implementation](../v3b0/suffix.hpp) cover $e\le a$. For $e>a$ and a tie below $a$, [the intermediate order](../suffix_all/README.md) $B=(e,c,a)$ beats $A$. Apply the tie bound to $E-B$ with $b=e/c$ and multiply by $(c-e)/(c-a)\le1$. Dropping this multiplier on a negative bound is safe. On copying ties use descending dominance.

For 3–1 the last-pair comparison gives $E\ge(c,a,e)$. Compare the latter to $A$. In the cited notation, if $k\ge b$ the sorted two-vote posterior is $k$, at most the old $K(v,1)$. For negative signed input this follows from $k\le1/2$, and for positive input from $v$ at least the input. The probability of two trailer votes increases weakly, so the terminal gain cannot decrease even if the last voter exceeds $a$. For $k<b$ replace the convexity correction factor $(1-K(v,1)/b)_+$ by $1-K(v,1)$, valid since $e/c\le1$. The supporting slope at the old posterior gives the same lower bound with this larger penalty. Truncating at zero uses descending dominance for $E$.

The verifier evaluates the active formulas at input $zb$ over $[0,1]\times[1/16,1]\times[0,3/4]$ in $(z,b,\theta)$. In the tie formula setting the last argument of $T$ to $b$ minimizes over the full terminal range. The three estimates passed in 365,617, 705,767 and 132,849 visits. Multiply each history bound by its probability and sum. The 3–1 polynomial is concave in $z$, so take the smaller endpoint estimate before truncation. Across a threshold use the lower of both bounds.

## Other comparisons

* Exchange ballots three and four. For squared bias $X$ after ballot two put $U=1-tX$ and $D_h=4-t^2X(h^2-X)/U$. The [through-four increase](../late_high/README.md#exchanging-votes-three-and-four) in $4\rho/M$ units divided by $1-w$ is the expectation of
  $$1-\frac{X+(1-X)U/D_1}{w}-\frac{4(1+w)U}{D_1D_w}.$$
  For the remaining gains move the third ability down at speed one and the fourth up at speed one. Both are in $[w,1]$ and always active. At signed input $s$ to the third voter of ability $h$, the branch probability and posterior speeds are $s[2-t(X+h^2)]/(4h^2)$ and $-2U/[2+ts(h-s)]^2$. Apply the product and chain rules to [the remaining gains](../u3weak/verify.cpp) and integrate the lower derivative bound. The through-four term is counted once.
* At the box center sort the slots of $(x,y,w,c)$ by value into $(u,v,j,h)$, breaking ties by index. Take $(L,D)=(a,e)$ unless the center has $e>a$ and $e$ is bounded below by $1/16$, in which case reverse them. Compare
  $$(v,j,h,1,u,L,D),\quad(v,j,1,h,u,L,D),\quad(x,y,1,w,c,L,D).$$
  For a strongest-third rival require its fourth ability at least $7/8$ on the box. Use [centered differences](../v3third/acb.md), subtracting the maximum downward variation of the score gap on the segment to any point. The [strongest-fourth evaluator](../u7xy/verify.cpp) includes clipped third votes. The continuations agree in value at each switch, so the slope enclosures extend across thresholds.

## Replay

Run `sh n7/q2sixhigh/run.sh` at the repository root. The proof uses C++17, signed 64-bit integers at scale $2^{26}$, outward rounding and trapped overflow. Any guard failure rejects the run. Argument $-1$ selects only the three conditional certificates. Arguments $0,\ldots,31$ select individual history panels. Panel $8i+j$ uses $32w\in[28+i,29+i]$ and $16x\in[8+j,9+j]$. Failed tests split at a shared midpoint using the largest derivative cost or the longest weighted edge with weights $(5,6,7,4,5,2,3)$ in the displayed variable order without the unit voter and with $t$ last.

The [verifier](verify.cpp) visited 5,792,462 boxes through depth 31. It accepted 1,074,199 sorts, 521,926 third–fourth exchanges and 1,300,122 centered comparisons. The [separate rational diagnostics](check.py) checked 1,800 conditional comparisons, 128 directional differences, 202 sorts and 208 exchanges.
