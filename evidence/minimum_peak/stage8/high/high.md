# A high fifth voter rules out positions eight and nine

At nine voters divide abilities by the largest $M$, set $t=M^2$, and label a proposed order
\[
 (P,b,c,d,1,e),\qquad |P|=4.
\]
**Swapping $b$ and 1 strictly improves majority accuracy** under any of these conditions. Neither the first four voters nor the last voter is restricted.

| Chart | $b$ at least | $c,d$ each at least | $4096H$ | $4096J$ |
|---|---|---|---:|---:|
| 0 | $15/16$ | $15/16$ | 40 | 590 |
| 1 | $31/32$ | $5/8$ | 48 | 640 |
| 2 | $63/64$ | $3/8$ | 48 | 600, 740 or 820 |

If 1 is last, first sort the last pair using [the consecutive-vote comparison](../../../n7/suffix/README.md#two-consecutive-votes-against-the-leader). In particular, combining chart 2 with [the separate four-voter reduction](../proof.md) gives an order with 1 at or before seventh whenever the fifth voter is at least $63/64$ of the maximum. That combined statement allows equality when the weaker of $c,d$ is below $3/8$.

## From derivative bounds to the exchange

The score is expected terminal absolute posterior bias divided by $M$. At majority stopping the decisive vote matches the posterior favorite, so accuracy is $(1+M\,\mathrm{score})/2$. Orient the tally toward the posterior favorite, the sign of the most recent vote. Let $m$ be the resulting margin and $v$ the normalized magnitude after four ballots. Along the linear exchange
\[
 (b+s,c,d,1-s,e),\qquad 0\le s\le1-b,
\]
write $D_m(v)$ for the derivative of the conditional score. The [interval checker](verify.cpp) proves the following bounds with $p_0=\max(1/2,v)$.
\[
\begin{array}{c|c|l}
m&v\text{ at most}&\text{bound}\\\hline
0&3/4&D_0>-H\\
2&7/8&D_2>H\\
-2&1/2&D_{-2}>-J\\
4&15/16&p_0D_4>(1-p_0)J+H
\end{array}
\]
The live values are continuous, piecewise rational in $s$ with finitely many pieces. Each clipping decision is determined by an algebraic inequality on each previously determined piece. At contact the zero-probability branch disappears and the other output agrees with copying. Along an interval of exact contact one may differentiate the copy rule. Thus the bounds integrate across all pieces, with the same strict inequalities for the conditional score changes divided by $1-b$.

Each run of $j$ identical votes beginning from zero or from a dissent has magnitude at most $1-2^{-j}$. Indeed, confirmation gives magnitude at most $(1+v)/2$ and dissent at most $1/2$. This gives the four ranges, since a negative margin $-2$ requires a fourth-ballot dissent after unanimity.

After three unanimous votes let $w$ be the fourth-vote confirmation magnitude and $p$ its probability. Then $p\ge\max(1/2,w)$ and the dissent magnitude is at most $w$, by the formulas below. In chart 2 choose $4096J=600$ if $w\le1/4$. Otherwise choose 740 if $d\le3/4$ and 820 if $d>3/4$. Each choice is certified at both children. The weighted change divided by $1-b$ therefore exceeds $H$.

If the opening two votes split, the third leaves margin 1. A fourth confirmation yields margin 2, a dissent leaves a tie. Since confirmation probability is at least half, the average improvement is strictly positive. If the opening two agree, the third confirms with probability at least half, yielding the unanimous case. A dissent instead leaves margin $-1$, from which the fourth leaves margin 0 or 2. Its conditional change divided by $1-b$ exceeds $-H$. Thus the unconditional improvement is strict.

## Centering at a quadratic

For an active voter of normalized ability $a$ with incoming magnitude $x<a$, use $i=1$ for confirmation and $-1$ for dissent. Define
\[
 D_i=2+itx(a-ix),\quad K_i=(a+ix)/D_i,\quad p_i=(a+ix)D_i/(4a).
\]
The next margin is $1+im$. At $x\ge a$ use the copy rule $(p_+,K_+)=(1,x)$. For the active case $K_+\ge K_-$ follows from $2\ge t(a^2+x^2)$. The probability $p_+\ge(a+x)/(2a)\ge\max(1/2,K_+)$.

Subtract $W(x)=(1+x^2)/2$ from every continuation value. Write $F$ for the result. At stopping, when the ballot index $k$ plus $|m|$ reaches 10, $F=-(1-x)^2/2$. With only the last voter $e$ left, $F=(e-x)_+^2/(2e)-(1-x)^2/2$. These expressions are increasing in $x$, and the latter is increasing in $e$. Its derivative in $x$ is $\min(1-x,x(1/e-1))$.

For an active nonterminal ballot put
\[
 w=1-tx^2,\quad y=tx^2,\quad r=a^2-x^2,\quad z=tr/w,\quad L=4-yz.
\]
Since $\sum p_i K_i^2-x^2=rw/L$, the continuation recursion is
\[
 F=R+p_+F_++p_-F_-,\qquad R=rw/(2L).
\]
The exact partial derivatives used in the checker are
\[
 R_a=4aw/L^2,\qquad R_x=-xw[4+z(4-z(1+y))]/L^2,
\]
\[
 (p_+)_x=(2+t(a^2-3x^2))/(4a),\qquad
 (p_+)_a=-x(2-t(a^2+x^2))/(4a^2),
\]
\[
 p_i(K_i)_x=iK_i[2-2ta^2+t(a+ix)^2]/(4a),
 \qquad p_i(K_i)_a=K_iw/(2a).
\]
Consequently the partial in either local variable is the sum of the corresponding partial of $R$, the probability partial times $F_+-F_-$ and the two child derivatives in posterior magnitude multiplied by the listed coefficients. The sensitivity to a later ability is simply averaged at its parents. The code computes the sensitivity to the eighth ability back through positions seven and six, and subtracts its average from the local ability derivative at position five. With a copied ballot the local ability derivative is zero and both continuations and later sensitivities follow the confirming child.

## Finite verification

The verifier encloses the two moving abilities independently between the lower bound in the table and one, requiring that their sum be at least one plus that lower bound. Every point of the exchange satisfies this. All endpoints use integer ticks of $2^{-18}$, with outward addition, multiplication, division and sign-aware mixing. On the active range $p_+$ increases in $x,t$ and decreases in $a$. The magnitude $K_+$ increases in $x,a$ and decreases in $t$. The magnitude $K_-$ decreases in $x$ and increases in $a,t$. These signs justify the corner bounds in the update function.

On boxes crossing the copy boundary, clip the active input at $a$ and include $x$ in the confirmation output via the maximum with the active value. Allow $p_+=1$ and $K_-=0$. The value formula still encloses copying because $R=0$ at contact. Enlarge the posterior derivative interval to include the confirming child derivative and the local ability derivative interval to include zero. For $z$ use $0\le z\le1$ from $tr\le w$. All pre-final input magnitudes in these calculations remain below one by the finite-run bound. The final ability interval includes the limiting endpoint zero, where the last voter adds no information.

The traversal discards empty intersections, checks lower bounds on closed boxes, and splits at shared midpoints until success. Integer overflow traps and exhaustion guards abort a failed run. No external data are read. Run **sh run.sh** in this directory. The [traversal output](verify.out) certifies the charts. [Independent diagnostics](audit.py) use symbolic differentiation and direct rational signed histories with forward sensitivities, without quadratic centering. They supplement the exhaustive interval calculation.
