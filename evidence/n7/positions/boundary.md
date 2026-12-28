# Ratios admitting only third-place optima

**Theorem.** For every $1<C<C_0$ there is a strict seven-ability profile with $a_7/a_6=C$ on which **every** optimum places the strongest voter third. The algebraic constant below satisfies
$$
 1.2842033101993801824374<C_0<1.2842033101993801824375.
$$
This gives a lower bound for a universal fourth-place cutoff. No sharpness is asserted.

## A four-vote comparison at a copying threshold

Take $p=a_6$, $t=p^2$ and use units of $p$. Initially allow the top four abilities to equal $(1,1,1,C)$ in these units. On an agreement by two unit voters the magnitude is $u=6/(8+t)$. Define
$$
 c(t)=\frac{2-u-tu^2}{1-tu}
     =\frac{2(t^2-5t+40)}{(8+t)(8-5t)} .
$$
The unanimous magnitude after $1,1,C$ is $(C+u)/(2+tu(C-u))$. It equals one at $C=c(t)$ and is below one at $C<c(t)$. Every other three-vote magnitude is no larger. Thus the fourth observation in $1,1,C,1$ is informative on all paths in the strict case. At equality a copying vote has zero gain.

Let $M(b)$ be the expected squared normalized bias after $1,1,b$. The normalized difference in unstopped correctness, multiplied by $4/p$, between $1,1,C,1$ and $1,1,1,C$ for $C\le c(t)$ is
$$
 \Delta(t,C)=1+M(C)-C-M(1)/C .
$$
This follows by conditioning immediately before the last voter. In particular at $t=0$, understood as a normalized limit, the one-step second moment is $b^2/4+3s/4$ at squared prior $s\le b^2$. Consequently
$$
 \Delta(0,C)=(C-1)(16C^2-48C+37)/(64C)>0\qquad(C>1)
$$
as a polynomial comparison divided by $64C$. Only the range $C\le5/4$ of this expression describes the two orders at zero scale.

Define $t_*$ as the unique zero of $\Delta(t,c(t))$ on $[0,7/100]$, and $C_0=c(t_*)$. The next section verifies uniqueness. If $1<C<5/4$, choose $t>0$ small. If $5/4\le C<C_0$, choose $t$ just above $c^{-1}(C)$ with $C$ fixed. In both cases $C<c(t)$ and $\Delta(t,C)>0$, with $tC^2<1$.

Perturb the first two of the three unit abilities slightly downwards, retaining strict increasing ranks and the same $C,p$. By continuity the four-vote order 4563 still beats 3456, and each of 3465, 3564, 4563 has its last ability strictly above the preceding unanimous magnitude. The [four-observation theorem](../four_rotation/README.md) puts every maximizing quadruple among these last three choices. By the [small-tail theorem](../weak_search/boundary.md), for all sufficiently small $0<a_1<a_2<a_3$ every optimum starts with one of them. This proves the claim without a generic uniqueness assumption.

## Hand verification of the sign change

On $0\le t\le.07$ write $C=c(t)$. Then $1.25\le C<1.29$ and $0<C'<.6$ by differentiating the displayed rational function. For example its denominator lies in $(61,64]$ with derivative in $(-33,-32]$, and the numerator lies in $(79,80]$ with derivative in $[-10,-9)$. The derivative of $\Delta(0,C)$ in $C$ is $C/2-1+37/(64C^2)$, negative at $5/4$ and decreasing up to $1.29$.

For squared ability $B$ and squared prior $s$ put
$$
 w=B-s,\quad Z=4-\frac{t^2sw}{1-ts},\qquad
 L(s,B)=\frac{s}{4}\left(w-t\frac{w^2}{Z}\right).
$$
The [one-voter moment](../moment/README.md) equals $B/4+3s/4-tL(s,B)$ for $s\le B$. After the first two units the possibilities for $s$ with masses $P$ are
$$
 \left(\frac{36}{(8+t)^2},\frac34(1+t/8)\right),\qquad
 \left(\frac4{(8-3t)^2},\frac14(1-3t/8)\right).
$$
Their mean is $7/16-tL(1/4,1)$. Therefore
$$
 \Delta(t,C)=\Delta(0,C)
 -\tfrac34(1-1/C)tL(1/4,1)
 -t\sum P\left[L(s,C^2)-L(s,1)/C\right].
$$
Both subtractions increase with $t$. Here are explicit derivative bounds to verify this.

* In these terms $0<s\le.57$, $|s'|\le.15$, $|s'|/s\le1$, $|P'|/P\le.4$. For $B=1,C^2$ we have $0<w<1.67$, $|w'|<1.7$, $Z>3.98$ and $|Z'|<.3$ by the product rule. Thus $R_B=w^2/Z<.71$ and $|R_B'|<1.6$. In particular $tL(1/4,1)$ increases since $.75-2t(.71)-t^2(1.6)>0$.
* The bracket in the sum is $sD/4$, where
$$
 D=C^2-1+(1-1/C)(1-s)-t(R_{C^2}-R_1/C).
$$
Here $D>.5625-.07(.71)>.51$ and $D'>-.15-.71-.07(4)>-1.15$, since $|(R_{C^2}-R_1/C)'|<4$. Hence $(tPsD)'/(Ps)\ge(1-1.4t)D-1.15t>0$.

This proves strict decrease. Substitution at the two rational endpoints gives
$$
 \Delta(l,c(l))>0>\Delta(r,c(r)),\qquad
 l=\frac{69105354870512716007925}{10^{24}},\quad r=l+10^{-24}.
$$
The bounds on $C_0$ follow by evaluating $c$ at the same endpoints. The [reproduction script](boundary.py) evaluates the two signs directly by summing posterior moments. The argument needs no polynomial root counts or interval subdivision.

## One explicit family

Set $C=1.2842033101993801824374$, $p=.262878973808314909147472$ and $\epsilon=10^{-27}$. Take the four largest abilities to be
$$
 (p-2\epsilon,p-\epsilon,p,Cp).
$$
For every $0<a_1<a_2<a_3\le10^{-52}$ precisely the six orders starting with 4563 maximize reliability.

The [exact calculation](boundary.py) compares the 24 four-vote permutations. The advantage of 4563 over the best other permutation exceeds $9\cdot10^{-31}$. Its last ability exceeds the preceding unanimous magnitude by more than $7\cdot10^{-24}$, and the minimum final magnitude exceeds $4\cdot10^{-24}$. These rational comparisons verify the [three inequalities for six ties](../four_rotation/tails.md). A separate 5,040-order scan checks the instance $(a_1,a_2,a_3)=10^{-52}(1/3,1/2,1)$.
