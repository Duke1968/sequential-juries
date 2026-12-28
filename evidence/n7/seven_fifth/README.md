# A fourth-voter threshold against the strongest fifth

**Theorem.** Normalize by the maximum $M$, set $t=M^2$ and let $P,u$ be the probability and normalized posterior magnitude of agreement of the opening pair. Consider the fixed rotation
$$
(x,y,z,b,1,c,d)\longrightarrow(x,y,z,1,\operatorname{desc}(b,c,d)).
$$
It strictly improves correctness under either condition

1. $b\le9/20$.
2. $b\le1/2$ and at least one of $z\ge3/8$, $u\ge z$, $u\ge3/10$, $P\ge7/10$.

These exclusions include ties. The proof uses the [conditional certificates](certificate.md). The first threshold cannot simply be raised to $1/2$.

**Obstruction.** At $(1,20,400,4998,4999,5000,10000)/100000$, the zero-based order $0125643$ has all seven voters informative. It beats every order permuting the first three and last three separately around a strongest fourth by more than $1/50000$. Order $3456210$ beats the incumbent. The [exact check](check.py) uses both posterior gains and joint likelihoods.

## Combining histories

Sort $c\ge d$ by the [last-pair lemma](../suffix/README.md). Use expected final normalized magnitude, whose improvement is multiplied by $M/2$ for correctness. Write $A,B$ for the rotation gains conditional on opening agreement and split. The [one-vote formulas](../seven_latest/certificate.md) imply
$$
 u\le3/4,\qquad P\ge\max(1/2,u).
$$
Indeed in the active case $P/u=(2+t(x/2)(y-x/2))^2/(4y)\ge1$. A copy has $P=1$. The split magnitude is at most $1/2$.

Write $(a,k)=(.036,7/64)$ for case 1 and $(.043,1/12)$ for case 2. All terminating decimals are exact. By the certificates $B\ge-a$ since the signed margin after a split and one more vote is one. For case 2 first assume $z\le.75$ and either $u\ge z$, $u\ge.3$ or $P\ge.7$. The final section treats the rest.

On agreement, if $u\ge z$, the third copies. Then $A\ge\min(k,(1-u)^2/2)$, enough since for $u\le.6$ this exceeds $a$, and for larger $u$ it exceeds $2a/3\ge(1-P)a/P$.

Otherwise put $r=(z+u)/2$, $s=(z-u)/2$. Third-vote confirmation has probability at least $r/z$, magnitude at most $r$ and margin three. Dissent has margin minus one. Consequently
$$
 zA\ge r\min(k,(1-r)^2/2)-sa.
$$
If the minimum is $k$, then $A\ge(k-a)/2>a$ in case 1. In case 2, $u\ge.3$ gives $r/z\ge.7$ and $.7k-.3a>a$. Alternatively $P\ge.7$ gives $P(k-a)/2>(1-P)a$.

It remains to use $zA\ge f(r)-sa$ for $f(r)=r(1-r)^2/2$. Here $1/2<r\le7/8$ and $f'(r)<-a$, so this lower bound decreases in both $u$ and $z$.

* For $z\le.75$, use the weaker $a=.043$ in either case. When $u\le.6$, $zA\ge f(.675)-.075a>.75a$. When $u>.6$, $zA\ge f(.75)$ gives $A\ge1/32>2a/3$.
* For $z>.75$ only case 1 remains. On a split let $v\le.5$ be the magnitude after two. Third-vote dissent has magnitude at least $w=(z-v)/2$ and probability at most $w/z$. By the margin-one table its contribution to $zB$ is at least $-h$, for
$$
 h=\max\{.125(.036),.25(.027),.375(.018),.45(.009)\}=.00675.
$$
Confirmation gives magnitude at least $z/2$ and costs at most $.009z$ in $zB$, zero if $z\ge.9$.
* For $.75<z\le.9$, $zB\ge-.01485$. At $u\le.625$, $zA\ge f(.7625)-.1375a>.01485$. Otherwise $zA\ge f(.825)-.075a>.6(.01485)$ and $(1-P)/P\le.6$.
* For $z\ge.9$, $zB\ge-h$ and $zA\ge(1-u)[(1-u^2)/16-a/2]$. For $u\le.5$ this exceeds $h$. For $u\in[.5,.75]$, the concave function $u[(1-u^2)/16-a/2]$ exceeds $h$ at both endpoints.

## Extension when $b\le1/2$ and $z\ge3/8$

Suppose $u<z$. On agreement, confirmation by $z$ gives magnitude at least $z/2\ge3/16$. We can thus use $k=.11$. On a split write $e(w)$ for the piecewise upper bound on loss at margin one from the $1/2$ rows, taking $.043$ below $1/8$, the smaller bound at each shared endpoint and zero at or above $1/2$.

For $3/8\le z\le.75$, a third-vote copy or confirmation on the split branch costs at most $\ell=.0275$ since the resulting magnitude is at least $3/16$. At an active input $v$, dissent has probability at most $w/z$ and magnitude at least $w=(z-v)/2$. Hence
$$
 -B\le\ell+\sup_w w(e(w)-\ell)_+/z
 \le \ell+.0019375/z < (.11-.043)/2.
$$
This suffices when the minimum in the agreement bound is $.11$. Otherwise the $f(r)$ argument for $z\le.75$ applies unchanged.

For $z\ge.75$ the [rational checker](check.py) covers $(u,z)\in[0,.75]\times[.75,1]$ in 203 boxes. It uses
$$
 zA\ge r\min(.11,(1-r)^2/2)-s\,C,\qquad
 -zB\le .00705+zH.
$$
Take $C=.035$ if $s\ge.11$ and $.043$ otherwise. The dissent term $.00705$ bounds $\sup_w we(w)$. Confirmation costs at most $H=.0125$, reduced to $.0075$ at $z\ge.875$ and zero if $2z+u\ge2.5$. Indeed $v\ge(y-x/2)/2\ge u-.5$, so the last condition implies $2z+v\ge2$ and $K(v,z)\ge1/2$.

On each box use lower endpoints of $r$ and $p=\max(1/2,u)$, upper endpoints for the squared-gain input, $s$ and the costs. Accept when $p$ times the lower bound for $zA$ exceeds $(1-p)$ times the upper bound for $-zB$. Otherwise bisect a longest side, preferring $z$ on ties.

Thus $PA+(1-P)B>0$ in all claimed cases.
