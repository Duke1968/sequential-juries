# Ordering the last pair

Use physical abilities in this section. A decided history makes the pair irrelevant. At every other history one side leads by one vote. Call it A, let $s=2\Pr(A\mid h)-1$ and let $1\ge a>b>0$. The prefix distribution is unchanged. By [the conditional suffix formula](../common/README.md), for the ordered pair $(x,y)$ correctness minus $1/2$ is
$$
 R(x,y)=\begin{cases}
 s/2,&s\ge x,\\
 -s/2+(y+s)_+^2/(4y),&s\le-x,\\
 L_x+(x-s)(yH_x-x+s)_+^2/(16xyH_x),& |s|<x,
 \end{cases}
 \quad L_x=\frac{x^2+s^2}{4x},\quad H_x=2-s(x+s).
$$

**Herding cases.** For $|s|\ge a$ both orders agree. For $b\le s<a$ the ascending pair stops at $s/2$, strictly below $L_a$. For $-a<s\le-b$, put $r=-s$. The ascending pair attains $L_a$ after the first voter forces a tie. The descending pair also attains $L_a$, since
$$
bH_a-a+s=2(b-r)-(a-r)(1-br)\le0.
$$

**Interior, $|s|<b$.** Both $H_a,H_b$ are positive. The ascending correction is active since
$$
aH_b-b+s=(a-b)H_b+(b+s)(1-bs)>0.
$$
If $bH_a-a+s\ge0$, expansion gives
$$
R(a,b)-R(b,a)=\frac{(a-b)(1-s^2)^2K(s)}{16abH_aH_b},
$$
$$
K(s)=(a^2+b^2)(2-s^2)+2ab(1-s^2)
     +(a+b)s(2-s^2-ab)-2s^2.
$$
Writing $r=|s|$ gives $K(s)\ge K(-r)$, with
$$
K(-r)=(a(a-r)+b(b-r))(2-r^2)+2(1-r^2)(ab-r^2)
         +r[ab(a+b)-2r^3]>0.
$$

Otherwise $a>A=[s+b(2-s^2)]/(1+bs)$ and $A-b=(b+s)(1-bs)/(1+bs)>0$. On $[A,a]$ define
$$
E(v)=\frac{16vbH_b}{b+s}\big[L_v-R(b,v)\big].
$$
The preceding case gives $E(A)>0$ at the switch. Differentiation gives
$$
E'(v)=2H_b\,[v(2-s^2+bs)-b-s]>0,
$$
since the bracket has positive slope and equals $(b-s)(1+bs)>0$ at $v=b$. Thus $E(a)>0$.

This proves strict improvement exactly for $-b<s<a$ on a live history. Averaging over the common prefix proves the required weak comparison for all 60 ascending suffixes.
