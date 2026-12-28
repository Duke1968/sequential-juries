# First–sixth exchange below the ratio two

**Theorem.** Normalize by \(p=a_6\), let \(t=p^2,\ C=a_7/p\) and assume
\[
 7/4\le C\le2,\quad 0<x<y<1,\quad y\ge1/2,\quad
 0<e<d<c<1,\quad x<d .
\]
Then
\[
 \rho(d,y,1,C,c,x,e)>\rho(x,y,1,C,c,d,e).
\]
This includes \(d>y\) and \(e>x\). The proof extends
[first_d](../first_d/README.md) using the additional histories following
confirmation by voter four and a convex tangent estimate at voter two.

## 1. Through vote five

Write \(D(v,b)=2+tv(b-v)\), \(K(v,b)=(b+v)/D(v,b)\),
\(P(v,b)=(b+v)D(v,b)/(4b)\) on the active domain, with signed prior
toward the ballot. At \(|v|\ge b\) the favorite is copied. The gain is
\(g(b,v)=(b-v)_+^2/(4b)\) at magnitude \(v\). Scale the score by
\(4C[(\rho-1/2)/p-C/4]\). We use the
[gain identity](../opening/README.md). For either first voter \(w=x,d\)
the ensuing two voters are informative because \(w<2y\) and the
second voter leaves magnitude at most \(3/4\).

With \(v\) the magnitude after two ballots, \(u\) after three, write
\[
\begin{aligned}
 k(a)&=K(-a,C), & W(a)&=(C-a)D(-a,C), & J(a)&=W(a)g(c,k(a)),\\
 H(v)&=\sum_{j=\pm1} P(jv,1)\sum_{n=\pm1} J(nK(jv,1)),&
 F(w)&=\mathbb E_w[u^2+H(v)] .
\end{aligned}
\]
Here \(n=1\) denotes dissent by voter four and \(n=-1\) confirmation.
If \(j=1,n=-1\) then \(u\ge1/2\). First lower \(u\) to \(1/2\) by monotonicity. Since \((C-1/2)/2\le3/4\),
\(k(-u)\ge(7/4+1/2)/(2+(16/49)(3/4))>1\).
Thus any history already stopped at four contributes zero fifth gain.
The scaled score is \(F\) plus the sixth and seventh gains.
Also \(u\le7/8,\ k(\pm u)\ge7/16\). For \(c\le7/16\) all suffix
gains vanish, so the moment comparison below suffices.

### Convexity after the third vote

For the remaining range the first finite check establishes that
\[
 B(v)=H(v)+tv^2/10
\]
is convex on \([-3/4,3/4]\). The sum is even. Check \(v\ge0\), omitting
the identically zero term just noted. On a smooth active piece let
\(a=nu,\ u=K(jv,1),\ k=k(a),\ E=cD(-a,C)-C+a\). Then
\[
 J=\frac{kE^2}{4c},\quad
 J'=\frac{k'E^2+2kEE'}{4c},\quad
 J''=\frac{k}{2c}(E'+Ek'/k)^2+
 \frac{(k'+tk^2)E^2}{2ckD(-a,C)}-tkE ,
\]
where \(k'=-K_v(-a,C),\ E'=1-ct(C+2a)\).
The summand in \(H''\) is
\[
 P''J+n(1/2-P''u)J'+P K_v(jv,1)^2J'',\quad
 P=P(jv,1),\ P''=-3tjv/2.
\]
This follows from \((Pu)''=1/2\). At \(k=c\) the first derivative
joins zero, so the piecewise bound \(H''\ge-t/5\) suffices.

### A quantitative tangent bound

Set \(\delta=d-x,\ X=x/d\). Let \(A=K(x/2,y),\ b=K(-x/2,y)\)
and \(q=P(x/2,y)\), appending subscript 1 for the new quantities.
Thus \(0\le b_1\le b\le A\le A_1\) and \(q_1\ge q\). Write
\(k_s=(A_1-A)/(\delta/2)\). Then
\[
 \frac{F(d)-F(x)}{d\delta}\ge
 \frac{(1+X)(3-t)(3-t-2t/5)}{64}
 +\min\left\{\frac{1+X}{8y},\frac{q_1 k_s}{2d}\right\} B'(A).
 \tag{1}
\]

Indeed, by the [moment lemma](../moment/README.md) the conditional
mean of \(u^2\) is a convex function of \(v^2\) with slope at least
\((3-t)/4\). Subtracting \((3-t)v^2/4\) leaves a convex nondecreasing
function of \(v^2\). Its even extension as a function of signed prior
stays convex after observing voter two, hence its expectation increases
weakly. The increase in \(\mathbb E v^2\) is at least
\((3-t)(d^2-x^2)/16\) by the same lemma. This proves the first term
after subtracting \(t\mathbb E v^2/10\).

For the remaining \(\mathbb E B(v)\) the tangent inequalities give
\[
 q_1(A_1-A)B'(A)+[(q_1-q)(A-b)-(1-q_1)(b-b_1)]B'(b)
\]
as a lower bound on its increase. Since \(0\le B'(b)\le B'(A)\),
the multiplier of \(B'(A)\) may be taken as the smaller of
\(q_1(A_1-A)\) and the total increase in \(\mathbb E v\).
The latter equals \((d^2-x^2)/(8y)\) by \(PK=(y+v_{\rm in})^2/(4y)\).
This proves (1).

## 2. The final pair

Use the paired-history inequalities in
[first_d, §§2–3](../first_d/README.md), with the following sign choices.
Let \(i,j,l\) denote confirmation \((+1)\) or dissent \((-1)\) at
votes two, three and five, respectively. As above, \(n\) is **minus**
the sign of vote four. For the old path use
\[
 v=K(ix/2,y),\quad u=K(jv,1),\quad a=nu,\quad
 p_0=P(ix/2,y)P(jv,1).
\]
When voter four dissents, the tally after four is tied if \(i=-1\).
When voter four confirms and \(j=-1\), it is tied if \(i=1\).
Thus, excluding \(j=1,n=-1\) as before, the tally is tied precisely
when \(\sigma=in=-1\). If \(\sigma=1\), vote five must support the
trailer, which means \(l=j\). Vote six must have sign \(\sigma\) for
vote seven to be reached. This gives six sign triples on dissent by
voter four and three on confirmation.

Use \(k=k(a),W=W(a)\) and analogously \(k_1,W_1\). Skip
\(k\ge c\) or \(r=K(lk,c)\ge d\), since the old sixth and seventh
gains vanish there. With \(\bar k_1=\min(c,k_1)\) use
\[
\begin{aligned}
 s&=K(l\bar k_1,c),&
 M&=p_0 W P(lk,c),&N&=p_1 W_1 P(l\bar k_1,c),\\
 z&=r/d,& w&=\min(1,s/x),&\gamma&=(s-r)/\delta,\\
 m&=M/(4d),&f&=(M-N)/(4\delta),&m_1&=N/(4d).
\end{aligned}
\]
New copying by voter five is represented at the boundary, since
confirmation leaves no further gains and dissent has zero probability.

The sixth loss divided by \(d\delta\) is bounded by
\[
 \min\left\{\frac{m(1-z)^2}{1-X},
 m[1-zw+\gamma(2-z-w)]+fX(1-w)^2\right\}.
 \tag{2}
\]
The seventh bound uses \(P_6=P(\sigma r,d),\ h=K(\sigma r,d),\
 Q=P(\sigma xw,x),\ L=d(P_6-Q)/\delta\), and
\[
 R=\frac{2(1-td^2)}{(2+td^2/4)^2}-\frac34|\gamma| .
\]
Take \(R=0\) on new sixth copying for \(\sigma=1\). The seventh
loss divided by \(d\delta\) is at most
\[
 \min\left\{\frac{mP_6(1-h/d)^2}{1-X},
 [(mL+fQ)(1-h/d)^2-2m_1 Q R(1-h/d)]_+\right\}.
 \tag{3}
\]

To check the extension of those inequalities, on \(|v|\le b\le1\)
we have \(0\le K_v\le3/4\). At negative inputs use
\(K_v\le1/D\le1/(2-2t)\), and at positive inputs use
\[
 K_v(v,b)=1/2+
 \frac{t(3v^2-b^2)-t^2v^2(b-v)^2/2}{D(v,b)^2}\le (1+t)/2 .
\]
At voter four \(0\le K_v\le1/2\) since \(3u^2<C^2\).
Consequently \(|\gamma|\le(3/4)^3/4\), so the active \(R\) is
positive. If \(\sigma=1\), then \(l=j\) and \(s\le r\) since the
monotonicity sign of the four updates is \(ij(-n)l=-1\).
This covers new copying by voter six. On new activity use the segment
between \((\sigma s,x)\) and \((\sigma r,d)\) and
\(K_b=2(1-tv^2)/D^2\). The old final magnitude exceeds the new one
by at least \(R\delta\) whenever \(Q>0\). Therefore any positive
seventh loss is maximized at \(e=d\) as in the cited proof, including
when \(e>x\).

For the secant of the sixth probability use
\[
 L=\frac{\sigma}{4}
 \{td^2w[1+X+\eta(z+Xw)]-(w+\eta)[2+td^2(1-z^2)]\},
 \qquad\eta=(xw-r)/\delta\le\gamma .
\]
On \(\sigma=-1\) the right side increases in \(\eta\), so use
\(\gamma\). Otherwise \(\eta=\gamma\) except on copying, where
\(L\le0\). These statements require only \(td^2<1\).

## 3. Finite certificates and diagnostics

Run [run.sh](run.sh) from this directory. [verify.cpp](verify.cpp)
uses signed integer arithmetic with overflow traps and outward rounding
to multiples of \(2^{-24}\). Both checks use closed midpoint splits,
with coordinate widths multiplied by the listed weights to select a
widest coordinate. In both cases intersect with \(tC^2\le1\) by
decreasing the upper bound of \(t\).

* The curvature check starts on
  \([0,3/4]\times[0,16/49]\times[7/4,2]\times[7/16,1]\)
  for \((v,t,C,c)\) with equal weights. It uses the displayed
  formulas in §1 and includes zero when a contribution can be inactive.
  There are 7,804 accepted boxes, maximum depth 24.
* The exchange check uses
  \((X,y,c,\beta,t,C)\in[0,1]\times[1/2,1]\times[7/16,1]
  \times[0,1]\times[0,16/49]\times[7/4,2]\),
  \(\beta=d/c\), with weights \((4,3,5,6,9,3)\).
  Raise the lower bound on \(y\) using \(y\ge X\beta c\). Sum the
  positive parts of (2) plus (3) by history, and check strict
  domination by (1). If the first term alone is insufficient, enclose
  \(B'(A)\) directly by
  \[
   tA/5+\sum_{j,n}
   \{jP_v(jA,1)J(a)+jnP(jA,1)K_v(jA,1)J'(a)\},
  \quad a=nK(jA,1).
  \]
  Truncate its lower bound at zero. There are 4,902,703 accepted
  boxes, maximum depth 63.

For the secants use the [endpoint rules](../first_d/README.md)
with \(a=nu\) in place of \(u\) at voter four. In particular
\[
 -\Delta W=\Delta a[2+t(C^2-u^2-uu_1-u_1^2)],
 \qquad\Delta a=n(u_1-u)/\delta .
\]
Enclose the clipped secant for \(\bar k_1\) by including zero when
necessary. Evaluate voter five in units of \(c\), voter six in units
of its own ability. Use \(W/4=k[D(-a,C)/2]^2\) and for \(l=-1\)
use \(P(-k,c)/\beta=z[D(-k,c)/2]^2\) to avoid small denominators.
For \(l=1\), \(r/c\le\beta\) suffices. Subdivide \(z\) within the
history into \(1+\lfloor b\,\mathrm{width}(z)\rfloor\) pieces with
\(b=16\) for \(l=-1\), \(6\) otherwise. Intersect the two bounds on
\(w\) from direct division and \(w=\min(1,[z+\gamma(1-X)]_+/X)\);
use the unit upper bound for a potentially vanishing denominator.

[check.py](check.py) independently compares 627 rational profiles
by two voting recursions. It also illustrates why the tangent matters.
At \(x=d=y=c=1,\ C=7/4,\ t=0\), the limiting sum of the history bounds
is \(1214063981/4294967296>9/32\), exceeding the first term alone.
The extra term is \((3/16)(355/4096)\), which closes the gap there.
The limiting point is outside the strict domain. These diagnostics
are independent of both certificates.
