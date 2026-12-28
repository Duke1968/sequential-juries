# Four bitonic orders by convex secants

**Theorem.** For distinct abilities in $(0,1)$, each of 01432, 02431, 03421 and 12430 is strictly worse than the better of ADO (23410) and DADO (13420). Digits denote ascending ranks from zero.

The proof uses a finite family of homogeneous polynomial inequalities. A supporting plane for the last vote allows a comparison even when the new and old orders lie on opposite sides of a herding threshold. The proof needs neither a common active set nor differentiation across a threshold. It uses exact integer coefficients, with a subdivision into products of ordered simplices. Run `sh symbolic/bitproof/run.sh` from `evidence/` with SymPy and Clang C++20. [Rational identities](identities.py) · [Secants](secant.hpp) · [Positive polynomial construction](algebra.hpp) · [Individual gains](model.hpp) · [Exhaustion](cover.cpp).

| Rival | One exchange | Inactive | Direct | Secant | Positive coefficients | Max depth |
|---|---|---:|---:|---:|---:|---:|
| 01432 | 02431 | 2 | 42 | 120 | 3,540 | 6 |
| 02431 | 12430 | 2 | 253 | 253 | 12,144 | 10 |
| 03421 | 13420 | 9 | 215 | 396 | 15,032 | 10 |
| 12430 | 13420 | 3 | 262 | 1,021 | 31,378 | 15 |

Each of the 2,578 pieces either has no suffix gain, gives a positive direct difference against the rival for ADO or DADO, or admits the indicated improving exchange. The exchange graph terminates at DADO. Backward induction therefore suffices. The entries count 62,094 strictly positive coefficients on the direct and secant pieces.

## Reproducing the terminal polynomials

Run `sh symbolic/bitproof/run.sh --emit` from `evidence/` to regenerate `symbolic/bitproof/.build/terminal.txt`. This flag also runs the independent [partition and sign check](inspect_terms.py). To repeat just that check, run `python3 symbolic/bitproof/inspect_terms.py symbolic/bitproof/.build/terminal.txt`. The C++ calculation constructs the polynomial bounds from the model. The separate Python routine checks their signs and coverage, including the exact slack polynomial on every inactive piece. As a separate consistency test, the Python routine recursively computes the exact majority payoff for both orders at every chart barycenter and checks the proposed lower bound there. Only the polynomial argument establishes the continuum comparison. Neither calculation imports any earlier interval certificate.

The [integer replay](replay.py) independently derives every lower polynomial from the voting formulas using unrestricted Python integers. Run `python3 symbolic/bitproof/replay.py`. The distributed polynomial list specifies the path, comparison type and target. The replay rebuilds the ordered-simplex vertices, verifies the exchange and partition, derives the support polynomials, tests each sign and checks exact agreement with all 62,376 listed coefficients. These include 282 coefficients of the inactive slack. This verification needs no compiler.

Each row contains the rival, chart path, test, target, number of vertices $n$ and $n$ integers $c_i$. Its polynomial is $2^{-35}\sum c_iX_i$, normalized by $\sum X_i$. The test selects a lower polynomial for $V_{\rm target}-V_{\rm rival}$ (direct), for that difference divided by the positive ability exchange gap (secant), or the exact slack $4-8z-3y$ (inactive). Only inactive rows permit zero coefficients. The vertex ordering and path digits are specified below.

## Three live histories

Set $c$ equal to the strongest ability, $t=c^2$, and divide abilities and public posterior bias by $c$. Take equiprobable states and conditionally independent signals of densities $(1\pm ca\xi)/2$ on $[-1,1]$ for normalized ability $a$. Each voter votes for the posterior favorite. Reliability $\rho$ is the probability that the final majority is correct. For scaled public bias $u$ toward a named side, the threshold favoring it is $-u/a$. When $|u|<a$, integrating above this threshold and applying Bayes’ rule gives the vote probability and updated bias

$$
P_a(u)=(1+u/a)[2+tu(a-u)]/4,\qquad K_a(u)=(a+u)/[2+tu(a-u)].
$$

The other vote uses $-u$ and reflection. When $|u|\ge a$ the vote is deterministic. Since $P_a(u)K_a(u)=(a+u)^2/(4a)$, the gain in expected half magnitude from one vote is $(a-|u|)_+^2/(4a)$. A first voter of ability $x$ leaves magnitude $x/2$.

For an order $(x,y,1,z,w)$ with $x<y$ and $w<z$ use $V=(\rho-1/2)/c-1/4$. For the first two votes let

$$
v=x/2,\quad D_\pm=2\pm tv(y\mp v),\quad
P=(1+v/y)D_+/4,\quad U=(y+v)/D_+,\quad M=(y-v)/D_-.
$$

Here $P$ is agreement probability, $U,M$ are magnitudes after agreement and disagreement. We have $1/2\le P\le27/32$, $U\le3y/4$, $M\le y/2$. Indeed $tv(y-v)\le1/4$ and $ty(y+v)\le2$. The single-vote calculation gives the baseline through the strongest vote

$$
L=(8-tx^2)^2-4t^2x^2y^2,\qquad
B=\frac{PU^2+(1-P)M^2}{4}
=\frac{6x^2+8y^2-tx^2(x^2+4y^2)}{2L}.
$$

Only three histories allow further gains, up to reflection. Their prefix mass $p$, incoming bias $u$ oriented to the third vote, and sign $s$ toward the majority are

$$
(p,u,s)=(P,-U,-1),\quad(1-P,-M,1),\quad(1-P,M,1).
$$

Write $E=2+tu(1-u)$, $\lambda=p(1+u)E/4$, $k=(1+u)/E$. Then $\lambda$ is the history mass and $k\in[1/8,3/4]$ the bias magnitude. Put

$$
g(b,a)=\frac{(b-a)_+^2}{4b},\qquad
A=z-sk,\quad D=2-stk(z+sk),\quad C=A_+,\quad b=wD,\quad q=C/z.
$$

The conditional gain on a live history and the total value are

$$
F=g(z,k)+qg(b,C)/4,\qquad V=B+\sum\lambda F.
$$

Indeed for $k<z$ a fourth vote against the leader has mass $AD/(4z)$, leaving magnitude $A/D$ for the last voter. For $k\ge z$ the second term vanishes since $C=0$ for $s=1$ and $b\le2z\le C$ for $s=-1$. In the latter case one can replace $q$ in the value by $1+\min(1,k/z)$ as well.

When $8z+3y\le4$, $k\ge(1-3y/4)/2\ge z$ on every relevant history. ADO strictly improves the baseline by coordinatewise increase. Indeed the two numerators of $B_x,B_y$ after multiplication by $L^2$ are $2x[192-64(i+j)+4(i-j)^2+i^2+12j^2+4i^2j]$ and $8y(4-i)^3$, where $i=tx^2,j=ty^2$.

## Exchange lower bound

Let primes denote the order after the exchange and $\dot f=(f'-f)/\delta$, where $\delta>0$ is the ability increase at position one or two. Thus precisely one of $\dot x,\dot y$ equals one and precisely one of $\dot z,\dot w$ equals $-1$. All others vanish. The checker takes rational divided differences of $B,P,U,M,\lambda,k$, cancelling $\delta$ symbolically. In particular

$$
\dot k=\dot u\frac{2-t(1-u-u'-uu')}{EE'},\qquad
\dot\lambda=\dot p(1+u)E/4+p'\dot u[2+t(1-u^2-uu'-u'^2)]/4.
$$

For completeness, the four prefix quotients have the following forms. Use primes for all updated quantities, $i=tx^2$, $j=tx'^2$, $l=ty^2$. If $x$ increases, write
$$
 C_0=192-64l+16l^2-(32+4l)(i+j)+(5+4l)ij.
$$
Cancelling $x'-x$ gives
$$
 \dot B=\frac{(x+x')C_0}{LL'},\qquad
 \dot P=\frac{2+t(y^2-v^2-vv'-v'^2)}{8y},
$$
$$
 \dot U=\frac{2-t[y^2-y(v+v')-vv']}{2D_+D'_+},\qquad
 \dot M=-\frac{2-t[y^2+y(v+v')-vv']}{2D_-D'_-}.
$$
If $y$ increases, cancelling $y'-y$ gives
$$
 \dot B=\frac{4(y+y')(4-i)^3}{LL'},\quad
 \dot P=-\frac{v[2-t(v^2+yy')]}{4yy'},\quad
 \dot U=\frac{2(1-tv^2)}{D_+D'_+},\quad
 \dot M=\frac{2(1-tv^2)}{D_-D'_-}.
$$
The three choices of $(p,u)$ above now give $\dot p,\dot u$ by signed substitution.

[The identity checks](identities.py) give all cancellations. The denominators are positive in the strict domain. When a chosen polynomial reciprocal is unavailable the program tries a direct comparison or refines the polynomial chart.

For $a\ge0,b>0$ the perspective $g$ is the supremum of the planes

$$
G_h(b,a)=\big(h(2-h)b-2ha\big)/4,\qquad 0\le h\le1,
$$

with equality at $h=(1-a/b)_+$. Extend it by $g(0,a)=0$. Put $r=\min(1,k/z)$ and define $r'$ similarly. A lower bound for $\dot g(z,k)$ is $G_{1-r}(\dot z,\dot k)$. If $k\le z$, use the sharper bound

$$
4\dot g(z,k)\ \ge\ (1-rr')\dot z-(2-r-r')\dot k.
$$

For $k'\le z'$ this is equality by expansion. Otherwise the difference between sides is $(1-r)(k'-z')/\delta$.

For the fifth vote assume first $k<z$. We have $C=A$, $q=1-sr$. Put $H=g(b,C)$, $h=(1-C/b)_+$. Then

$$
\dot{(qH)}\ge q'G_h(\dot b,\dot A)+H\,s\frac{r\dot z-\dot k}{z'}.
$$

Indeed $q'=1+k'/z'$ for $s=-1$ and $q'=1-r'$ for $s=1$. When $q'>0$, $C'=A'$, so the plane gives a lower bound on $\dot H$. Otherwise its multiplier is zero. Further $\dot q\ge s(r\dot z-\dot k)/z'$ by the positive part. The exact increments are

$$
\dot A=\dot z-s\dot k,\quad
\dot D=-t[sk\dot z+(sz'+k+k')\dot k],\quad
\dot b=\dot w D+w'\dot D.
$$

For $k\ge z$ the old contribution vanishes. Its change is nonnegative. On a chart crossing this cutoff with $s=1$, the checker uses a common lower polynomial for zero and the displayed fifth-vote bound. With $s=-1$, $H=h=0$ on the inactive side, so the bound already vanishes there. If $b\le A$ throughout, one may omit the fifth-vote bound. Combining these estimates gives a lower bound for

$$
\dot V=\dot B+\sum(\dot\lambda F+\lambda'\dot F).
$$

The direct test uses the exact value representation and requires no secant sign.

## Finite polynomial proof

The ordered four ranks and $t$ range over a product of an ordered simplex and a segment. For consecutive ranks sharing a chart $d\le u_1\le\cdots\le u_m\le d+e$, the $m+1$ vertices have any number of initial $d$'s followed by $d+e$'s. Take products of vertices across groups, always keeping $t$ separate. Every feasible point is a convex combination of the resulting $n\le32$ vertices. Use homogeneous weights $X_i\ge0$ and set $A=\sum X_i>0$. A vector $v$ represents the polynomial $\sum v_iX_i$ divided by $A$. Each algebraic expression receives two supporting polynomials, one below and one above.

* Addition and signed scaling use the respective supports. For two alternative formulas a common lower polynomial takes coefficientwise minima of the two lower polynomials, and analogously for maxima. For a positive part use either the original lower polynomial or zero, and the positive parts of the upper coefficients by Jensen. Physical restrictions allow a constant polynomial to replace a whole support. Sorting a crossed pair of coefficients can only weaken the two inequalities.
* For a square use the tangent $2df-d^2$ below and Jensen above. In particular, if $l\le f\le u$, an upper polynomial for $f^2$ has coefficients $\max(-l_i,u_i)^2$. For $1/f$ with all $l_i>0$, use $2a-a^2u$ below and coefficients $1/l_i$ above. For $g$ use one plane below. Above it use coefficients $g(b_i^+,a_i^-)$ evaluated at the upper support of the first argument and the lower support of the second, provided these coefficients of both arguments are nonnegative. This follows by monotonicity and Jensen. Otherwise $b/4$ suffices.
* For $0\le p\le1$, the mixture $pa+(1-p)b$ admits supports from the two equivalent formulas $b+p(a-b)$ and $pa+(1-p)b$. A third pair comes from the common supports of the alternatives $a,b$, since the mixture lies between them. Each chosen lower or upper polynomial is used whole.
* For $k,z>0$, the ratio $r=\min(1,k/z)$ equals $1-(z-k)_+/z$. Where a polynomial reciprocal is unavailable, the constants zero and one suffice for $r$, $v/y$ and $h$. At $k=z$ the fifth-vote bound for $s=1$ still holds with $A=C=0$ since $\dot q\ge\dot A/z'$. This justifies either formula at the common boundary.
* For a product $fg$, choose constants $c,d$ and positive $r,s$. With $m=f-c,n_0=g-d$, use the two squares
$$
-\frac{(rm-sn_0)^2}{4rs}\le fg-cg-d(f-c)\le\frac{(rm+sn_0)^2}{4rs}.
$$
  For the minus square the coefficients before squaring are bounded in magnitude by $\max(su_{n_0,i}-rl_{m,i},ru_{m,i}-sl_{n_0,i})$, where $l$ and $u$ denote lower and upper coefficients. For the plus square use $\max(ru_{m,i}+su_{n_0,i},-rl_{m,i}-sl_{n_0,i})$. Each square then has the Jensen upper polynomial above. All choices of the constants preserve the sign. Every Jensen step for a square follows from $A\sum X_i v_i^2-(\sum X_i v_i)^2=\sum_{i<j}X_iX_j(v_i-v_j)^2$. Convexity for the other Jensen steps follows from the supporting planes, or the reciprocal tangent identity $1/f-(2a-a^2f)=(1-af)^2/f$.

For example, the product rule is a polynomial identity before normalization. After multiplying by $4rsA^2$, the error of the lower bound consists of the square $[A(rm+sn_0)]^2$ plus the nonnegative gap between the Jensen majorant and $[A(rm-sn_0)]^2$. Thus these operations retain the common barycentric variables in the comparison. A successful test proves the sign of one homogeneous polynomial on the entire simplex product.

The program chooses coefficients on the rational lattice $2^{-35}\mathbb Z$, decreasing lower coefficients and increasing upper coefficients as necessary. C++20 signed right shift implements floor after division by powers of two. The code uses integer products up to 128 bits, checks narrowing conversions and compiles with signed overflow traps. All accepted direct and secant lower polynomials have strictly positive coefficients, which proves strict positivity even on shared faces. There are no floating-point sign decisions.

For an unresolved polynomial choose one group, split by the number of its coordinates below its midpoint, and include every count from zero through the group size. Each new group is again an ordered simplex. This is an exhaustive family of polynomial substitutions. The choice of which group to split changes only the certificate size. The checker verifies every child. It selects the leftmost group maximizing its scale $e$ times the weight at its final coordinate, with weights $(2,3,4,4,1)$ in rank order followed by $t$. Each path digit counts the coordinates assigned to the lower half of that split. Children occur in decreasing digit order. Within a group list vertices by increasing number of lower coordinates, starting at zero. In each product the first group varies fastest.
