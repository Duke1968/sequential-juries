# Five voters and three comparisons

**Theorem.** Let $0<a_1<\cdots<a_5<1$. Two states have equal priors. Given the state, voters receive independent signals $s\in[-1,1]$ with respective densities $(1+a_i s)/2$ and $(1-a_i s)/2$. Each voter observes all earlier votes and votes for the posterior favorite. Let $\rho(\pi)$ be the probability that the majority is right. The digit $j$ denotes ability $a_{j+1}$. Then
$$
 \boxed{\max_{\pi\in S_5}\rho(\pi)=\max\{\rho(23410),\rho(13420)\}.}
$$
The equality allows ties. Normalize abilities by $c=a_5$, write the ranks as $p<q<r<Y<1$, and put $t=c^2$, $V=(\rho-1/2)/c$. The two candidates are ADO $(r,Y,1,q,p)$ and DADO $(q,Y,1,r,p)$.

## Sort the advantage over ADO

Write $\Phi(\pi)=[V(\pi)-V(\mathrm{ADO})]_+$. To prove $\Phi$ cannot decrease under a swap it suffices to show that the swap improves $V$ or that ADO does at least as well as the starting order. This distinction is necessary, as the example on the next page shows.

**Center the strongest voter.** By B sort the last pair in decreasing order. If the strongest is fourth, move that voter to third by C and sort the suffix again. If first, move that voter to second by D. If second, apply the rotation on the next page. Sort the first pair increasingly by D. Each step weakly increases $V$. We have reached
$$
                  (x,y,1,z,w),\qquad x<y,\quad z>w .
$$

**Apply three comparisons.** Each weakly increases $\Phi$ by the estimates on the next page.

1. If $y<w$, interchange positions two and five. Both pairs stay sorted, and now $y>w$.
2. If $x<w$, interchange positions one and five. Since $w<y$ and $x<w<z$, both pairs stay sorted. The last voter is now the weakest, $w=p$.
3. If $y<z$, interchange positions two and four. This places the second strongest voter second, $y=Y$.

Only $q,r$ remain for positions one and four. Their two assignments give DADO and ADO. Thus every order has $\Phi(\pi)\le\max\{\Phi(\mathrm{DADO}),0\}=\Phi(\mathrm{DADO})$. Both orders are feasible, proving the theorem subject to the stated comparisons.

## What the comparisons measure

Stop at the first majority $\tau$. Let $b_i$ denote the normalized ability in position $i$ and $m_i$ the public posterior bias divided by $c$ after vote $i$, with $m_0=0$. The value is a sum of conditional gains,
$$
 V=\mathbb E\sum_{i=1}^{\tau}g(b_i,|m_{i-1}|),
 \qquad g(b,u)=\frac{(b-u)_+^2}{4b}.
$$
Indeed the decisive vote names the public posterior favorite after that vote. Thus $V=\mathbb E|m_\tau|/2$. Before a vote the expected increment in half the absolute bias is $g$ by A. Summing over live histories proves the identity.

With the strongest third the first three terms give $1/4+\mathbb E m_2^2/4$, since $|m_2|\le1$. The only remaining terms are the gains on live histories at votes four and five. This separates the benefit of a stronger opening from the cost of weakening the last pair.

## Why the exchanges can be integrated

Along $(u,v)=(s,a+b-s)$, $a\le s\le b$, let $D(s)$ be the derivative of $V$. Suppose
$$
 D(s)>J(u,v),\qquad J(u,v)=-J(v,u),
$$
on the smooth pieces. Reflection $s\mapsto a+b-s$ cancels the integral of $J$, so the move improves $V$. Section A proves continuity and finiteness of the pieces, including copying. Letters refer to sections of the full proof. Decimals are exact.

## How the comparisons follow

**Strongest second.** Start with $(x,1,h,z,w)$, $z>w$. The posterior formula in A gives
$$
 K(v,b)=\frac{b+v}{2+tv(b-v)},\qquad U=K(x/2,1),\quad u=K(-x/2,1).
$$
Here $K(v,b)$ is the magnitude after a vote for the side with incoming bias $v$, when $|v|<b$. Thus $U,u$ are the magnitudes after opening agreement and disagreement.

* If $h\le U$, K moves $\max(h,z)$ into the opening pair with $x$. Its single argument includes the cases $h\le u$ and $u<h\le U$.
* If $h>U$ and $x<h$, AJ moves $h$ to second. Its proof uses U for $z\le K(u,h)$ and the paired histories AA and AG above that threshold.
* If $h>U$ and $x>h$, AC gives the sorted rotation up to $z=K(u,h)$. Above it AH exchanges $x,h$. Since $K(h/2,1)<K(x/2,1)<h<x$, the preceding case now applies.

**Second and fifth.** Here $x<y<w<z$. If $w\le z/2$, use Q. If $y\le z/2<w$, use N. If $z/2<y$, use P. N and P compare the increase from replacing $y$ by $w$ in position two with the fifth-vote secant O.

**First and fifth.** Here $x<w<\min(y,z)$. Let $X$ increase from $x$ to $w$ and $W=x+w-X$. If $y\le z/2$, Q gives ADO. For $z\le1/2$ use I with V. For $1/2<z\le.59$ use Z. For the rest, write the value as $F$ plus the remaining gains, with $F$ as in BD. It remains to bound the cost, the negative derivative of these gains divided by $W$.

* If $y>z$, use AE for $t\le1/4$. Otherwise AR and AS give ADO for $x+w\le.86z$, dividing at $z=3/4$. On the remaining path BD gives $F_X\ge(.0725-.014t)X\ge(.069-.0105t)X$. AU, AV and AW give cost below $.059-.0105t+.010X/W$, dividing at $W=z/2$. Apply reflection with $J=(.059-.0105t)(X-W)$.
* If $y<z$, put $b=y/z$. BE gives ADO for $x\le z/4$. For $t\le1/4$, AX leaves $X+W>.48(2-b)z$ and $X/z>1.3-1.6b$ if $b\le24/37$. For $t>1/4$, AY and AZ leave $X+W>.86z$. BD gives $F_X\ge TX$ with $T=.0725-.014t+(.012-.005t)(1-b)$. For $W\ge z/2$ use BF–BH to bound the cost by less than $T$. For $W\le z/2$ use BJ, except when confirmation after a split leaves an informative fourth vote but the fifth gain is strictly inactive. In that case take $d=W/z$ and use BI, whose cost is $C/d$. For $t\le1/4$, $bdT\ge.069/8>.006$. Otherwise $bd\ge b\max(.25,.86-b)\ge.1525$ by concavity on the two pieces and $bdT\ge.1525(.0585)>.0088$. Hence BI suffices. Apply reflection with $J=T(X-W)$.

**Second and fourth.** The sorted pairs with $w=p$ and $y<z$ force $(x,y,z)=(q,r,Y)$. BP proves the comparison. For $t\le1/4$, AQ uses a piecewise multiple of $y-z$ in the reflection argument. At larger scale BP also uses the antisymmetric difference $(w-z/2)_+-(w-y/2)_+$. The change in the probabilities of reaching the histories is included in both calculations.

## Why the first–fifth swap can reduce reliability

Consider the first–fifth swap near $X=W=0$, $y=z=t=1$, using the continuous limits from inside the domain. After vote four the absolute bias on live histories stays bounded away from zero. Indeed the possible third magnitudes there are $2/5$ and $2/3$, both below $z=1$. Thus sufficiently small $W$ adds nothing.

At the limit the opening magnitudes satisfy $U=M=1/2$, $U_X=-M_X=1/8$ and the opening masses are equal. Hence $F_X=0$ by symmetry in BD. The only other term is the gain after a split and confirmation,
$$
 C=Q\,p_*(1-r)^2/4,\qquad Q=1-P(X/2,1),\quad p_*=P(M,1),\quad r=K(M,1).
$$
Since $P(v,1)=(1+v)[2+v(1-v)]/4$ at $t=1$, we get $C=3/256$ and
$$
 C_X/C=-3/4-(2/3-8/3)/8=-1/2 .
$$
Thus the exchange derivative tends to $-3/512$. By continuity the swap strictly lowers $V$ for all sufficiently small $0<x<w$ with $y,z,t$ sufficiently close to one, in either order of $y,z$.
