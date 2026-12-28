# Second moment of an opening pair

Take $1/2\le r<1$. Measure abilities and posterior bias in units of the stronger opening ability, whose physical square is $T\in[0,1]$. The first ballot of ability $h$ gives squared bias $h^2/4$. At input $v=\sqrt X\le h$ the second ballot has branch probabilities $(h\pm v)D_\pm/(4h)$ and output magnitudes $(h\pm v)/D_\pm$, with $D_\pm=2\pm Tv(h\mp v)$. Summing probability times squared output gives
$$
 M_h(X)=X+\frac{(h^2-X)(1-TX)^2}{(2-TX)^2-T^2h^2X}.
$$
Thus the increase in expected squared bias on reordering $(1,r)$ to $(r,1)$, divided by $1-r$, satisfies
$$
 F=\frac{M_1(r^2/4)-M_r(1/4)}{1-r}
 \ \ge\ f=\frac{1+r}{16}\left(1-\frac{T(1+(1-T)r^2)}4\right).
$$

**Proof.** Put $u=r^2$, $A=(8-T)^2-4T^2u$, $B=(8-Tu)^2-4T^2u$. Both denominators are at least $45$. Expansion gives $64AB(F-f)=T^2(1+r)H$, where
$$
\begin{aligned}
H={}&4u^4T^3(T-1)+u^3T(64-35T^2-17T^3)\\
 &+u^2(4T^4-35T^3+284T^2-384T-256)\\
 &+u(1792-384T-4T^3)+64T-256.
\end{aligned}
$$
The first term exceeds or equals $-4u^2$, the second is nonnegative, and $284T^2\ge35T^3$. Hence $H\ge-644u^2+1404u-256$. The latter is concave with values $219/4,504$ at $u=1/4,1$. This proves the bound, including its continuous limit at $r=1$.
