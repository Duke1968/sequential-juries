# History probabilities

Normalize by $M$ temporarily. Put $T=M^2$, and for bias $u$ toward the specified vote and ability $b$ use
$$
 D_b(u)=2+Tu(b-u),\quad P_b(u)=(b+u)D_b(u)/(4b),\quad K_b(u)=(b+u)/D_b(u)
$$
on active inputs. A copy preserves the magnitude. Let $x,y,z$ be the first three abilities in these units. Reflect the opener to plus. At opening agreement and disagreement the magnitudes are $v=K_y(x/2)\le3/4$ and $m=K_y(-x/2)\le1/2$, with $m<v$. If $y$ copies only agreement exists and a tie after four requires the two last votes to agree against the first two, leaving magnitude at least $1/2$.

Let $s_u=K_z(u)$, extended by $s_u=u$ if $z\le u$, and $d_u=K_z(-u)$ when dissent is possible. The [main proof](README.md) uses the following magnitudes after **rescaling by $M/c$**.

| History | Magnitude in units of $M$ | Label |
|---|---|---|
| $+++-$ | $K_1(-s_v)$ | $h$ |
| $+--+$ | $K_1(-s_m)$ | $r$ |
| $+-+-$ | $K_1(-d_m)$ | $R$ |
| $++--$ | $K_1(d_v)$ | $J$ |

Thus $h\le r\le R$, $J\ge1$ and $R\ge1/2$. Other live 3–1 histories favor the leader. Since $s_v\le7/8,\ s_m\le3/4,\ T\ge4t$, monotonicity of dissent gives
$$
 h\ge \frac{1/8}{1-105t/32},\qquad r\ge\frac{1/4}{1-21t/8}.
$$
For $r+R\ge1$ it suffices to increase $z$ to one, decreasing both outputs. Then $s=s_m,d=d_m$ satisfy
$$
 (s+d-1)/(s+d)=T^2m^2(1-m^2)/[4(1-Tm^2)]\le T^2/16 .
$$
For either $u=s,d$, $K_1(-u)\ge(1-u)/2+7Tu/64$. Sum and rescale.

## Comparing masses

For $0\le u<z$ set $f_z(u)=P_z(u)P_1(-K_z(u))$ and $f_z(-u)=P_z(-u)P_1(-K_z(-u))$. Use $f_z(u)=P_1(-u),\ f_z(-u)=0$ for $z\le u$. The [polynomial checks](odds.py) prove
$$
 f_z(u)\ge f_z(-u)\quad(0\le u\le1/2),\qquad
 f_z(u)/P_1(-u)\ \text{nondecreasing on }[0,1).
$$
Indeed the latter ratio continues at one in value for $u\ge z$. For the former difference divided by $u$ use $u=X/2,\ z=u+(1-u)Y$. For the derivative of the ratio use $u=zX$. Denominators after cancellation are respectively
$4zD_z(u)^2D_z(-u)^2$ and $4z(1-u)^2D_z(u)^3D_1(-u)^2$.
In each numerator map every cube coordinate to $s/(1+s)$ with separate $s$ and clear denominators. All coefficients are nonnegative. Continuity handles endpoints.

Hence $p_r\ge p_R$ conditional on an opening split. Also
$$
 \frac{p_h}{p_r}=\frac{P_y(x/2) f_z(v)}{P_y(-x/2) f_z(m)}
 \ge\frac{f_y(x/2)}{f_y(-x/2)}\ge1
$$
when $p_r>0$. An absent history has mass zero.
