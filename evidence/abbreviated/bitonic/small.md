# Baseline and suffix bounds for increasing openings

Consider $(x,y,1,z,w)$ in normalized units, with $0<x\le y\le1$ and $0<w\le z\le1$. Put $a=x/z$, $c=w/z$ and $t=a_5^2$.

## Baseline

Let $B(x,y)$ denote the value through vote three, less $1/4$. Set $i=tx^2$, $j=ty^2$, $L=64-(16+4j)i+i^2$. The two posterior magnitudes at the second vote, with probability $P$ of agreement, are
$$
 U=\frac{2(2y+x)}{8+tx(2y-x)},\qquad M=\frac{2(2y-x)}{8-tx(2y+x)},\qquad
 P=\frac{(2y+x)[8+tx(2y-x)]}{32y}.
$$
The conditional Bayes gain of a vote at magnitude $k$ with normalized ability $s$ is $g(s,k)=(s-k)_+^2/(4s)$. Consequently $4B=PU^2+(1-P)M^2$. Substitution gives
$$
 64B=4y^2+4x^2[48-16j+4j^2-(8+j)i]/L,
 \qquad
 (3-j+j^2/4)x^2\le64B-4y^2\le3x^2 .
$$
For the lower bound use
$4[48-16j+4j^2-(8+j)i]-(3-j)L=16j^2+i[16-8j-4j^2-(3-j)i]\ge16j^2$
and $L\le64$. For the upper bound, the two magnitudes have constant mean $y/2+x^2/(8y)$ and their support contracts as $t$ increases, so the second moment is maximal at $t=0$.

Write $Y=\max(y,z)$, $R=\min(y,z)$, $b=R/z$, $T=tY^2$, $d=1/z$. ADO receives at least $1/4+B(R,Y)$ since both opening abilities weakly exceed $R,Y$ in the respective positions. The baseline increases in both arguments since $L^2B_y=8y(4-i)^3$ and $L^2 B_x=2x[192-64(i+j)+4(i-j)^2+i^2+12j^2+4i^2j]$. The bounds above give
$$
 \frac{64[B(R,Y)-B(x,y)]}{z^2}
 \ge4-(1+T-T^2/4)b^2-3a^2. \tag{1}
$$

## Suffix after agreement

Measure gains conditional on the opening history in units $z^2/64$. We have $y/2\le U\le3y/4$, $M\le y/2$. A dissent from magnitude $U$ has mass $(1-U)D/4$ and leaves magnitude $k=(1-U)/D$, where $D=2-tU(1+U)$. If $k<z$, a fourth vote against the leader leaves magnitude $(z+k)/(2+tk(z-k))\ge z/2$, so the fifth voter cannot help when $c\le1/2$. At $k\ge z$ neither voter can help. Setting $v=k/z$ bounds the conditional fourth gain by
$$
 4D^2v(1-v)_+^2\le16D^2/27
 \le A=64/27-16Tb^2/9+T^2b^2/3.
$$
Indeed $D\le2-3ty^2/4=2-3Tb^2/4$.

## Suffix after disagreement

For either third vote, the fourth voter faces magnitude $k$ aligned with the majority. When $k<z$, the possible fifth-vote gain weighted by the fourth vote, before rescaling, is
$$
 \frac{w^2D^2}{16z}v(1-v)_+^2\le \frac{w^2}{27z},\qquad
 D=2-tk(z+k),\quad v=(z-k)/(wD).
$$
When $k\ge z$ this gain vanishes. In units $z^2/64$ the upper bound is $64dc^2/27$.

At fixed $M$ the two magnitudes after vote three have constant mean $(1+M^2)/2$. Their support contracts from $[(1-M)/2,(1+M)/2]$ as $t$ increases. Since $g(z,k)$ is convex in $k$, the expected fourth gain is at most its value at $t=0$. Put $m=M/z$, $m_0=(b-a/2)_+/2$. Then $m_0\le m\le d/2$ by the formula for $M$. With $f(a)=a(2-a)_+^2$, the fourth upper bound in the chosen units is
$$
 2[f(d-m)+f(d+m)].
$$

* For $1\le d\le4/3$ this is $4[d(2-d)^2+(3d-4)m^2]$, maximal at $m=m_0$. It is at most $4(1-m_0^2)-(d-1)$, since $d(2-d)^2=1-(d-1)-(d-1)^2+(d-1)^3$ and $m_0\le1/2$.
* For $d\ge4/3$ hold $m/d\le1/2$ fixed. Both arguments of $f$ are at least $2/3$, so the expression decreases and is at most its value $64/27$ at $d=4/3$.
