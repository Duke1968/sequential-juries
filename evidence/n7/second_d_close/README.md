# The second–sixth exchange down to \(13/8\)

**Theorem.** In units of \(p=a_6\), write \(C=a_7/p,\ t=p^2\). Suppose
\[
 13/8\le C\le7/4,\qquad 0<x<y_0<d_0<1,\qquad
 y_0\ge15/32,\qquad 0<e<c<d_0 .
\]
Then
\[
 \rho(x,d_0,1,C,c,y_0,e)>\rho(x,y_0,1,C,c,d_0,e).
\]
Physical abilities in either score are the displayed values times \(p\).
This excludes a middle–largest–smallest suffix whose largest voter exceeds
the second voter. For \(y_0<15/32\) use the [small opening result](../small_close/README.md#4-a-lower-bound-outside-the-uniform-tie-region)
outside the uniform tie region. Within that region the six winning
completions already put the largest of these five voters second.

## Derivative bounds

Use the [second–sixth calculation](../second_d_below/README.md#1-signed-costs-at-vote-four)
including its signs, branch table and gain derivatives. Along
\(y=y_0+l,\ d=d_0-l,\ 0\le l\le d_0-y_0\), write
\[
 F=4C[(\rho-1/2)/p-C/4]=M+R ,
\]
where \(M\) is the second moment before vote four and \(R\) sums
weighted gains on live histories at votes five through seven.
Put \(v=x/2\). The [unit-voter estimate](../five_close/README.md#1-first-three-observations)
strengthens the moment bound to
\[
 \dot M\ge (12-4t+t^2)(1-tv^2)y/32.
\]
This estimate concerns only the first three observations. Subtract
\((12-4t+t^2)z^2/16\) from the unit-voter moment at signed bias \(z\).
The remainder is convex by the [moment formula](../moment/README.md#1-one-observation).
At fixed \(v\), increasing \(y\) spreads both posterior endpoints at
fixed mean. The second moment after vote two has \(y^2\)-derivative at
least \((1-tv^2)/4\).

To justify the same [cost bounds](../second_d_below/README.md#2-remaining-costs)
at the larger scales \(t\le64/169\), use the following replacements.

* On active inputs \(|z|<b\le1\), the posterior slope \(K_1\) lies
  between zero and \(1/2+2t/(2-2t)^2<1\), by its displayed identity
  in the cost bounds. For \(b=C\), \(3u^2\le3(7/8)^2<C^2\) gives
  \(0\le K_1\le1/2\).
* At vote two \(h=K_2(\pm v,y)\le2/(2-3t/4)^2<7/10\).
  Thus the magnitude derivative before vote six has \(|L|\le7/20\).
  On a live informative sixth branch,
  \[
    D(mX,d)^2 D_y\ge 2(1-t)-(7/20)(2+2t)>0.
  \]
  Consequently a positive seventh cost is bounded by raising \(e\)
  to \(c\), including when \(e>d\).
* If vote six copies on a continuing 3–1 branch, the sign argument for
  \(L\ge0\) still applies. In the only potentially adverse case, a
  confirmation by \(C\) must be followed by dissent. This forces
  \(X\le(1-13/16)/(2-2t)<15/32\le d\), excluding copying.

## Verification

Run **sh n7/second_d_close/run.sh**. The [verifier](verify.cpp)
uses the earlier interval functions through **branch**, with signed
overflow traps and outward rounding at step \(2^{-24}\).
It checks the strict inequality
\[
 -\dot R < \big[(12-4t+t^2)(1-ty^2w^2)/32-17/50\big]y
             +(17/50)d,\qquad w=v/y.
\]
The box for \((w,y,d,t,C,c)\) starts at
\[
 [0,1/2]\times[15/32,1]^2\times[0,64/169]
 \times[13/8,7/4]\times[3/8,1].
\]
The last lower endpoint is valid since the prior magnitude after
\(C\) is at least \((13/8-7/8)/2=3/8\). A smaller \(c\) may be
raised to this endpoint without changing any history. The verifier
propagates \(tC^2\le1,\ y,d\ge y_0\ge\max(15/32,2wy)\) and
\(y+d\ge y_0+c\). It bisects the widest weighted side, with weights
\((4,4,7,8,4,7)\), retaining both closed halves. The certificate
accepts 3,356,296 boxes in 6,712,639 visits at maximum depth 39.

Thus \(\dot F>(17/50)(y-d)\) on every smooth piece. At identically
copying thresholds use the copying branch. Each score is continuous
and piecewise rational, and the right side integrates to zero over
the exchange. This proves strict improvement.

The separate [diagnostics](check.py) test 560 exact swaps and
derivatives, including 98 profiles active after confirmation by \(C\)
and 56 derivatives with \(e>d\). The additional comparison with four
proposed orders is diagnostic only.
