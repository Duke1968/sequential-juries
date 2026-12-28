# Quantitative agreement and split estimates

Use the [opening notation](README.md) and the [two continuations after agreement](../open_pair/agreement.md). This note extends the curvature estimates to \(13/8\le C\le7/4\) with \(0\le t\le64/169<.38\), \(tC^2\le1\). All decimals denote rationals.

## 1. The signed comparison

After a 2–1 tally with normalized bias \(u\) toward the leader, write
\[
 D_*(u)=W_+(u)M(k_+)+W_-(u)V(k_-)-C^2,\quad
 W_\pm=4CP(\pm u,C),\quad k_\pm=K(\pm u,C).
\]
Here \(M,V\) are the leader-favored 3–1 and the 2–2 continuations after vote four, locally using \(V\) for the tied value. We claim
\[
 D_*''(u)>1.20\ (0<u<.71),\qquad
 F_1''(u)>.98\ (0<u<.5),\quad F_1(u)=D_*(-u).
\]
Derivatives are on smooth pieces, with nonnegative jumps in slope. Use the identities (1)–(5) of the [signed proof](../open_pair/signed.md), with the following justifications for this larger range.

* Weak abilities \(w\le1\) satisfy \(D(\pm v,w)\ge1.24\), \(0\le K_v\le1\). On positive inputs \(.405\le K_v\le.69\), and on negative inputs \(K_v\ge.31\). Use \(K_v=[2+t(v^2+2vw-w^2)]/D^2\) for signed \(v\), or \(K_v-1/2=[t(3v^2-w^2)-t^2v^2(w-v)^2/2]/D^2\).
* For the 3–2 continuation \(m\), inequality (2) of that proof still holds. In its notation \(1-2L\ge.62x,\ L\ge(1-x)/2\). For \(3x^2\le1\) the endpoint numerator is at least \(1.24x(1-x)+(1-x)^2/2-.38(1-3x^2)>0\). At larger \(x\) all three terms in the original expression are nonnegative. Concavity in the remaining ratio follows from \((2+.38)L\le4(1-x)\). Thus \(m\) is convex and increasing in magnitude, also at the join to \(w/2\). Posterior averaging of the even extension preserves convexity of \(V=T_c m\). Its tangent intercepts are at most \(V(0)\le23/64\) as in the agreement proof.
* The tied branch uses \(k\ge(13/8-.71)/2=.4575\). In the notation of the derivation of (3), \(A-B\ge(2-t)k/(4c)\) and \(B\le(1-k/c)/4\) give \((A-B)/8\ge B(H-L)/4\) since \(2-t\ge2(c-k)\). Thus the same moment secant gives the stated \(y_0\). When \(H<d\), \(P\ge.728\) gives the curvature lower bound \(3/16+[.728(.405)^2+.272(.31)^2]/4>.22\). The other active cases have lower bound \(1/4\). The coefficient \(2-6tuk\) is positive, so (4) applies.
* On the leader branch \(k\ge9/16\). Use \(B(l)=l+M_+(l)\) as in the agreement proof. It is convex by the support calculation since \(1/2-3t/4>0\), with slopes at most one and tangent intercepts between zero and \(9/32\). Its minimum slope exceeds \(.465\) by \(B'(0)\ge\min(1/2,1/4+\sqrt3/8)\). The formula \(M(k)=k/2+P(-k,c)B(K(-k,c))\) is convex on the active side by negative-input support and joins \(k/2\) from above. All slope jumps through either sign at vote four are therefore nonnegative.
* In obtaining (5) by increasing \(c\) to one, the coefficient of \(1/c\) must be nonnegative. For \(k\ge5/8\) the original proof applies. For smaller \(k\) the sign is negative at vote four, and \(k\ge(9/16)/(1-17t/32)\) forces \(t<.19\). Thus in that proof \(0<g\le1,\ J\ge(9/32)(1-3\cdot.19)^2\). With slope and intercept \(\alpha,\gamma\) of \(B\), \(g(k\alpha-\gamma)+J\alpha\ge(9/16)\cdot.465-9/32+.465(9/32)(1-3\cdot.19)^2>0\). For the loss term use \(B(K(-k,c))\le9/32+25(1-k)/31\) since \(D\ge1.24\).

The [rational support verifier](support.py) uses (4) and (5) with the indicated bounds, including the possible positive sign of \(1-3k^2\) on the lower leader range. It takes 204 and 223 boxes for the two signs, respectively.

## 2. Slopes at zero

Write \(w=C/2,\ L=K(-w,c),\ H=K(w,c),\ P=P(w,c),\ Q=1-P\) when \(w\le c\), using active-side derivatives at equality. Let \(J_0=M_--M_+\) in the [last-pair notation](../open_pair/agreement.md#1-values-after-vote-four). Then \(0\le J_0(l)\le l/2,\ J_0'\le1/2\). The ratio proof for the first inequality needs only \(t\le1/2\), and the derivative argument uses \(|g_v|\le1/2,\ 0\le K_v\le1\).

We also have \(J_0'\ge-1/8\). Indeed \(P(l,d)g(e,K(l,d))\), wherever positive, has log derivative at most its value with \(e=d\),
\[
 1/(d+l)-2/(d-l)+2td/(1+tdl)-t(d-2l)/D(l,d)<0
\]
by \(1-2+.76+.19<0\) after multiplication by \(d\). The probability derivative in the other weighted gain costs at most
\([2+td^2(1-3x^2)](1+x)^2/64\le1/8\) for \(x=l/d\), by splitting at \(x=1/\sqrt3\).

We need \(D'_{*,+}(0)\ge-.023\). The part obtained by using \(M\) for both signs is even with nonnegative right derivative. Write
\[
 G_0=2+4tw^2,\quad \Lambda=2w(1-2tw^2).
\]
The remaining derivative is \(-G_0(V-M)(w)-\Lambda(V-M)'_-(w)\). As in the [signed slope proof](../open_pair/signed.md#4-slope-at-zero), for \(h\ge13/16\) one has
\[
 -M_-'(h)\ge M_-(h)/(1-h),\qquad
 M_-(h)\le (1-h)^2/4+(1-h)/8
 \quad(h<1).
\]
The first estimate uses the spare \((d-h)/(4d)\) from \(g(d,h)\) to cover the positive derivative in the weighted gain, at most \(P(-h,d)/2\). For \(w>c\), \(V-M=M_-\), so \(\Lambda/(1-w)>3\) suffices. For \(w\le c\),
\[
 V-M=P M_-(H)+Q J_0(L).
\]
By \(QL=(c-w)^2/(4c)\), \(Q|L'|\le(1-w/c)/4\), the possible deficit is bounded by
\[
 [G_0+\Lambda(P'/P-H'/(1-H))]_+
 [(1-H)^2/4+(1-H)/8]
 +G_0(c-w)^2/(8c)+\Lambda(1-w/c)/32 .
\]
The [slope check](slope.py) proves this below .023 in 34 rational boxes on \(13/16\le w\le7/8,\ w\le c\le1,\ 0\le t\le64/169,\ 4tw^2\le1\). It uses lower \(H\), upper \(D\) in \(H'=[1+t(2w-c)H]/D\), bounds \(P'/P=[2+t(c^2-3w^2)]/[(w+c)D]\) above with \(D\ge2\), and chooses the adverse endpoint of \(\Lambda\) according to sign.

We also need \(F'_{1,+}(0)\ge-.39(1-1.32t)\). Use \(V\ge M\) as in [agreement §3](../open_pair/agreement.md#3-through-the-strongest-voter). For \(w\ge c\), \(V'_+-M'_-\ge-[1/8+(1-w)/2]\). For \(w<c\), differentiating the displayed difference gives the lower bound
\[
 -.69[1/8+(1-w)/2]-.452(1-w).
\]
Here \(H'\le.69\), \(P'\le1/(2c)\), \(L\le(c-w)/1.24\), \(Q\le(1-w/c)/2\), and \(|L'|\le1\). Multiplication of either deficit by \(C=2w\) gives at most .39 by checking \(w=13/16\), where these decreasing products are largest. Use \(\Lambda\le C(1-1.32t)\).

## 3. Split

If the incoming split magnitude is \(v\le.40Y\), its two outputs after \(z\) lie in \([0,.70]\). Thus \(D_*(u)-.60u^2+.023u\) on nonnegative arguments has a convex even extension there, continued linearly outside. [Average over vote three](../opening/README.md#2-convexity-when-all-votes-are-observed). The resulting even convex function increases in magnitude. The averages of \(u^2,|u|\) have slopes in \(v^2\) at least \((3-t)/4\) and exactly \(1/(2z)\), respectively. Since \(z\ge1/2\), \(E(v)-.37v^2\) is nondecreasing by \(.60(3-64/169)/4-.023>.37\).

## 4. Agreement

After a unanimous triple let \(F_0(u)=2Cu+W_-(u)B_c(k_-)-C^2\) as in [agreement §3](../open_pair/agreement.md#3-through-the-strongest-voter). Here \(u\le7/8,\ k_-\ge3/8\). The supporting-line computation there gives nonnegative intercepts for \(B_c\), and slopes at least \((1+k_-)^3/8\), improving to \((1+k_-)^2/4\) for \(k_->c\). Indeed \((1+3/8)^2/4>3t(9/32)\). Consequently \(F_0''\ge(1+k_-)^3/4>.649\). The only possible negative jump occurs at \(u=w_0\) where \(k_-=c<d\). Its magnitude is at most
\[
 (5/8)(d-c)\le(5/8)(3/16+w_0/2).
\]
The linked jump formula uses \(t(C+2w_0)c\ge t\), valid since \((C+2w_0)(C-w_0)/2\ge1\) by both endpoints of \([0,7/8]\), and \((1-t)[1/2+(1+t)^2/8]\le5/8\).

For \(u\ge3/8\) we have \(F_0(u)-uF_0'(u)\le F_0(0)\). Before the jump the intercept decreases by at least \(w_0^2(1.8125-w_0/2)^2/4\) by the stronger curvature for \(k_->c\). This covers the jump multiplied by \(w_0\) if \(w_0\ge3/8\), since after division by \(w_0^2\) the difference is concave and positive at both endpoints. For \(w_0<3/8\) use the decrease \(.66w_0^2+.53[(3/8)^2-w_0^2]\) up to \(3/8\), using \(k_-\ge5/8\) there. The same comparison is a concave quadratic, positive at both endpoints.

Set \(S(k)=B_c(k)-k\). As in the successive-confirmations estimate in the agreement proof, with \(\ell=(1+t)^2/4\),
\[
 S(k)\le(1+\ell+\ell^2)(1-k)^2/4\le(.33+.37t)(1-k)^2,\quad S'(k)\le0 .
\]
For the first bound the convex one-step estimate maximizes at an endpoint, using \(1+\ell L\ge L\) for \(L=0,1,1+\ell\). For the second, at \(v\ge3/8\) the log derivative of the first summand of \(M_+\) is at most \(-3.2/d\); that of the second when active is at most \(-1.7/d\) by the log formula in §2, splitting at \(v=d/2\). The second summand is at most \(.69^2\) times the first since \(d-K(v,d)\le.69(d-v)\). Thus \(M_+'(v)/M_+(v)\le-8/3\) wherever positive. For \(k<c\), \(P_k(k,c)/P(k,c)\le K_k(k,c)/k\). To see this, write \(P=KD^2/(4c)\). For \(c\le2k\) use \(D'\le0\). Otherwise \(K\ge3k/2.095\), so \(K'(1/k-1/K)\ge .405(.30)/k>2D'/D\). This makes \(P(k,c)M_+(K(k,c))\) nonincreasing, proving the claim also through copying.

Now \(F_0=u^2+W_- S(k_-)\), \(W_-'\ge-2-4t\), and hence
\[
 F_0(0)<.06,\qquad F_0'(u)\ge 2u-(.66+2.65t)(3/16+u/2)^2.
\]
For \(v\in[a,U]\), \(r_v\ge3/8\). Indeed if \(z=1\) then \(r_v\ge1/2\), and if \(Y=1\) on an active branch then \(r_v\ge.477(z+7/24)>3/8\). On copying \(v\ge z\ge1/2\). The downward jump is excluded here by \(c\ge d\) or \(c>K(-r_f,C)\), since \(a>f\). At \(v=z\) the additional jump is nonnegative by the intercept comparison and \(F_1(0)\ge F_0(0)\), exactly as in [agreement §4](../open_pair/agreement.md#4-combining-the-two-continuations).

For \(v<z\), use \(1-3tvs_v\ge.77\) by \(vs_v\le1/[4(2-2t)]\). The weighted second-derivative contributions exceed \(\min(.649\cdot.405^2,.98\cdot.31^2)>.09\). Applying the support identity of that section with \(r=r_v,\ r+s_v\ge z,\ F_1\ge0\) gives
\[
 A''\ge.09+
 \frac{.75z+1.25r-(.66+2.65t)(3/16+r/2)^2-.39(1-1.32t)-.18tr}{2z}>.43 .
\]
Here the coefficient .75 on \(s_v\) uses \(.98\cdot.77>.75\). The numerator increases in \(r\le7/8\). Substitute the preceding lower bounds and use concavity in \(z\) after clearing \(2z\), and affinity in \(t\), checking endpoints. On copying use \(F_0''>.649\). This proves convexity of \(A(v)-.215v^2\). The [scalar checks](scalars.py) include the numerical endpoint comparisons.
