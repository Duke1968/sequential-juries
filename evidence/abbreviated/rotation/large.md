# Accounting for the two split histories

Take $0<x\le h<1$, $h\ge K(x/2,1)$ and $0<w\le z\le1$ at any scale $0<t<1$. Compare $(x,h,1,z,w)$ to $(x,1,h,z,w)$ as in the [agreement estimate](agreement.md) and the [split estimate](split.md). The latter leaves only $z\ge o=K(M_1,h)$. We write
$$
 p=x/2,\ d=1-h,\ q=tp,\ G=1+h,\ \lambda=h+p^2,\ N=4(h-p^2),
 \qquad n=G+4p-q\lambda,\quad m=G-4p+q\lambda.
$$
Set $f=1-p$, $g=h-p$, $U=U_h$, $V=U_1$, $M=M_h$, $J=M_1$. We have $V+J\ge1$ by adding the two fractions.

Use the history notation and common denominators of [the split estimate](split.md). To avoid subscripts write
$$
\begin{array}{c|ccccc}
 &\alpha_j&\beta_j&H_j&X_j&n_j\\ \hline
 A&\alpha=1-U&\beta=h-V&A=2-tU(1+U)&X& n\\
 S&\mu=1-M&\nu=h-J&S=2-tM(1+M)&Y& m .
\end{array}
$$
Thus
$$
 X=(1+p)[2h-1-p+qh(1-p)](1+\kappa_p),\quad
 Y=(1-p)[2h-1+p-qh(1+p)](1+\kappa_{-p}).
$$
Use $\Delta$ for the new minus old difference scaled by $16h/d$. The changes of mass times magnitude on $A,S$ are $N+B-F,F$ respectively, where $B$ is the baseline and $F=m\mu+Y$. Write $K$ for split then agreement, and $T=N-F$ for the **decrease** of mass times magnitude on $K$.

The new $S$ magnitude $r=\mu/S$ satisfies $r\le1/(2+M)\le8/17$. Here $M\ge(h-p)/2\ge1/8$. The actual old magnitude $s=\nu/S^0$ is at most $r$ by posterior monotonicity. All $A$ magnitudes are smaller than the corresponding $S$ magnitudes. The bound $o\ge9/19>8/17$ is proved below.

Let $W$ be the scaled increase in old $S$ mass on replacing $S^0$ by $S$. Then
$$
 W=t(1-p)E_1(h-J)\,[\kappa_{-p}(h+J+M)-M]\ge0.
$$
Writing $P$ for a history's mass and $k$ for its magnitude, we have
$$
 \Delta P_S=mS+W,\qquad
 \Delta(Pk^2)_S=\frac{m\mu^2+Y(\mu+\nu)}S-Ws\nu/S,\qquad
 -\Delta P_K=D+W,\quad D=mS+4p(2-t\lambda).
$$
The second identity uses preservation of the product $Pk$ in the old order. The third follows since $S,K$ partition the split.

## Collecting terms

Let $e(k)=\phi(k)+J_+(k)$ be the aligned gain and $R(k)=(5z^2-8kz+3k^2)/4$. The following calculation isolates the terms requiring the sharper slope estimates in the [next argument](general.md). Suppose on smooth pieces (using the left derivative at $z$)
$$
 (4ze)'(k)\ge R'(k)-tz/16\quad(s\le k\le r),\qquad
 R'(k)\le(4ze)'(k)\le R'(k)+2z/3\quad(o\le k\le z).
$$
The first inequality bounds the change in the correction between $s$ and $r$ on the old mass. Discard the nonnegative correction on the excess $S$ mass. The scaled old mass times $r-s$ is at most $Y$, since replacing the old denominator by $S$ increases that mass and reduces $s$. Hence
$$
 4z\Delta(Pe)_S\ge\tfrac54\Delta P_S z^2-2Fz+
 \tfrac34\Delta(Pk^2)_S-\tfrac14\Delta P_S(z^2-r^2)-tYz/16 .
$$
On $K$, integration to $z$ gives $4ze(o)\le R(o)$. Use the supporting line to the convex function $4ze$ at $o$, taking the left slope if $o=z$. Its linear part is multiplied by the scaled new mass times the magnitude change, $O=(D+W)o-T$. Thus with $O_-=(-O)_+$,
$$
 4z\Delta(Pe)_K\ge -\tfrac54(D+W)z^2+2Tz+
 \tfrac34[(D+W)o^2-2To]-2zO_-/3.
$$
On $A$ the correction costs at most $Xz/4$ by $-J_-'\le1/16$. Indeed the original old mass and magnitude gap are bounded above by their common-denominator versions, and the excess new mass is nonnegative. For the fourth gain use the common denominator first, giving the combined lower bound
$$
 nAz^2-2(N+B-F)z+\frac{n\alpha^2+X(\alpha+\beta)}{A}-Xz/4 .
$$
Restoring the old denominator in the fourth gain adds $W_A(z^2-s_A\beta/A)$, with $W_A,s_A$ defined in the next argument. Adding $4Bz$ and collecting terms, the coefficients of $z^2$ and $1$ before the $W_A,W$ corrections are
$$
\begin{aligned}
 H&=nA-mS/4-5p(2-t\lambda),\\
 C&=\frac{n\alpha^2+X(\alpha+\beta)}A
 +\frac{m\mu^2+3Y(\mu+\nu)/4}{S}
 +\tfrac34(Do^2-2To).
\end{aligned}\tag{1}
$$
The term multiplying $W$ is $3(o^2-s\nu/S)/4-(z^2-r^2)/4$. Subscript zero throughout denotes formal substitution $t=0$, even if the voting pattern would change there.
