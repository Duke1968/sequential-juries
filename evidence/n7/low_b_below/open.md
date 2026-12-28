# Opening bounds below the ratio two

Use [the opening notation](../low_b/README.md) with \(7/4\le C\le2\),
\(t=p^2<C^{-2}\), \(r_0<b<x<c<y<1\), and \(B=b/c\le.85\).
Put \(\theta=tc^2,\ (h,r,R)=(h_0,r_0,R_0)/c\).
For \(a=K(-m,1)\) the second mass ratio \(q'\) replaces
\(P(m,1)P(-s,C)\) in \(q\) by \(P(-m,1)P(-a,C)\).
The following inequalities hold:
\[
\begin{aligned}
 q&\le.56-.37\theta,&q'&\le.35-.20\theta,\\
 R&\ge.685+.30\theta,&r&\ge.53/(1-.84\theta),\\
 r-h&\ge.02,&R-r&\ge.08-.20\theta .
\end{aligned}
\]
For \(B\ge.8\) we also have \(r-h\ge.08-.205\theta\).
For \(B\ge.84\) and \(r\le.795\) this improves to
\(r-h\ge.08-.18\theta\).

## Reductions

Since \(s\le3/4\), \(r_0\ge1/2\). Thus \(x,y>1/2\).
For the first four inequalities substitute \(c=y\) in the left-hand
magnitudes and replace \(\theta\) by \(t\) on the right. It suffices
to check \(C=7/4\). Indeed \(K(-w,C)\) increases in \(C\), whereas
\(P(-w,C)/P(-u,C)\) decreases for \(0\le w\le u\). Its logarithmic
derivative in \(C\) is
\[
 (u-w)\left[-\frac{1}{(C-w)(C-u)}
 +\frac{t(2+tuw)}{D(-w,C)D(-u,C)}\right]\le0,
\]
using \(D(-w,C)\ge(1-w/C)(2+w/C)\), similarly for \(u\), and
\(tC^2\le1\). Decreasing \(C\) preserves \(r_0<\min(x,.85y)\).

For the differences retain \(C\) as a variable. Let
\[
 L(v,w;b)=\frac{2-t(b^2-b(v+w)-vw)}{D(v,b)D(w,b)}.
\]
This is the secant in the first argument of \(K\). Hence
\[
 \frac{r_0-h_0}{x}
 =L(-s,-u;C)L(v,m;1)L(-x/2,x/2;y),\qquad
 R_0-r_0=2m L(-m,m;1)L(-s,-a;C).
\]
Use the better lower bound from direct subtraction or these identities.
Divide by \(y\) in place of \(c\); for \(B\ge.8\) one can also use
\(r-h\ge.8(r_0-h_0)/x\). In the targets use
\(\theta\ge t c_*^2,\ c_*=\max(x,r_0/.85)\). For the .205 estimate
one further test suffices near the limiting case. If
\(123 t c_*^2\ge16\), then \(z(.08-.205tz^2)\) decreases for
\(z\ge c_*\), so compare \(r_0-h_0\) directly to this expression
at the lower endpoint of \(c_*\).

For the conditional .18 estimate use the same argument with
\[
 c_*=\max(x,r_0/.795)\le c\le c^*=\min(y,x/.84).
\]
Skip empty intervals, divide \(r_0-h_0\) by \(c^*\) in place of \(y\),
and use \(x/c\ge.84\) in the secant bound. The corresponding decreasing
region is \(3(.18)t c_*^2\ge.08\).

## Verification

[open.cpp](open.cpp) uses the [monotone endpoint rules](../dmove/README.md)
with outward rounding to multiples of \(2^{-24}\) and signed overflow
traps. Run [open.sh](open.sh). Use \((x,y,C,t)\) in
\([1/2,1]^2\times[7/4,2]\times[0,16/49]\), fixing \(C=7/4\)
for the mass and magnitude check. Impose \(x\le y,\ tC^2\le1\), skip boxes where
\(r_0\ge\min(x,.85y)\), and cross-multiply masses. Bisect unresolved
boxes at the midpoint of the widest coordinate after weighting widths
by \((4,4,2,6)\). The checks for the conditional difference, masses
and magnitudes, and general differences accept 25,790, 10,081 and
38,205 boxes, respectively, at maximum depths 33, 23 and 34.

The coefficient .200 in place of .205 fails. Substitute the exact
decimals \(C=1.75,\ p=.5714,\ x=.739,\ y=.9999,\ c=.869,\ b=.7385\)
to get \(r-h-.08+.20\theta<-.0005\). The script also tests three
other counterexamples with exact rational arithmetic. In particular
the conditional .18 estimate fails if .795 is increased to .8.
