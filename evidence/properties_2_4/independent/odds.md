# Independent verification by likelihood ratios

Run `python3 -B run_odds.py` with Python 3.10+ and its standard library. Arguments to `verifier.py` are $n$, count in the higher band, lower center, higher center and common radius. Ranks start at zero.

Condition by symmetry on a first positive vote. Write $p,q$ for history masses in states $+,-$ and $z=q/p$. Correct mass is $p(1+E)$ with $E=0$ or $z-1$ at positive or negative majority. Initially $p=1/2+a_1/4$ and $z=R(1,a_1)$, indexing abilities by position. At an active voter of ability $a$, integrate the signal densities above $t=(z-1)/(a(z+1))$. With $h=\pm a$ signed by ballot, the child odds are
$$
R(z,h)=z\frac{Az+B}{Cz+D},\qquad
(A,B,C,D)=(1-h,3-h,3+h,1+h).
$$
Evaluate $R$ at opposite corners since
$$
(R_z,R_h)=\frac{(ACz^2+2ADz+BD,-4z(z+1)^2)}{(Cz+D)^2}.
$$
The positive-state ballot weights are $f=(1-t)(2+a(1+t))/4$ and $1-f$. Hence $E=fE_++(1-f)E_-$. Differentiate by the chain rule using
$$
f_z=-\frac{1+at}{a(z+1)^2},\qquad f_a=\frac{1-t^2}{4}+\frac{(1+at)t}{2a}.
$$
Weight each local ability derivative by incoming $p$. Copies leave masses unchanged. The check rejects threshold contact.

Integer intervals round outward at $10^{-64}$. One upper-band placement beats every other placement throughout the boxes. Its same-band position derivatives have disjoint enclosures. Swapping an inverted pair strictly improves accuracy by integrating their derivative difference along the exchange segment. Thus sorting by derivatives gives the unique optimum for every strict profile in the bands.

