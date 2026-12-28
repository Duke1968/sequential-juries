# A weak opener with a decreasing high pair and a high fifth voter

Normalize by the strongest ability \(M\), with \(t=M^2\). Let
\[
 A=(x,y,z,1,H,W,e),\qquad
 0<x\le1/2<z<y<1,\quad 1/2<H<1,\quad 0<e<W\le1/2.
\]
Then **interchanging votes two and three strictly improves reliability**.
This covers nine orders at \(q=3\).

## Two comparisons

Use the [active exchange](../v3front/README.md) with \(c=H,d=W\),
\(j=x/(2y), r=z/y, T=ty^2\). If \(r\ge K_T(j,1)\), the original second
and third votes are active up to equality. In the rival,
\(j<r\) and \(K_T(j,r)\le r<1\) give the same property. Here \(0<j<1/2\)
and \(1/2<r<1\), exactly the ranges of the
[polynomial inequality](../six_midcopy/active.md). The conditional
[weighted recursions](../seven_first/paths.md) for votes four through
seven allow arbitrary tail abilities at most one. Hence the very same
function `front::Exchange::margin` bounds the score increase in
\(2(\rho-1/2)/M\) units divided by \(1-r\). Test this lower bound for
strict positivity.

For \(r\le K_T(j,1)\), [copy.cpp](copy.cpp) tests the six-vote prefix
\((x,z,y,1,H,W)\) against the incumbent raised to
\((x,y,z,1,H,W,W)\). The [last-pair inequalities](../sorted_three/pair.md)
permit both raising \(e\) and dropping the rival's last nonnegative gain.
Use the [centered comparison](../u7xy/README.md) with the transposition of
indices 1 and 2, zero based. With \(W_L<1/32\) fix both old final
abilities at \(\max(W_U,1/32)\), still at most \(H\). Otherwise sum the two
old derivatives in the common variable \(W\). The second vote is active
in both orders and its ability is at least \(1/2\). The third input is
at most \(5/8\), so all third-moment denominators remain positive.
Third-vote clipping includes centers and segments crossing
the copying threshold. All later branches use the same clipping and
derivative hulls as in the cited comparison.

## Coverage

* [active.cpp](active.cpp) uses \(2^{-24}\) units. Start
  \(j,W,e\in[0,1/2]\), \(r,H\in[1/2,1]\), \(t\in[0,1]\), and \(y\) in
  the four closed eighths from \(1/2\) to 1. Propagate
  \(jy\le1/4,ry\ge1/2,r\ge K_T(j,1),e\le W\).
  Bisect a longest weighted side with weights \((5,6,4,4,3,1,2)\)
  in \((j,y,r,H,W,e,t)\).
* [copy.cpp](copy.cpp) uses \(2^{-26}\) units. Start \(x,W\in[0,1/2]\),
  \(y,z,H\in[1/2,1]\), \(t\in[0,1]\). Propagate \(z\le y\) and
  \(z\le K_t(x/2,y)\). From depth five try the centered test. Bisect a
  largest positive derivative penalty if available, otherwise use weights
  \((5,6,7,2,5,4)\) in \((x,y,z,t,H,W)\).

Both traversals round outwards, include bisection endpoints in both
children and abort on unresolved limits. Run `sh n7/v3high/run.sh` with
SymPy. The shared algebra test passed with 2,250 positive coefficients.

| Test | Visits | Strict leaves | Maximum depth |
| --- | ---: | ---: | ---: |
| Active | 10,548,264 | 5,274,134 | 25 |
| Copying | 40,963 | 19,861 | 20 |

Independent [joint-likelihood checks](check.py) passed for 378 active
lower bounds and 193 copying comparisons, including 95 common thresholds
and 359 fully informative profiles. These samples are diagnostics.

