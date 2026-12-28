# Sorting the opening pair before two weaker final ballots

Consider [six observations](../single/README.md), stopping at four votes
for either state or after the last observation. Use the posterior favorite
at stopping. Normalize by the strongest physical ability $M$ and write
$t=M^2$.

**Theorem.** For $0<y<x<1$, $0<z<1$ and $0<d<c\le1/2$, the order
$$
 (y,x,z,1,c,d)
$$
strictly beats $(x,y,z,1,c,d)$. Neither $z$ nor $x$ has a lower size
restriction. The proof uses three [certified scalar bounds](verify.cpp).
The upper bound on $c$ concerns only voters five and six. In particular
the result allows the second strongest to be arbitrarily close to the
strongest.

The [extension](high.md) covers stronger fifth voters, subject to
$d\le\min(K(1/2,c),3x/2)$ for $c\ge1/2$.

## 1. Two continuations

Use the score $4(\rho-1/2)/M$ and write $T_b$ for posterior averaging.
For prior magnitude $u<b$, signs $+,-$ denote confirmation and dissent.
Their posterior magnitudes and probabilities are $K(\pm u,b),P(\pm u,b)$,
where
$$
 D(v,b)=2+tv(b-v),\qquad
 K(v,b)=\frac{b+v}{D(v,b)},\qquad P(v,b)=\frac{(b+v)D(v,b)}{4b}.
$$
Else the voter copies. Thus $T_b(2|\cdot|)(u)=2u+g_b(u)$ with
$g_b(u)=(b-u)_+^2/b$.

Let $A(v)$ and $E(v)$ be the score after two agreements and after a
split, respectively, at magnitude $v$. The [continuation lemma](../sixstrong/trio.md#1-convexity-of-the-continuation-after-two-votes)
gives convexity of $A$ on nonnegative inputs, $A\le E$, and strict
increase of the even convex $E$ on positive inputs. Indeed in physical
units $Md<Mc\le M/2\le\theta(M)$. In particular $E$ is unstopped
because a fourth-ballot confirmation leaves magnitude at least $1/2$.

Use $u$ for the magnitude after ballot three and set
$$
 s=K(-u,1),\quad Q=P(-u,1),\quad V=T_c T_d(2|\cdot|),\quad
 L(s)=V(s)-2s.
$$
For $s<c$ put
$$
 R=K(s,c),\quad l=K(-s,c),\quad p=P(s,c),\quad
 W(s)=g_c(s)+p\,g_d(R),\quad N(u)=Q(1-p)g_d(l).
$$
For $s\ge c$ put $W=N=0$. Define
$$
 G(u)=Q L(s),\qquad
 H(u)=1+u^2+G(u),\qquad F(u)=1+u^2+QW(s)=H(u)-N(u).
$$
All arguments here are nonnegative.

We have $E=T_zH$. After opening agreement and confirmation by $z$,
ballot six can add gain only after dissent by voter four and confirmation
by voter five, so the value is $F$. After opening agreement and dissent
by $z$, observing all remaining ballots gives an upper bound $H$.
Therefore, with $q_v=P(-v,z)$ and $s_v=K(-v,z)$ for $v<z$,
$$
 A(v)\le T_z F(v)+q_vN(s_v).                                      \tag{1}
$$
Omit the last term on copying. The cancellation of the potentially
nonsmooth $N$ is the reason for separating these two continuations.

## 2. Opening weights

For $y\le x/2$ use the [copying comparison](../sixsort/README.md#2-sorting-the-first-pair),
which uses only the continuation properties in §1. Otherwise let $P,Q_*$
be the probabilities of agreement in the increasing and decreasing orders
and $U,V_*$ their agreement magnitudes. Denote the respective split
magnitudes by $b,f$ and set
$$
 \delta=Q_*-P,\qquad a=\frac{Q_*V_*-PU}{\delta},\qquad
 R_*=\frac{1-Q_*}{\delta}.
$$
The [opening weights](../moment/README.md) yield $\delta>0$, $b>f$
and $a\le x/2\le1/2$. By Jensen at $Q_*V_*=PU+\delta a$, the improvement
divided by $\delta$ is at least
$$
 E(b)-A(a)+R_*[E(b)-E(f)].
$$
It is positive for $b\ge a$. For $b<a$, the same opening weights give
$$
 a/b\le3/2,\qquad
 R_*(b^2-f^2)\ge6b(a-b)\ge(12/5)(a^2-b^2).                    \tag{2}
$$
Henceforth $f<b<a\le1/2$, so for $0\le v\le a$ every output of ballot
three is at most $3/4$.

## 3. Scalar estimates for the last ballots

On $0\le u\le3/4$ we use
$$
 \begin{array}{ll}
 F''\le 27/10, & -(\sqrt N)'\le 1/\sqrt5,\\
 G'\ge -u/5,\quad G''\ge-1, &\\
 G'\ge-3u/50,\quad G''\ge-33/50 & (u\le1/2).
 \end{array}                                                     \tag{3}
$$
Derivatives refer to smooth pieces. $F'$ is continuous with $F'(0)=0$,
$G'$ has only nonnegative jumps, and $\sqrt N$ is continuous.
At $s=c$, $W$ and $W'$ vanish since $d<c$, while $V$ is convex. Other
thresholds use positive-part squares. The square-root slope inequality
therefore integrates over all crossings. It is one-sided.

Here is the reduction of (3) to three scalar polynomial-rational bounds.
Only $s<c$ needs checking. Put
$$
 A_1=-Q'=[2+t(1-3u^2)]/4,\qquad
 h=-s'=[2-t(1+2u-u^2)]/D(-u,1)^2 .
$$
For any smooth $Y(s)$ the product with $Q$ satisfies
$$
 (QY(s))''=\frac{3tu}2Y+\frac{1-3tus}{2}Y'+Qh^2Y'',
$$
using $Qs=(1-u)^2/4$. The middle coefficient is nonnegative because
$s\le1/(2+u)$. Also $Qh+A_1s=(1-u)/2$.

**Lower bounds on $G$.** By the [two-vote slope formula](../five_slope/README.md),
$V'(s)\ge 2\beta(tc^2)s/c$ with $\beta(k)=(12-4k+k^2)/16$.
Indeed the normalized final ability $d/c\le1$, so concavity on the
mixed piece suffices. Moreover $V''\ge1/c$ on $0<s<c$ by the
[supporting-line bound](../sixstrong/README.md), multiplying its payoff by
four. Convexity and the linear copying tail imply $V'\le2$. Thus
$$
 0\le-L'(s)\le 2-11s/(8c),\qquad
 L(s)\le(c-s)(-L'(s))-(c-s)^2/(2c).
$$
The product identity gives $G''\ge-1$ and, if $u\le1/2$, the better
$G''\ge-21/32$ since $s/c\ge1/2$. For the first derivative,
$$
 G'\ge
 -\left(cA_1-\frac{1-u}{2}\right)_+\left(2-\frac{11s}{8c}\right)
 +\frac{A_1(c-s)^2}{2c}.                                         \tag{4}
$$
If $u\le1/3$ this is nonnegative using $c\le1/2$ and
$4(1-u)-3+3u^2=(1-u)(1-3u)\ge0$.
Else check the required lower bounds using (4).

**Upper curvature of $F$.** Write $D_+=D(s,c)$ and $J=(c-R)^2/c$.
Use
$$
 \begin{aligned}
 W &\le(c-s)^2/c+J,\\
 W'&\le[-2(c-s)+(2+tc^2)J/4]/c,\\
 W''&\le\left[2+\frac12\left(\frac{2+t(2cs-c^2+s^2)}{D_+}\right)^2\right]/c .
 \end{aligned}                                                     \tag{5}
$$
Indeed $g_d(R)\le J$ and $g_d'(R)\le0$. In $(p\,g_d(R))''$,
$p''\le0$, $2p'R'+pR''=(1+3tsR)/(2c)>0$, and the last term is bounded
by $2p(R')^2/R$ since activity requires $d\ge R$. Use (5) in the product
identity and check $(QW)''\le7/10$.

**Square-root bound.** Put $B=Q(1-p)$. When $l<d$,
$$
 -(\sqrt N)'=
 \sqrt{l/d}\,\sqrt{B/l}\,l' - \frac{B'\sqrt d}{2\sqrt B}(1-l/d),
$$
now with primes in $u$. Since $(1-p)/l=D(-s,c)^2/(4c)$,
$l'\le h/D(-s,c)$ and $Q\le s\le c$, the first coefficient
$\sqrt{B/l}\,l'$ is at most $h/2$. Also
$-B'\le A_1(1-p)$ and $1-p\le(c-s)/(2c)$.
By Cauchy and $l/d+(1-l/d)^2\le1$, it suffices to check
$$
 \frac{h^2}{4}+\frac{A_1^2(1/2-s)}{8Q}\le1/5.                     \tag{6}
$$

**Coverage.** The [integer verifier](verify.cpp) checks (4)–(6) by
outward arithmetic with denominator $2^{24}$ and trapped signed overflow,
using the [posterior enclosures](../five_positions/fifth.cpp).
It starts with three closed $u$ cells of width $1/4$ from 0 to $3/4$,
$t\in[0,1]$ and $c\in[1/8,1/2]$ since $s\ge(1-u)/2\ge1/8$.
Intersect with $s\le c$, discard empty intersections, and otherwise
bisect a widest side weighted by $(4,1,4)$ when needed.
There are 1,319 accepted leaves at maximum depth 17.

## 4. Propagating the estimates

Define $M_z(v^2)=T_z(|\cdot|^2)(v)$ and $k=tz^2$.
For active inputs $v\le a$, the [moment slope bounds](../five_inc/README.md#3-propagating-curvature-through-ballot-three)
are
$$
 \beta(k)\le M_z'(v^2)\le\beta(k)+13tv^2/20.
$$
Above copying the slope is one.

**Upper bound.** Since $(27/20)u^2-F(u)$ is convex and nondecreasing on
$[0,3/4]$ by (3), extend it linearly at the right and evenly to the left.
Averaging by $T_z$ preserves even convexity by the
[observation lemma](../opening/README.md). Add $\varepsilon|u|$ and take
a limit if needed. Hence
$$
 T_zF(a)-T_zF(b)\le \frac{27}{20}(M_z(a^2)-M_z(b^2)).
$$
When $z\le a$, (1) has no remaining term, so
$A(a)-E(b)\le(27/20)(a^2-b^2)$.

When $z>a$, let $r_v=K(v,z)$, $p_v=P(v,z)$,
$\ell=s_b-s_a\ge0$ and $j=r_b-s_b\ge0$.
Put $l_0=1/\sqrt5$ and $n=\sqrt{N(s_b)}$. Since $p_b\ge q_b\ge q_a$,
(3) gives
$$
\begin{aligned}
 q_aN(s_a)-T_z N(b)
 &\le q_a[(n+l_0\ell)^2-n^2-(n-l_0 j)_+^2]\\
 &\le 2q_a l_0^2\ell(j+\ell).
\end{aligned}
$$
The last inequality follows by maximizing the bracket in $n\ge0$.
Also $j+\ell\le r_a-s_a\le a$ by the
[one-observation identity](../five_inc/README.md#3-propagating-curvature-through-ballot-three).
For $v<z$,
$$
 q_v|s'_v|=\frac{(z-v)[2-t(z^2+2vz-v^2)]}{4zD(-v,z)}
 \le(2-k)/8\le1/4,
$$
since $D(-v,z)\ge2(1-v/z)$. Thus $q_a\ell\le(a-b)/4$.
Using $a/(a+b)\le3/5$, (1) now gives
$$
 A(a)-E(b)\le
 \left[\frac{27}{20}\left(\beta(k)+\frac{13}{80}\right)
       +\frac3{50}\right](a^2-b^2).                             \tag{7}
$$

**Lower bound.** Choose $\lambda=9/10,\ \eta=4/5$. By (3),
$J(u)=H(u)-\lambda u^2$ is nondecreasing with $J''\ge-\eta$ and
nonnegative slope jumps. For $v<z$,
$$
 \begin{aligned}
 (T_z J)'(v)&=p'_v[J(r_v)-J(s_v)]
 +(p_v r'_v+q_v s'_v)J'(r_v)
 +q_v|s'_v|[J'(r_v)-J'(s_v)]\\
 &\ge -\eta(2-k)v/8 .
 \end{aligned}
$$
Indeed the middle coefficient is $v/z-p'_v(r_v-s_v)\ge0$ since
$r_v-s_v\le v$ and $p'_v\le3/(4z)$. On copying $J'\ge0$.
Integration across all smooth pieces yields
$$
 E(b)-E(f)\ge[\lambda\beta(k)-\eta(2-k)/16](b^2-f^2).             \tag{8}
$$

For $z>a$ this suffices by (2) and (7), since
$$
 \frac{12}{5}\left[\frac9{10}\beta(k)-\frac{2-k}{20}\right]
 -\frac{27}{20}\left[\beta(k)+\frac{13}{80}\right]-\frac3{50}
 =\frac{81k^2-132k+141}{1600}>0 .
$$
For $z\le a$ all arguments are at most $1/2$. The sharper part of (3)
allows $\lambda=.97,\ \eta=.60$. Then $\beta(k)\ge11/16$ and
$(12/5)(.97\cdot11/16-.60/8)>27/20$. This also proves strict
improvement in the crossing and copying cases.

## 5. Scope and exact diagnostics

Run `sh n7/six_inc/run.sh` for the proof certificate and separate
[state-likelihood tests](check.py). The latter check 480 swaps in the
base region and 900 in the [extension](high.md), including
thresholds. The following physical profiles show why other exchanges need
separate arguments. Each $k$ certifies a reliability loss strictly between
$k/10^9$ and $(k+1)/10^9$.

| Original abilities in order | Exchange | $k$ |
|---|---|---:|
| $(21,12,99,100,41,98)/101$ | Sort first pair | 670612 |
| $(198,428,281,1000,371,967)/10^6$ | Sort first triple | 466 |
| $(14,930,13,990,638,632)/1000$ | Sort first triple | 82811 |

Both orders in each of the first two rows use six informative voters.
The last original order has an everywhere-copying third ballot. These
are local comparisons. They imply no global optimality.

**Descending suffix obstruction.** Keeping $c>d$ and dropping the
half-ability bound can reverse even the first-pair exchange. On the
physical profile
$$
 (100,97,80000,100000,69909,10000)/10^6
$$
both orders have six informative voters. The original minus exchanged
reliability lies strictly between $128967/10^{15}$ and $128968/10^{15}$.
The threshold is close to confirmation by the strongest after a split
and a third-vote dissent. In physical units the fifth ability is near
$K(K(-3x/10,z),M)$. This is checked by the same state likelihoods.

## 6. Wider range for a sufficiently unequal opening pair

For the same first-pair exchange, replace $c\le1/2$ by
$$
 d\le\max\{1/2,K(1/2,c)\}.
$$
If $y/x\le1/\sqrt2$ the exchange still strictly improves, with no
interval calculation. More generally for $1/2<y/x<1$ it suffices that
$a\le b$ in §2. For $c>1/2$ apply the
[corrected Jensen argument](high.md#1-continuation-and-opening),
which does not require $d\le3x/2$. The opening comparison finishes in §2
without estimates (3)–(8), since $a>b$ requires $y/x>1/\sqrt2$ by the
[opening weights](../moment/README.md).
