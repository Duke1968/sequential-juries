# First–sixth exchange for $b<x$ and $b/c\ge17/20$

**Theorem.** Divide abilities by $p=a_6$, put $t=p^2$, and suppose
$$
 2\le C=a_7/p\le5/2,\qquad 0<a<b<x<c<y<1,\qquad b/c\ge17/20 .
$$
Write $K(v,d)=(d+v)/(2+tv(d-v))$. If
$$
 b>k_*:=K(-K(K(-x/2,y),1),C),
$$
then $\rho(c,y,1,C,b,x,a)>\rho(x,y,1,C,b,c,a)$. The proof uses an integer interval certificate.

The condition on $k_*$ concerns the original opening only. This is the smaller magnitude on a tie after an initial split and fourth-voter dissent, since $K(v,1)$ increases with $v$ and $K(-u,C)$ decreases with $u$. Also $k_*\ge5/8$, since $K(-x/2,y)\le1/2$, $K(K(-x/2,y),1)\le3/4$ and $C\ge2$. When $b\le k_*$, [sorting the suffix](../suffix/README.md) cannot lose. Indeed $b$ then copies on every tie, including ties reached by fourth-voter confirmation, and sorting cannot lose at a 3–1 tally.

The threshold $17/20$ is sufficient. Replacing it by $4/5$ fails for the direct exchange. At sorted abilities $(688,689,850,860,999,1000,2000)/10^7$ one has $b>k_*$, $b/c=689/860$ and, by [exact evaluation](high.py), $2456310>2456130>3456120$ in reliability using zero-based ranks.

## 1. Refining the loss bounds

Use the [notation and proof for $x<b$](README.md), with $X=x/c$, $\delta=c-x$ and $\beta=b/c$. The analytic comparison there uses only $x<c$, $a<b<c$ and informative opening ballots in both orders. The restriction $x<b$ entered the box domain. Here the new sixth voter can exceed the fifth. If the old prior $k$ after vote four satisfies $k\ge c$, the old fifth through seventh gains all vanish, so bound their losses by zero. If $b\le k<c$, confirmation by the copying fifth voter leaves magnitude $k$, as in that proof.

For the fifth ballot use the exact secant of the clipping function,
$$
 \theta=\min\{1,(b-\min(k,k_1))_+/(|\Delta k|\delta)\},
$$
when the denominator is positive. This is the slope of $k\mapsto\min(k,b)$ between the two priors. If the denominator vanishes any value in $[0,1]$ is sufficient since $\Delta k=0$. Use $\theta=1$ when both inputs are at most $b$ and $0$ when both are at least $b$.

Let $T=tc^2$, $U=Xw$, and write $D_\lambda(v,d)=2+\lambda v(d-v)$. In [bound (2)](README.md#3-losses-on-the-final-pair), replace the term $2nQRH$ by
$$
 nQR[2H+(1-X)R] .
$$
This keeps the quadratic term from the expansion of the new gain at ability $b$. When the old seventh gain is positive, $h<b$ and, for $NQ>0$, $g\le h$, so $[(b-g)/c]^2\ge[H+(1-X)R]^2$. For $h\ge b$ the old gain is zero and the positive part still bounds the loss. On a new informative sixth vote sharpen the lower bound $R$ by taking its maximum with the exact secant
$$
 \frac{h-g}{\delta}=
 \frac{2(1-i\gamma)+T[i\gamma(X-zU)-(z+\gamma)(z+U)]}
 {D_T(iz,1)D_{TX^2}(iw,1)} .
$$
Indeed the numerator before division by $1-X$ is
$$
 (1+iz)[2+TiU(X-iU)]-(X+iU)[2+Tiz(1-iz)].
$$
Substitute $s/c=U=z+(1-X)\gamma$ and use $i^2=1$. On copying with $i=1$ retain $R=0$. For copying with $i=-1$ the factor $Q$ vanishes.

## 2. Two sufficient comparisons

Let $L_{67}$ be the sum over live sign triples of the positive parts of the combined sixth and seventh bounds (1) and (2), with the refinements above. Write $B=(1+X)(3-t)^2/64$. The [through-five estimate](README.md#1-through-voter-five) proves strict improvement whenever $L_{67}<(1-\alpha)B$.

Alternatively compare the gains after voter four directly with the [second-moment improvement](../sixend/README.md#1-value-through-five-observations), bounded below by $B$ in units of $c\delta$. For each pair $i,j$ set
$$
 A=(p_0W-p_1W_1)/(4\delta),\quad d=(b-k)_+,\quad d_1=(b-k_1)_+ .
$$
The normalized loss at vote five on this pair equals
$$
 L_5=\frac{A d^2+(p_1W_1/4)\Delta k\,\theta(d+d_1)}{bc}.
$$
This follows from $d-d_1=\delta\theta\Delta k$. Evaluate $A$ by the product secant in [§2](README.md#2-copies-on-the-fifth-ballot). Thus $L_{67}+\sum_{i,j} L_5<B$ also suffices. In particular a negative fifth-vote loss may offset a positive sixth-vote loss. The two strict tests can be used on different boxes.

## 3. Reproduction

Run `sh n7/first_b/run.sh` to check both domains. The [extension verifier](high.cpp) repeats the 518-box fifth curvature check. Its second check accepts 4,672,998 boxes, maximum depth 43. The [independent diagnostics](high.py) include 135 exact comparisons, 56 at $b/c=17/20$ and two where $b$ crosses the tie copying threshold on exchanging the first and sixth voters.

* The new coordinates $(X,y,\beta,c,t,C)$ range over $[17/20,1]\times[5/8,1]\times[17/20,1]\times[5/8,1]\times[0,1/4]\times[2,5/2]$. Propagate $tC^2\le1$, $\beta\le X$, $c\le y$ and $\beta c>k_*$. Retain the bounding endpoints in nonempty intersections.
* When $k\ge c$ is possible, include zero as an alternative upper bound for the fifth loss. Compute all three losses on the remaining part $k\le c$. For the sixth input $z$ intersect the direct interval for $r/c$ with the equivalent fifth update in units of $c$, using parameter $T$, ability $\beta$, and prior $k/c$.
* Use the [same interval rules and subdivision weights](README.md#4-certificate). In evaluating a quotient clipped to $[0,1]$ with potentially zero denominator, allow upper endpoint one. Both exact-arithmetic checks fail on any unresolved box.
