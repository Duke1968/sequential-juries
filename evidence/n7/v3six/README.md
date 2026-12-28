# A weak opener and two high ballots before the strongest

Let \(M\) denote the strongest ability, \(t=M^2\) and use \(M\) units.
Consider the order
\[
 A=(x,y,H,1,c,d,e),\qquad
 1/2<y,c<H<1,\quad H\ge8/13,\qquad
 0<x,e<d\le1/4.
\]
Here \(y,c\) are unordered. This excludes the four orders with prefix
0356, 0456, 1356 or 1456 and decreasing suffix on this band.
One of the following strictly wins.

1. Promote the sixth voter, giving \((d,y,H,1,c,x,e)\).
2. Use \((y,c,H,1,d,x)\) or \((c,y,H,1,d,x)\) through six. Append \(e\).

The first comparison can fail. At \((10,554,990,1000,970,140,137)/1005\)
it loses while the second wins. The [independent likelihood tests](check.py)
include this case. Scores below use \(F=4(\rho-1/2)/M\).

## Exchange through five

Use [the descending comparison](../r4first/descending.md) and its
notation \(D,K,P\). As there, the first four votes are active. Now
\(c>1/2\) requires both signs at four and a correction for stopping
on unanimity. Let \(\delta=d-x,\ X=x/d,\ V=x/2,\ Y=d/2\).
After voter two write the positive magnitude as \(v\).
Include a hypothetical fifth vote even on unanimity for now.
The conditional gain of this voter is the even function
\[
 G(v)=\sum_{j,n=\pm1}P(jv,H)J(nu),\quad u=K(jv,H),\quad
 J(a)=k [2c-1+a-ct a(1+a)]_+^2/(4c),\quad k=K(-a,1).
\]
Thus \(J(a)=P(-a,1)(c-k)_+^2/c\). Sign \(n=1\) means fourth dissent.
The [curvature calculation](curvature.cpp) verifies
\(B(v)=G(v)+\lambda v^2/2\) convex for
\(\lambda=c/2-1/16\), on \(0\le v\le K(1/4,H)\).
Use the [second derivative formula](../first_d_below/README.md#convexity-after-the-third-vote)
for both signs, including zero at an uncertain copying threshold.
The first derivative is continuous on switching. The bound
\(K_v\le1\) at the fourth vote follows from the descending comparison
for dissent and from \(K_v\le(1+t)/2\) on confirmation.

Let \(m_h(s)\) be the derivative of the conditional second moment with
respect to squared input, evaluated at \(s^2\), and \(\alpha_h=m_h(0)\).
For \(T=ts^2,\ R=t(h^2-s^2)/(1-T),\ D_0=4-RT\),
\[
 m_h(s)=1+(1-T)\left[R(R-T)/D_0^2-(1+R)/D_0\right].
\]
The [moment lemma](../moment/README.md) gives \(m_h(s)\ge\alpha_h\)
and monotonicity. The through-four score given \(v\) is
\(1+\mathbb E(u^2\mid v)\). After subtracting \(\lambda v^2/2\) it
has slope in \(v^2\) at least \(\alpha_H-\lambda/2>0\), and its
residual is increasing convex in \(v^2\). Thus the
[tangent comparison](../first_d_below/README.md#a-quantitative-tangent-bound)
bounds the through-five increase divided by \(d\delta\) from below by
\[
 \frac{1+X}{4}m_y(V)(\alpha_H-\lambda/2)
 +\min(L,T_*)B'(A_+)+(L-T_*)_+B'(A_-),
\]
where
\(A_\pm=K(\pm V,y)\), \(L=(1+X)/(8y)\) and
\(T_*=P(Y,y)(K(Y,y)-A_+)/(d\delta)\).
Increasing convex dominance here needs only the two-point magnitude
distributions. The upper support and its probability both increase
and the second moment increases. A tangent at the old lower support in
the squared variable removes the mean contribution, leaving a
nonnegative residual increasing on the upper side.

Subtract only an upper bound for the possible positive increase of
the hypothetical unanimous gain. On that path let \(p\) be mass and
\(k\) magnitude after four, \(U=(c-k)_+\). Use primes for new values
and dots for changes divided by \(\delta\).
As \(k'\ge k\), there is no loss for \(U'=0\) or
\(\dot p U'\le2p\dot k\). Otherwise subtract
\[
 [\dot p (U')^2-p(U+U')\dot k]_+/(cd)
 =[\dot p U^2-p'(U+U')\dot k]_+/(cd).
\]
Both expressions give valid nonnegative upper bounds even if the box
crosses \(U'=0\).

## Last two gains

Use the [paired-history inequalities (2) and (3)](../first_d_below/README.md#2-the-final-pair)
with the following changes. Keep the \(4(\rho-1/2)/M\) scale so all
mass factors there lose their \(1/4\). Write \(i,j,l\) for the signs
at votes two, three and five relative to the incoming favorite.
The pre-fifth lead relative to the current favorite is
\(m_4=1-n[1+j(1+i)]\). Skip unanimity. For \(m_4=0\), use both
\(l\) and sixth sign \(\sigma=-1\) to reach seven. Otherwise use only
\(l=-m_4/2\), and \(\sigma=1\). These rules give \(\sigma=in\).
If the old input \(k\ge c\), or the old post-fifth magnitude \(r\ge d\),
no old gains remain. Otherwise cap the new fifth input at \(c\).
At copying this gives the right masses and zero later gains since
\(c>d\). Its secant may include zero when \(k'\ge c\).

Let \(s\) be the new magnitude after five and \(\gamma=(s-r)/\delta\).
With masses \(p_5,p'_5\), use \(m=p_5/d,\ m_1=p'_5/d,\ f=-\dot p_5\).
For fifth dissent compute \(P(-k,c)/d=(r/d)D(-k,c)^2/(4c)\).
For fifth confirmation use \(d\ge r\ge c/2\). These substitutions
avoid small divisors. Compute the secants by the product rule using
\(P(v,h)\) and \(K(v,h)\) directly. The sixth loss is bounded
by (2) with \(z=r/d,\ w=\min(1,s/x)\). Use the same upper bound for
\(L=d(P_6-Q)/\delta\) as in (3), including the maximum with zero for
possible new copying with \(\sigma=1\). The affine coefficient in
that formula has the required sign since \(td^2\le1/16\).

A fifth dissent against a high input can give larger \(\gamma\).
For new sixth activity use the larger of the
[exact sixth magnitude secant](../first_d_close/README.md#3-last-pair-and-endpoint-bounds)
and
\[
 R_*=\frac{2(1-td^2)}{(2+td^2/4)^2}-\frac{11}{16}|\gamma|.
\]
The latter follows from \(K_h=2(1-tv^2)/D^2\) and
\(0\le K_v\le 2/3\) for weak active voters. On new copying with
\(\sigma=-1\), \(Q=0\); for \(\sigma=1\) use \(-\gamma\) as the
lower bound since the old confirming output is at least \(r\) and the
new output equals \(s\).

Calling the resulting lower bound on the old-minus-new output divided
by \(\delta\) \(R\), put \(h\) equal to the old sixth output and
\(u=(1-h/e)_+\). Convexity of the last gain gives an upper bound on
the seventh loss, divided by \(d\delta\), of
\[
 [mL+fQ]_+ u^2 - 2m_1 Q R u.
\]
Here \(e/d\le1\) in the first term. The maximum is at zero or
\(u=1-h/d\), even for \(R<0\). Also cap by the old gain alone when
\(X_U<1\). Sum positive parts of the combined sixth and seventh bounds
pathwise and require strict surplus through five.

## Direct alternative

Use [centered comparisons](../u7xy/README.md) after raising \(e\) to
\(d\), with the two final old abilities fixed at \(\max(d_U,1/32)\)
when \(d_L<1/32\). Compare to a six-vote prefix, choosing \(y,c\)
in increasing order of upper endpoints, with their actual abilities.
Both second abilities are at least half, and the third exceeds each
predecessor on the admissible region. Clipping handles the enclosing
boxes. The fourth dissent leaves at least \(1/16\) on the rival,
so a fifth ability in a box ending at \(1/32\) only copies. This
comparison uses \(x=Xd\) enclosed on a rectangular box and matches
all derivatives by original voter.

## Coverage

Run `sh n7/v3six/run.sh` at the project root. Arithmetic rounds
outward on a \(2^{-24}\) grid with exact conversion to \(2^{-26}\)
for centering. Compile with signed overflow traps. Children share
endpoints and unresolved resource limits abort.

* In [curvature.cpp](curvature.cpp) bisect a longest side of
  \((v,t,H,c)\) on \([0,1]^2\times[8/13,1]\times[1/2,1]\),
  propagating \(c\le H,\ v\le K(1/4,H)\). This passed in
  1,553,427 visits at maximum depth 34.
* In [verify.cpp](verify.cpp) start \(X,t\in[0,1]\),
  \(y,c\in[1/2,1]\), \(H\in[8/13,1]\), \(d\) in the four closed
  sixteenths up to \(1/4\), with \(y,c\le H\). Test exchange,
  and from depth eight try centering if \(d_L\ge1/64\) or
  \(d_U\le1/32\). Otherwise bisect a longest weighted side in
  \((X,y,c,d,t,H)\) with weights \((2,6,6,4,2,6)\).
  This passed in 4,232,310 visits with 1,326,815 exchange leaves,
  789,342 direct leaves and maximum depth 34. The sample audit
  checked 494 exchanges and six direct comparisons using exact joint
  likelihoods, including 286 orders with seven informative voters.

