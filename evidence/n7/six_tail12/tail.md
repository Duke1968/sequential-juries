# Tangent derivative and old tail

Use [insertion notation](insertion.md) and let $K$ and $P$ denote the update and its probability at scale $t$. For incoming $v$ put
$$
 U=K(v,y),\quad V=K(-v,y),\quad p=P(v,y),\quad
 J(u)=P(u,1)(K(u,1)-w)_+^2 .
$$
Write $A(v^2)$ for the second moment after $y,1$. Since a dissent from the strongest always leaves magnitude below $w$,
$$
 wF(v)=w^2+A(v^2)-pJ(U)-(1-p)J(V).
$$
Use $A'\ge m_1m_y$. The final loss $(1-p)J(V)$ decreases in $v$. Consequently at $v=x/2$ the scaled slope is at least
$$
 \frac{m_1m_y}{2}-\frac{p'J(U)+pJ'(U)U'}{2x}.
$$
All arguments are active and the positive-part square is differentiable.

**Old tail.** Condition on an input magnitude $u$ to $w$. Copying leaves no gain since $w>d$. For a live output $r=K(iu,w)<d$ let $a=c/d,\ b=r/d,\ D=2+itu(w-iu)$. Ignoring early decisions and using the [moment bound](../moment/README.md), the two gains total at most
$$
 (d-r)^2/d+(c^2-r^2)_+/(4d).
$$
The transition probability is $rD^2/(4w)$. Including this and the factor $4w/d^2$ gives
$$
 \frac{D^2}4\, b\big[4(1-b)^2+(a^2-b^2)_+\big].
$$
The factor after $D^2/4$ is bounded by $b(1-b)(5-3b)\le1$. For $b\ge1/3$ use $b(1-b)\le1/4$. Below $1/3$ the polynomial is increasing.
