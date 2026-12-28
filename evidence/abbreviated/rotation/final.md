# Positivity of the final quadratic for the unrestricted rotation

**Lemma.** Take $1/2\le h\le1$, $0\le p\le h/2$, $0\le t\le1$ and $9/19\le z\le1$. Use the zero-scale constants
$$
 H_0=3(1+h)/2,\quad
 8L_{*0}=-8h^2+2hp-14h+11p^2+14p-5,
$$
$$
 16C_0=4h^3+12h^2+9h+4-(6h^2+21h+3)p-(6h+21)p^2.
$$
Then
$$
 \Phi=H_0z^2+L_{*0}z+C_0
 +\frac{t}{8}[-(9h+41p)z^2+(12hp-h)z]
 +t^2(6p^2z^2+2h^3/5)>0 .
$$

## Two tangent inequalities

Put $u=1-z\in[0,10/19]$. Subtract two squares,
$$
 \Psi=\Phi-6z^2(tp-3/10)^2-\frac{2h^3}5(t-1+3u/2)^2.
$$
This is affine in $t$ and concave in $p$ since $8\Psi_{pp}=22z-21-6h<0$. Hence we only need $p=0,h/2$ and $t=0,1$. In each case write $\Psi=A+Bu+Cu^2$.

## At zero scale

At $p=0$ we have
$$
 A=117/200+5h/16-h^2/4-3h^3/20,\quad
 B=6h^3/5+h^2-5h/4-259/200,\quad
 C=24/25+3h/2-9h^3/10.
$$
By concavity of $A,C$ and monotonicity of $B$, these are at least $199/400,-38/25,39/25$ respectively. The resulting quadratic has negative discriminant.

At $p=h/2$, $\Psi$ is concave in $h$. Indeed the quadratic and cubic coefficients are $-49/64+17u/32$ and $-69/160+6u/5-9u^2/10$, both negative on this range. At $h=1/2,1$ respectively the values are
$$
 (5112u^2-6639u+2837)/3200,\qquad
 (2496u^2-2702u+771)/1600.
$$
The first has negative discriminant. The second decreases up to $u=10/19$, where it is positive.

## At unit scale

The two triples are
$$
\begin{aligned}
 p=0:\quad
 A&=13h^3/20-h^2/4-15h/16+117/200,\\
 B&=h^2+9h/8-259/200,\qquad C=24/25+3h/8-9h^3/10,\\
 p=h/2:\quad
 A&=59h^3/160-h^2/64-147h/160+117/200,\\
 B&=-7h^2/32+71h/40-259/200,\qquad C=24/25-31h/80-9h^3/10 .
\end{aligned}
$$
In both cases $A>0$. For the first use $j=h-5/6$ and
$$
 A=17/2700+j^2(11/8+13j/20).
$$
For the second put $j=12h-11\ge-5$. Then
$$
 1382400A=18959-2055j+(9585+295j)j^2>0
$$
by completing the square.

Take $h_*=3/4$ in the first case and $5/6$ in the second. For $h\ge h_*$ both $B$ are positive by monotonicity. In the first case $C>0$. In the second $B+10C/19$ is concave in $h$ with positive endpoint values. Thus $B+Cu\ge0$ in both cases.

For $h\le h_*$ both $C$ are positive. We verify $4AC-B^2>0$ by completing the following short products. For $p=0$ set $v=3-4h\in[0,1]$. Then
$$
 204800(4AC-B^2)=8383+v(71574-26539v)
 +v^3(21972-10415v)+v^5(1926-117v).
$$
For $p=h/2$ set $v=5-6h\in[0,2]$. Then
$$
 33177600(4AC-B^2)=303671+v(2054140-141150v)
 +v^3(906684-279185v)+v^5(28080-944v).
$$
Each parenthesis is positive throughout its indicated range. This proves the lemma.
