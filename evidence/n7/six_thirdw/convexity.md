# Convexity after two ordered ballots

Use physical abilities $0<b<c<1$, $B=b^2$, $C=c^2$, and set $t=1$ in [the moment map](gains.md). The expected squared magnitude after $b,c$ is convex in incoming squared magnitude $X$, with slope at least $m_bm_c$.

For $s=\sqrt{X/B}\le1$, $r=s^2$, define
$$
 U=2+Bs(1-s),\quad V=B(1+s)^2,\quad
 N(s)=(1+s)U[CU^4+(3-2C)VU^2-2V^2],\quad
 D(s)=4U^4-(4+C)VU^2+V^2 .
$$
Confirmation has probability $(1+s)U/4$ and posterior square $V/U^2\le B$. Dissent replaces $s$ by $-s$. Thus the expectation is $P/(4Q)$, where
$$
 P=N(s)D(-s)+N(-s)D(s),\quad Q=D(s)D(-s)>0 .
$$
Both are even. Differentiate in $r$. With $A=P'Q-Q'P$, [proof.py](proof.py) proves $A'Q-2AQ'\ge0$ by substituting $B=Cz$ and replacing each of $r,z,C$ independently by $u/(1+u)$. Clearing the positive denominators gives 11,970 positive coefficients and no negatives.

Jensen bounds the expectation below by $F_c(F_b(X))$ with equality at zero, proving the initial slope bound. Beyond $B$, the function equals $F_c(X)$. Since it dominates $F_c(X)$ to the left and agrees at $B$, convexity survives the join.

Consequently, in normalized units, inserting $w$ before $x,y,1$ increases the expected squared magnitude after $1$ by at least $m_x m_y m_1 w^2/4$. Indeed after $w,x$ the mean square exceeds $x^2/4$ by at least $m_xw^2/4$. Apply Jensen for the ordered pair $y,1$.
