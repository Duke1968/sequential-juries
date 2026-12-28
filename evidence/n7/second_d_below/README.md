# Exchanging the second and sixth voters below \(C=2\)

**Theorem.** Let \(p=a_6,\ C=a_7/p\in[7/4,2],\ t=p^2<1/C^2\). In normalized units suppose
\[
 0<x<y_0<d_0<1,\qquad 1/2\le y_0,\qquad 0<e<c<d_0.
\]
Then
\[
 \rho(x,d_0,1,C,c,y_0,e)>\rho(x,y_0,1,C,c,d_0,e).
\]
Use abilities multiplied by \(p\) when evaluating \(\rho\). This comparison is computer-assisted.

Thus, at an [ordered opening](../positions/openings.md) followed by a suffix of middle, largest, smallest abilities, the second voter must exceed the largest suffix voter. For \(y_0<1/2\) use the [small-pair exclusion](../small_open/second.md) and its six-tie exception, where the maximal opening itself has that property. The [four necessary winners](witnesses.md) show why an identical conclusion for descending suffixes would fail.

## 1. Signed costs at vote four

Use the [second–sixth calculation](../second_d/README.md) with changes detailed below. Put \(y=y_0+l,\ d=d_0-l,\ 0\le l\le d_0-y_0\), and denote derivatives in \(l\) by dots. At an informative observation of ability \(b\) at signed prior \(v\), use
\[
 D(v,b)=2+tv(b-v),\qquad
 P(v,b)=(b+v)D(v,b)/(4b),\qquad K(v,b)=(b+v)/D(v,b).
\]
At a copying threshold and beyond, the favorite is chosen with unchanged magnitude. Subscripts 1 and 2 denote derivatives in \(v,b\). Write \(u\) for the magnitude before vote four. The [gain identity](../opening/README.md) gives
\[
 F=4C[(\rho-1/2)/p-C/4]=M+R,\quad M=\mathbb E u^2 ,
\]
where \(R\) sums the remaining weighted gains. Votes two and three always learn, and \(u\le7/8<C\). The [sorted moment calculation](../sixend/README.md) gives
\[
 \dot M\ge 2y[(3-t)(1-t/4)/16-t(1+9/16)/32]
 \ge (.375-.32t)y .
\]
Indeed the one-step slopes used there lie in \([(3-t)/4,(3+9t/16)/4]\), the squared-ability derivative of the second moment immediately after vote two is at least \((1-t/4)/4\), and the weight derivative times the gap in squared magnitudes costs at most \(1/8\) times the slope spread. These estimates hold for \(t\le1/3\).

Use signs \(i,j,\sigma\in\{1,-1\}\) for confirmation or dissent at votes two, three and four. Put \(v=x/2\) and
\[
 r=K(iv,y),\quad p_i=P(iv,y),\quad h=K_2(iv,y),\quad
 u=K(jr,1),\quad p_0=p_iP(jr,1).
\]
Then
\[
 \alpha=\dot u=jhK_1(jr,1),\quad
 \dot p_0=P_2(iv,y)P(jr,1)+jp_i hP_1(jr,1).
\]
Both signs at vote four can give subsequent gains. Define
\[
 k=K(\sigma u,C),\quad W=(C+\sigma u)D(\sigma u,C),\quad
 B=p_0 W,\qquad s=-\dot k=-\sigma\alpha K_1(\sigma u,C),
\]
\[
 A=-\dot B=-\sigma p_0\alpha[2+t(C^2-3u^2)]-\dot p_0 W .
\]
The following table gives the sign \(a\) at vote five needed to keep vote six live, and the sign \(m\) at vote six needed to reach vote seven. Signs are relative to the favorite immediately before each ballot.

| \(i\) | \(j\) | \(\sigma\) | Tally after four | \(a\) | \(m\) |
|---|---|---|---|---|---|
| \(+\) | \(+\) | \(+\) | decided | | |
| \(+\) | \(-\) | \(+\) | 2–2 | either | \(-\) |
| \(-\) | either | \(+\) | 3–1 | \(-\) | \(+\) |
| \(+\) | either | \(-\) | 3–1 | \(j\) | \(+\) |
| \(-\) | either | \(-\) | 2–2 | either | \(-\) |

At 3–1 the trailer needs every remaining vote, whereas from a tie the fifth ballot always favors the new leader. The table also covers copying, where only a positive sign is possible.

## 2. Remaining costs

A cost is minus the derivative of a weighted gain. Let \(g(b,v)=(b-v)_+^2/(4b)\). If \(k<c\), the fifth cost is
\[
 \frac{c-k}{2c}[A(c-k)/2-Bs].
\]
For each retained sign \(a\), put
\[
 X=K(ak,c),\quad L=-\dot X=asK_1(ak,c),\quad
 b=BP(ak,c),\quad H=-\dot b=AP(ak,c)+asBP_1(ak,c).
\]
If \(k\ge c\), the fifth cost vanishes and only \(a=1\) can be retained, with \(X=k,L=s,b=B,H=A\).

If \(X<d\), the sixth cost with \(z=(d-X)/(2d)\) equals
\[
 z[H(d-X)/2+b(1-z-L)].
\]
For the last gain let
\[
 V=K(mX,d),\quad Q=P(mX,d),\quad
 D_y=-\dot V=K_2(mX,d)+mL K_1(mX,d),
\]
\[
 D_w=-\dot{(bQ)}=HQ+b[P_2(mX,d)+mL P_1(mX,d)] .
\]
The seventh cost is bounded above by
\[
 \frac{(c-V)_+}{2c}\left[(c-V)_+ D_w/2-bQD_y\right]_+ .
\]
Indeed \(D_y>0\), so a positive cost requires \(D_w>0\), and both factors then increase as \(e\) is raised to \(c\).

To verify the sign, for weak abilities \(K_1\le7/8\) follows from \(D\ge4/3\) and
\[
 K_1(v,b)=1/2+
 [t(3v^2-b^2)-t^2v^2(b-v)^2/2]/D(v,b)^2 .
\]
For \(b=C\) both signs give \(K_1\le1/2\) because \(3u^2<C^2\). The derivative is nonnegative since \(tb^2\le1\). Also \(h\le32/49\) by \(v\le y/2\) and \(K_2=2(1-tv^2)/D^2\). Thus \(|L|\le |s|\le2/7\) and
\[
 D(mX,d)^2 D_y\ge4/3-(2/7)(8/3)>0.
\]

For \(X\ge d\), vote six copies and contributes zero. Vote seven can occur only when \(m=1\). In this case \(L\ge0\), so its cost is at most \(H_+g(c,X)\). Indeed on dissent by \(C\) a live 3–1 branch has \(a=j\), giving \(L\ge0\) even when \(c\) copies. On confirmation by \(C\) the only continuing 3–1 branch requires \(a=-1\), so \(k\ge C/2\ge7/8\) gives \(X\le3/32<d\). Thus this last case cannot occur there.

## 3. Verification

Run **sh n7/second_d_below/run.sh** from the repository root. The [integer verifier](verify.cpp) checks
\[
 -\dot R < (.375-.34-.32t)y+.34d.
\]
It follows that \(\dot F>.34(y-d)\), whose right side integrates to zero. All scores are continuous piecewise rational through the copying thresholds, so the exchange strictly improves the score. All decimals denote rationals.

* The coordinates are \(w=v/y,y,d,t,C,c\) on \([0,1/2]\times[1/2,1]^2\times[0,16/49]\times[7/4,2]\times[7/16,1]\). Smaller \(c\) may be raised to \(7/16\) without changing any gain, since \(k\ge(C-u)/2\ge7/16\) on dissent and \(k\ge C/2\) on confirmation. Propagate \(tC^2\le1\), \(y_0\ge\max(1/2,2wy)\), \(d\ge y_0\), and \(y+d\ge y_0+c\).
* Use the [original directed rounding](../second_d/README.md#3-verification) in multiples of \(2^{-24}\) with signed overflow trapping. At vote two rescale the already differentiated \(K_2,P_2\) by using \(iw,1,ty^2\) and dividing the latter by \(y\). For posterior endpoint bounds move the prior first at the actual ability and scale, then move ability and scale. Include every possible copying branch at ambiguous thresholds. For \(k\ge1\) every gain is zero, so intersect with \(k\le1\), retaining zero when needed.
* Bisect the widest coordinate with weights \(4,4,7,8,4,7\), retaining the shared endpoint. An unresolved box fails the proof. The certificate accepts 1,655,567 boxes, depth 33.
* [Exact diagnostics](check.py) use separate joint likelihoods and dual-number differentiation on a stopped tree. The 241 comparisons include 11 with an active fifth voter after confirmation by \(C\) and 37 derivative checks with \(e>d\).
