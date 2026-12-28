# Moving the second-strongest voter from fifth to third

**Theorem.** Use units of $p=a_6$ with $t=p^2$ and $2\le C=a_7/p\le5/2$. If $x<y<z<1$, $z\ge11/20$ and $d>e$, then
$$
 \rho(x,y,z,C,1,d,e)<\rho(x,y,1,C,z,d,e).
$$
The proof uses a directed integer certificate. No relation between $z$ and $d,e$ is needed.

## 1. Integrating along a swap

Write $z_0$ for the original third ability. Increase $z$ from $z_0$ to one while decreasing $c=1+z_0-z$ at the same speed in position five. The law of the first two votes stays fixed. Conditional on those votes the magnitude $v$ is at most $3z_0/4$ after agreement or $z_0/2$ after a split. Vote three is always informative.

Use the [continuation formulas](../firstseven/README.md) with
$$
 D(q,z)=2+tq(z-q),\quad P(q,z)=(z+q)D(q,z)/(4z),\quad K(q,z)=(z+q)/D(q,z).
$$
For $q=\pm v$ write $P_3=P(q,z)$ and $u=K(q,z)$. Conditional on the first pair the scaled value $4C[(\rho-1/2)/p-C/4]$ is
$$
 \sum_{q=\pm v} P_3 u^2+\sum_{q=\pm v} A S,\quad
 M=2-tu(C+u),\quad k=(C-u)/M,\quad A=P_3 (C-u) M.
$$
Here $S$ is the normalized remaining gain after dissent by $C$. Confirmation leaves no gain. From the [moment formula](../moment/README.md) the first sum has derivative at least $z(1-tv^2)/2$ in $z$, by differentiating in squared ability and using $(2-tv^2)^2-t^2v^2z^2\le4(1-tv^2)$.

Use dots for derivatives along the path. We prove
$$
 \sum_{q=\pm v} -\dot{(AS)} < (7z+43c)/100-ztv^2/2. \tag{1}
$$
The scaled derivative then exceeds $.43(z-c)$, whose integral is zero. The score is continuous piecewise rational. At an isolated copying threshold the zero-mass branch drops out continuously, and a path lying on a threshold can use the copying formula. Integration therefore gives strict improvement.

## 2. Conditional cost

The following formulas follow by differentiation, with $m=t(C+2u)$,
$$
 \alpha=\dot u=2(1-tv^2)/D(q,z)^2,\quad \kappa=-\dot k=\alpha(1-mk)/M,
$$
$$
 B=-\dot A=(C-u)M\frac{q[2-t(z^2+q^2)]}{4z^2}+P_3\alpha[M+m(C-u)].
$$
Only $k<1$ needs consideration. Then $0\le\kappa<.54$ since $u\le7/8$, $m\le(2+2u)/4<1$, $M\ge2-u(2+u)/4>1.37$ and $\alpha\le2/(2-21/64)^2<.72$.

At input $r<d$ put
$$
 g(h,r)=(h-r)_+^2/(4h),\qquad
 U_\pm(r)=g(d,r)+P(\pm r,d)g(e,K(\pm r,d)).
$$
Extend by zero for $r\ge d$. Both are convex by the [agreement](../agreeseven/README.md) and [split](../splitseven/README.md) proofs, subtracting the linear baseline from the respective two-vote values. They coincide at zero with value at most $9d/32$ by $e\le d$. Thus for $r<d$ either function satisfies
$$
 (d-r)/4\le (d-r)/(4d)\le U(r)/(d-r)\le 9/32,
 \qquad U'(r)\le-U(r)/(d-r). \tag{2}
$$

If $k\ge c$ the fifth voter copies. On agreement followed by dissent at vote three, $S=0$. Otherwise $S=U_+(k)$ after agreement or $U_-(k)$ after a split. By (2) the cost $-\dot{(AS)}$ is at most $(9/32)[B(1-k)-A\kappa]_+$ in either case, since a positive cost requires $B>0$.

If $k<c$ put
$$
 F=2+tk(c-k),\quad J=2-tk(c+k),\quad H=(c+k)/F,\quad L=(c-k)/J,\quad Q=(c-k)J/(4c).
$$
The gain $S$ always includes $g(c,k)$. Add the entries in the indicated row.

| First pair and third ballot | Confirmation by voter five | Dissent by voter five |
|---|---|---|
| Agreement, confirmation | $(1-Q)U_+(H)$ | 0 |
| Agreement, dissent | 0 | $Q U_+(L)$ |
| Split, either | $(1-Q)U_-(H)$ | $Q U_-(L)$ |

Writing $Q_c,H_c,L_c$ for the negatives of path derivatives,
$$
 Q_c=\frac{k[2-t(c^2+k^2)]}{4c^2}-\kappa\frac{2+t(c^2-3k^2)}{4c},
$$
$$
 H_c=\frac{2(1-tk^2)+\kappa[2-t(c^2-2ck-k^2)]}{F^2},\qquad
 L_c=\frac{2(1-tk^2)-\kappa[2-t(c^2+2ck-k^2)]}{J^2}.
$$
Both magnitude rates are positive by the bound on $\kappa$. With $Y=(c-k)/(2c)$ the common cost from $g(c,k)$ is
$$
 B(c-k)Y/2 + A Y(1-Y-\kappa).
$$

## 3. Eliminating the final two abilities

Define
$$
 h=[B(1-Q)-A Q_c]_+(1-H)-A(1-Q)H_c,\qquad
 l=\tfrac9{32}[(BQ+A Q_c)(1-L)-A Q L_c]_+.
$$
The additional costs in the first two rows are bounded by $(9/32)h_+$ and $l$ respectively. In fact for $d>H$, (2) bounds the confirmation cost by
$$
 ([B(1-Q)-A Q_c](d-H)-A(1-Q)H_c)\,U(H)/(d-H)
 \le (9/32)h_+-(-h)_+(d-H)/4 .
$$
For $d\le H$ it is zero. Similarly the dissent cost is at most $d\,l$ because a positive contribution requires $BQ+A Q_c>0$, $d-L\le d(1-L)$ and $d\le1$. These arguments also cover the third row. Maximizing the resulting affine bounds on $[0,H]$ and $[H,1]$ bounds the combined cost there by
$$
 (9/32)h_++\max\{H l,\ l-(-h)_+(1-H)/4\}.
$$
The negative term keeps the benefit of decreasing $H$ when the dissent cost is large.

## 4. Reproduction

The [integer verifier](verify.cpp) encloses the preceding costs separately at $q=v,-v$ and tests their sum against (1). It uses multiples of $2^{-24}$ rounded outward and signed overflow traps. The starting box has $11/20\le z,c\le1$, $0\le v\le3/4$ or $1/2$, $0\le t\le1/4$, $2\le C\le5/2$. Clip by $z+c\ge31/20$, the bound on $v$ in §1 and $tC^2\le1$. The upper bounds on $u$ are $7/8,1/2,3/4$ respectively, by $K(v,z)\le(v+z)/2$ and $K(-v,z)\le z/2$. Use $k\ge1-u/2$, $P_3\le1$ and $H\le c$. Take the larger applicable bound on boxes meeting $k=c$ and retain zero if a threshold might eliminate the gain. Unresolved boxes split into closed halves on the widest coordinate weighted by $(4,5,3,6,2)$. Run [the certificate](run.sh) for 3,201 agreement and 1,510,371 split leaves. The [exact comparisons](check.py) are separate diagnostics.
