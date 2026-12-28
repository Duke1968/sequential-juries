# Scalar comparison for the first–third swap

Use [the swap notation](unrestricted.md), with $7/12\le h\le x\le1$, $x/h\le3/2$, $y=49/100$ and $0\le t\le1$. Define
$$
 v=(x+h)/2,\qquad e=(x-h)/2\in[0,1/6],
$$
$$
 P=y^2G_*-2yU+T_*+W_*+3yY/2,\qquad Q=yG_*-U .
$$
We prove
$$
 G_*\ge3,\quad Q\ge-2(v-2/3),\quad P>1/1000+4(v-2/3)_+^2/3 . \tag{1}
$$
This suffices since the target quadratic is $G_*(z-y)^2+2Q(z-y)+P-1/1000$ and $z\ge y$.

## Monotonicity in the scale

Primes here denote $t$ derivatives. We have
$$
 G_*'\le-1/2-157H/40+11H^2/18=:g<0,
$$
using $24H/19\le xh\le4H/3$ and $S_5\ge5x^2h^2$. Also $Y_0\le19H/5$ since $Y_0/H$ decreases in $x\ge h$ and at $x=h$ decreases in $h\ge7/12$. Thus
$$
 Q'\le yg+3H/4-3H^2/8+3Y_0/10<0 .
$$

For $P$ note $I'=-J'=hx(1-x^2/4)/2$. The term involving $\mu_A'$ in $T_*'$ is nonpositive. The coefficient of $xI'$ in $P'$ is
$$
 23(c+b_0)/40-9(x+h-7/8)/32-y/3<0
$$
by $c+b_0\le5(x+h)/6-1$. For the remaining derivatives from $T_*$ use $c\le7x/18$, $\mu_A\le11/4$, $I\le9h/8$, giving
$$
 \mu_A c h/12+23xI(x+h)/480\le(3/25+23/160)H.
$$
Consequently
$$
 \begin{aligned}
 P'&\le y^2g+2y(3H/4-3H^2/8)-6y(7/12)/128
      +3y(19H/5)/20+(3/25+23/160)H\\
 &=-\frac{6358240H^2-9666936H+3843315}{28800000}<0
 \end{aligned}
$$
by the negative discriminant. All three assertions in (1) thus reduce to $t=1$.

## The leading and linear terms

At $t=1$,
$$
 160G_*=55v^4-104v^2+560+(392-210v^2)e^2+75e^4>480 .
$$
To bound $Q$, set $F=Q+x+h-4/3$. This is concave in $x$ since
$$
 24000 F_{xx}=7650h^2+6000hx^2-8955hx-60000h-11160x^2+6000x-8416<0.
$$
At $x=h,1$ the resulting functions of $h$ are respectively
$$
 \frac{1000h^5-2040h^4-74500h^3+45712h^2+60875h-29680}{48000},
$$
$$
 \frac{-1860h^4-13485h^3+27234h^2-27441h+16919}{48000}.
$$
Both are concave on $[7/12,1]$ by differentiation, with positive endpoint values.

## The constant term

We prove that at fixed $v$, $P$ is at least its diagonal value $P(v,v)$. Write $P=P(v,v)+\sum_{i=1}^6 C_i e^i$. For checking the multiplication use $H=(3v^2+e^2)/4$, $xh=v^2-e^2$, $S_5=5v^4+10v^2e^2+e^4$ and $x+h=2v$.

The tail starting at $e^3$ is nonnegative, since
$$
 \begin{aligned}
 230400 C_3&=34461+210800v+5247v^2-33200v^3>115200,\\
 2304000 C_4&=3130388-305295v-150000v^2>1152000,\\
 C_5&=(5247-33200v)/460800,\qquad C_6=-49/576 .
 \end{aligned}
$$
Moreover
$$
 230400000 C_2=16000000v^4+52353000v^3-402358240v^2+40075000v+31902023<0
$$
using $7/12\le v\le1$. Thus $C_1+eC_2\ge C_1+C_2/6$. With $u=1-v\le5/12$ the latter is positive since
$$
 \begin{aligned}
 1382400000(C_1+C_2/6)={}&3318783+232518480u
 +u^2(1380220760-1929061000u)\\
 &+u^4(1462777000-298800000u).
 \end{aligned}
$$

Finally let $s=v-2/3$. Direct substitution gives
$$
 \begin{aligned}
 55987200000 P(v,v)={}&277692572+2997147636s+54875659167s^2\\
 &+89102027160s^3+21248629560s^4+12776089500s^5+4519800000s^6 .
 \end{aligned}
$$
For $-1/12\le s\le0$, the right side after division is at least $.0049+.054s+.83s^2>.001$ by completing the square. For $s\ge0$, after subtracting $4s^2/3$ the lower bound $.0049+s(.053-.36s+1.59s^2)>.001$ follows by the negative discriminant. This proves (1).
