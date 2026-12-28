# A direct ADO comparison at large physical scale

**Lemma.** If $a_5\ge1/2$, $Y\ge1/2$ and $q\le7Y/20$, ADO strictly improves on both 02431 and 12430.

Apply the [triangular comparison](reserve.md) first. Otherwise denote either rival by $(x,y,1,z,w)$ and set
$$
 a=x/z,\quad c=\max(x,w)/z=q/Y,\quad b=y/z,\quad p=a/b,
 \quad d=1/z,\quad t=a_5^2,\quad T=t/d^2 .
$$
Then $1/4<c\le.35$, $.8<b\le1$, $0\le p\le7/16$, $1\le d\le2$. The ADO order starts with $y,z$ and has fourth ability $cz$. We measure all advantages in units $z^2/64$. Decimals are exact rationals.

## Basic bounds

In the [baseline formula](small.md), write $64B(x,y)=4y^2+C(i,j)x^2$, $i=tx^2,j=ty^2$. Then
$$
 C(i,j)=3-j+j^2/4+
 \frac{i[16-8j+j^3-(3-j+j^2/4)i]}{64-(16+4j)i+i^2},
 \qquad
 3-j+j^2/4+9i/64\le C(i,j)\le3-.55j.
$$
For the lower bound, after subtracting $9/64$ from the quotient multiplying $i$, the numerator with denominator cleared is concave in $i\in[0,j]$. At zero it is nonnegative. At $i=j$ the requisite inequality is $448-560j+91j^2+48j^3\ge0$, decreasing to $27$. For the upper bound use $(16-8j+j^3)/(64-16j-3j^2)\le.45-.25j$ by clearing the denominator. Thus ADO has baseline advantage at least
$$
 B_*=4-b^2-3a^2+Tb^2(-1+9b^2/64+.55a^2+T/4).
$$

On agreement put $l=U/z=(b+a/2)/(2+Ta(b-a/2)/2)$. Then
$$
 l\ge b/2+(2-T)a/8
$$
by multiplication using $(b+(2-T)a/4)(b-a/2)\le1$. Hence $l(d+l)\ge b^2 J$ for $J=.75+(2-T)p/4$. By the agreement bound in the small-voter lemma the conditional suffix gain is at most
$$
 A=64/27-(64/27)Tb^2J+(16/27)T^2b^2J^2 ,
$$
using $D=2-Tl(d+l)$ in $16D^2/27$. For a split, the fifth gain is always at most $\kappa d$ with $\kappa=64c^2/27$ by the same lemma. Write $P=(2+p)/4$ and $Q=1-P$ for lower and upper bounds on the two opening probabilities, respectively.

## The range $d\ge4/3$

Here take $J=11/12$ in the agreement bound since $l(d+l)\ge (b/2)(4/3+b/2)$. Use the split bound $64/27+2\kappa$ from the small-voter lemma. This dominates $A$, so the sufficing difference is
$$
 B_*-PA-Q(64/27+2\kappa)>0.
$$
Its constant in $T$ is at least $3-3a^2-64/27-2(.5-a/4)\cdot64(.35)^2/27>0$ by concavity in $a\in[0,.35]$. The remaining terms are nonnegative since after division by $Tb^2$ they are at least $-.91+32J/27+T(1/4-8J^2/27)$.

## The range $d\le4/3$

Put $L=d-1$ and $m=M/z\ge(b-a/2)/2$. Both fourth votes after a split are informative since $K(M,1)/z\le(d+m)/2<1$. The conditional fourth gain equals
$$
 4[d(2-d)^2+(C(4tM^2,t)d-4)m^2].
$$
Indeed the third magnitudes have mean $(1+M^2)/2$ and second moment $(1+C(4tM^2,t)M^2)/4$ by the baseline identity for opening abilities $2M,1$. Hence the split suffix gain is bounded by
$$
 S=4-(1+.55T)(b-a/2)^2+\kappa-[4-3(b-a/2)^2-\kappa]L
$$
using $d(2-d)^2\le1-L$. Also $S\ge A$. In fact
$$
 S\ge 8/3-.55T,\qquad A\le64/27-(16/9)Tb^2+T^2 b^2/3
$$
by taking $J=.75$ as a lower bound. The difference is positive since $b>.8$. Thus ADO's advantage before including its suffix is at least
$$
 B_*-PA-QS=I+Tb^2R+LQ[4-3(b-a/2)^2-\kappa],
$$
$$
 I=44P/27-b^2-3a^2+Q[(b-a/2)^2-\kappa],
$$
$$
 R=-1+9b^2/64+.55a^2+(64/27)PJ+.55Q(1-p/2)^2
   +T(1/4-16PJ^2/27).
$$

For fixed $b,c,T,L$ this lower bound is concave in $p$, so use $a=0,c$. Indeed $I_{pp}\le-5.25 b^2$ and $R_{pp}\le1.1b^2+16/27+.4125<2.11$. The coefficient of $L$ is concave. For $a=0$, $I\ge22/27-.5-\kappa/2>0$ and $R>0$. For $a=c$ the same concavity applies in $p=c/b$ since the additional term $-Q\kappa$ is concave. We will use only affine lower bounds on the ADO suffix in $c$, so it suffices to check the two endpoints $a=c=.25,.35$.

At these endpoints the following constants suffice.
$$
\begin{array}{c|ccc}
 a & i & s & r\\ \hline
 .25 & .001 & .525 & .09\\
 .35 & .25 & .65 & .17
\end{array}
\qquad
 I\ge-i+.63(1-b^2),\quad
 R\ge s-rT-.141(1-b^2),\quad
 Q[4-3(b-a/2)^2-\kappa]\ge.68.
$$
For $I$ and the last bound, differentiate in $b$ at fixed $a=c$. The first derivative of $I$ divided by $-2b$ equals $1-Q(1-a/(2b))+a[44/27-(b-a/2)^2+\kappa]/(8b^3)>.63$, and the coefficient of $L$ decreases. For $R$ the terms involving $P,Q,J$ increase together in $p$: use $J\in[.75,1]$, $J_p\ge.25$ to bound their derivative below by
$$
 (16/27)(.75)^2+(64/27)(.5)(.25)(.5)-.55(.75)>0 .
$$
Thus use $p=a$ in those terms. At $b=1$ the constant and linear terms of $R$ are at least $s-rT$ and the quadratic and cubic terms sum to a nonnegative quantity by substitution.

The resulting lower bound is
$$
 -i+sT-rT^2+(.63-.8T)(1-b^2)+.68L . \tag{1}
$$
For $T\ge.45$ it is positive by checking $T=.45,1$ at both endpoints in the table.

## Retaining ADO's agreement gain when $T\le.45$

Let $l_0=(1+b/2)/(2+Tb(1-b/2)/2)$, $D_0=2-Tl_0(d+l_0)$. Following ADO's opening agreement and third-vote dissent, the remaining magnitude divided by $z$ is $(d-l_0)/D_0$. The unconditional fourth gain from this history is at least
$$
 (2+b)(d-l_0)\frac{[cD_0-(d-l_0)]_+^2}{cD_0}.
$$
Here $l_0\le.75$, $d-l_0\le.25+L+(1-b)/4+3T/32$ since $l_0\ge(.75-(1-b)/4)/(1+T/8)$, and
$$
 (2+b)(d-l_0)\ge (2+b)[.25+L+(1-b)/4]\ge A_0=.75+2.8L .
$$
Take $\omega=.5-1.5L\ge0$. Using $(x-y)_+^2/x\ge(2\omega-\omega^2)x-2\omega y$ and $D_0\ge2-.75T(1.75+L)$, the gain is at least the affine function of $c$
$$
 A_0[(2\omega-\omega^2)c(2-.75T(1.75+L))-2\omega(.25+L+(1-b)/4+3T/32)] . \tag{2}
$$
In adding this to (1), absorb the term in $1-b$ since $A_0\omega/2<.2$ and $.63-.8T\ge.27$. The remainder increases in $T$: its derivative is at least
$$
 s-.9r-2A_0\omega(.554+.263L)>0.
$$
Indeed $2A_0\omega(.554+.263L)\le.4155+.502L-4.5L^2<.43$. Substitute $T=1/[4(1+L)^2]$ and multiply by $(1+L)^4$. At $c=.25$ all eight coefficients are positive. At $c=.35$ the polynomial is at least
$$
 .025+.298L-.369L^2-1.054L^3>0
$$
since $0\le L\le1/3$ and all higher coefficients are positive. This proves the comparison.
