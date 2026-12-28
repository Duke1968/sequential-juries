# Inserting the strongest tail voter

Use expected normalized posterior magnitude divided by two. For an active vote of size $h$ at squared input $X$, write
$$
 M_h(X)=X+(h^2-X)(1-tX)^2/D_h,\quad
 D_h=(2-tX)^2-t^2 h^2X,\quad m_h=M_h'(0)=3/4-th^2/4+t^2h^4/16.
$$
The function is [increasing and convex](../moment/README.md), and $m_h$ decreases in $th^2$.

Let $r\le s$ sort $x,z$ and $a\le u\le h$ sort $x,z,H$. Compare the rival through four against the incumbent through three. The gain is at least $B+I$.

* From $x,1,z$ to $x,z,1$, the gain is at least
$$
 B=\frac{1-z}4\left[1-\frac{X+(1-X)C/4}{z}-\frac{(1+z)C}4\right],\qquad X=x^2/4,\quad C=1-tX/2.
$$
Indeed the first-moment identity gives the [adjacent formula](../seven_adjacent/secants.md). The [opening comparison](../six_front/active.md) gives $(M_1-M_z)/(1-z^2)\le C/4$ and $D_1\ge4(1-tX)(1-tX/4)$, giving $M_1(X)\le X+(1-X)C/4$. The bracket is positive by taking $C=1$ and testing $x=1$ and both endpoints of $z\in[5/6,1]$ by concavity. Sorting $x,z$ cannot decrease the first-pair second moment by the [pair lemma](../six_fourinc/moment.md), since an inversion requires $x>z\ge5/6$.
* Insert $H$ in $r,s$ before the maximum. Let $Y$ be the squared posterior after $a,u$. Jensen gives
$$
 \text{insertion gain}\ge[M_h(\mathbb E Y)-M_s(r^2/4)]/4\ge I.
$$
When $H\le s$ take
$$
 I=m_s\{H^2-(1-m_u)a^2\}/16\ge m_s m_u H^2/16
$$
by the [tangent argument](../six_highz/README.md). When $H\ge s$, $\mathbb E Y=M_s(r^2/4)\le W=(4s^2+3r^2)/16$. Since $D_H\le4(1-tX)$ on the active piece, take $I=(H^2-W)(1-tW)/16$.
