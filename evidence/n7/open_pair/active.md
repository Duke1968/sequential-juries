# Reversing the first pair with either strong opener

**Theorem.** Take units $p=a_6$, $t=p^2$, $7/4\le C=a_7/p\le2$. Suppose an order reads
$$
 Y,XY,z,C,c,d,e,\qquad 1/2<X<1,\quad d>e,\quad \max(Y,z)=1,
$$
and $z$ is at least the magnitude $V=K(Y/2,XY)$ after the first two agree. Then reversing the first pair, possibly after sorting the suffix, gives a strictly better order. This includes suffix abilities above $C/2$. The proof uses small rational certificates for the signed curvatures and the final scalar comparison.

Use $D(v,w)=2+tv(w-v)$, $P(v,w)=(w+v)D(v,w)/(4w)$, $K(v,w)=(w+v)/D(v,w)$, $g(w,v)=(w-v)_+^2/(4w)$ for a magnitude $v\ge0$, and the score $4C[(\rho-1/2)/p-C/4]$. Copy at the threshold. Use the [opening notation](README.md#1-the-comparison-to-prove): $P_0,U,b$ are the probability of agreement and the two magnitudes on agreement and split for the ascending pair. The original descending pair has quantities $Q,V,f$. Put
$$
 \delta=Q-P_0,\quad a=(QV-P_0 U)/\delta,\quad R=(1-Q)/\delta.
$$
We have $0<f<a<V<U\le3/4$, $f<b$, $7Y/24\le a\le49Y/120$, $b\le.41Y$, and $z\ge1/2$. Use $r_v=K(v,z)$ on confirmation by $z$ and $s_v=K(-v,z)$ on dissent. Write $p_v=P(v,z)$, $q_v=1-p_v$. On copying take $r_v=v$ and omit terms with $s_v$.

Let $A,E$ denote the continuations after initial agreement and split in these units. If $c<d$ and $c\le K(-r_f,C)$, first sort the suffix. By the [agreement lemma](agreement.md) this cannot lower the old score. For the remainder use the chosen suffix throughout and retain the notation $c,d,e$ in its resulting order. It satisfies the hypotheses of that lemma.

## 1. Quantitative comparisons

Here $r+s=4z(1-tv^2)/[4(1-tv^2)-t^2v^2(z^2-v^2)]\ge z$, so
$2r+.8s\ge .8z+1.2r$.

**Agreement.** We claim $A(v)-.28v^2$ is convex on $[a,U]$. To improve the constant in [the agreement lemma §4](agreement.md#4-combining-the-two-continuations), use $F_1''>1$ from the [signed lemma](signed.md) at $s=s_v\le.5$. For $v<z$ put $r=r_v$. The coefficients of $F_0''$ and $F_1''$ now contribute at least $1/9$ in total by $K_v(v,z)\ge5/12$, $K_v(-v,z)\ge1/3$, $F_0''>.74$. Also $1-3tvs\ge.80$ by $vs\le z^2/[4(2-2tz^2)]\le3/16$. Thus the same calculation gives
$$
 A''\ge \frac19+\frac{.80 z+1.20r-(.66+2.5t)(1/8+r/2)^2-(21/64)(1-1.5t)-.084tr}{2z}>.56 .
$$
Indeed the numerator increases with $r\le7/8$. For $z=1$, use $r\ge1/2$. For $Y=1$, use $r\ge.48(z+7/24)$ by $v\ge a\ge7/24$ and $D(v,z)\le2+1/12$. After multiplication by $2z$ the inequality is affine in $t$ and concave in $z$ with this substitution. At $t=0,1/3$ and the endpoints $(z,r)=(1,1/2),(1/2,.38),(1,.62)$ the lower bounds all exceed $.57$. For $v>z$ use $F_0''>.74$. The crossing and other derivative jumps are already covered in the agreement lemma.

**Split.** For $0\le l<h\le.41Y$,
$$
 E(h)-E(l)\ge.42(h^2-l^2). \tag{1}
$$
Indeed $E=T_z[D_*(|u|)]$ by the [signed-prior formula](signed.md), since either vote by $z$ leaves its side leading and favored. Here $T_z$ averages over the next posterior. At these inputs $h<z$ and all output magnitudes are at most $.705$. Hence $D_*(u)-.66u^2+.013u$ for $u\ge0$ has a convex even extension on the required range by the signed lemma. Continue linearly beyond it. Apply [convexity under averaging](../opening/README.md#2-convexity-when-all-votes-are-observed). The slope of $T_z u^2$ in the squared prior is at least $(3-16/49)/4$, and $T_z|u|=(z^2+v^2)/(2z)$ at input $v$. This proves (1) by $.66(3-16/49)/4-.013>.42$.

**Mixed comparison.** We prove below that
$$
 A(a)-E(b)\le\mathcal X+
 \begin{cases}
 .42(a^2-b^2),&a\le b,\\
 [1.092+(.083-.052a)/z](a^2-b^2),&a>b ,
 \end{cases} \tag{2}
$$
where, with $t_0=16/49$ and $s=(z-a)/(2-t_0a(z+a))$,
$$
 \mathcal X=.266(1-a/z)\,[.25-s+t_0s(7/4-s)]_+ .
$$

## 2. Isolating confirmation by $C$

Use $k(u)=K(-u,C)$, $W(u)=4CP(-u,C)$, and the [continuation functions](agreement.md#1-values-after-vote-four) $M_\pm,B_c,V_{\rm tie}$, writing $V_{\rm tie}$ for the value at a 2–2 tally. At a magnitude $u$ before $C$ define
$$
 J(u)=W(u)[B_c(k)-k],\qquad N(u)=B(u)M_+(L(u)),
 \quad B(u)=W(u)P(-k,c),\quad L(u)=K(-k,c).
$$
Use $B=N=0$ on copying by $c$. Write $T(v)=T_z[u^2+J(u)](v)$.

At a split of the first two votes, dissent by $C$ gives a tie. Its gain includes both $J$ and $N$ by $M_-\ge M_+$. On initial agreement, confirmation by $z$ leaves a unanimous triple and only dissent by $C$ can give further gains. If $z$ dissents, the contribution on dissent by $C$ is at most $J+N$ and confirmation by $C$ creates a tie. Consequently
$$
 E(v)\ge T(v)+p_v N(r_v)+q_v N(s_v),\qquad
 A(a)\le T(a)+q_a N(s_a)+\mathcal X, \tag{3}
$$
provided $\mathcal X$ covers the last tied branch. In particular (2) for $a\le b$ follows immediately by (1).

To bound that branch, write $u=s_a$, $k_+=K(u,C)$, $D_+=D(u,C)$. Only $7/8\le C/2\le k_+<1$ matters. By the [unstopped three-vote comparison](../late/early.md),
$$
 V_{\rm tie}(k_+)-k_+/2\le(1-k_+)[2-(9/16)(1+k_+)]/4 .
$$
Multiply by $q_a(C+u)D_+$, using $C+u\le D_+\le9/4$ and $q_a\le(1-a/z)/2$. Thus the gain is bounded above by
$$
 .266(1-a/z)[D_+-C-u]_+.
$$
The last bracket decreases in $C$ at fixed $t,u$. Set $C=7/4$. It then increases in $t$ even with $u=(z-a)/(2-ta(z+a))$ varying. Indeed $u'/u=a(z+a)/(2-ta(z+a))<1$, and $7/4-u\ge5/4$. This gives (3) by substituting $t_0$.

## 3. Curvature of the common contribution

It remains to prove (2) for \(a>b\). We first show
\[
 T(a)-T(b)\le [1.35\cdot .77+.083/z](a^2-b^2).
 \tag{4}
\]
All arguments \(u\) of \(J\) here belong to \([0,.71]\), so
\(.52\le k\le1\). The identities
\[
 W(k')^2=k[1-t(C+2u)k]^2,\qquad Wk=(C-u)^2
\]
will be useful. The square bracket is nonnegative since
\(t(C^2+2Cu-u^2)\le2\).

Write \(\ell=(1+t)^2/4\). The successive confirmation gains of
[agreement.md](agreement.md) obey
\[
 S(v)=g(w,v)+P(v,w)S_{\rm next}(K(v,w))
\]
at an active ability \(w\), skipping copies. On smooth pieces, for
\(.52\le v<1\) with endpoint bounds at \(1\) by continuity from the left,
\[
 vS''(v)\le(1+\ell+\ell^2)/2,\quad
 0\le -S'(v)\le(1+\ell+\ell^2)(1-v)/(2v).
\]
Indeed, \(P''\le0\) and
\(2P'K'+PK''=(PK)''-P''K>0\), using derivatives in \(v\).
Also \(vP/K=vD^2/(4w)\le1\) since
\(v(1+t w(w-v)/2)^2\le w\), and \(K'\le(1+t)/2\).
Thus the upper bound on \(2vS''\) changes from \(L_0\) to
\(1+\ell L_0\) at each step. For the first derivative drop the term
\(-P'S_{\rm next}\), put \(\sigma=(w-v)/(1-v)\) and use
\(1-K\le(1-v)[1-(1-t)\sigma/2]\). The bound on
\(-2vS'/(1-v)\) changes from \(L_0\) to at most
\[
 \sigma+L_0(1+t)[1-(1-t)\sigma/2]/2\le1+\ell L_0,
\]
where the affine maximum occurs at \(\sigma=1\) for
\(L_0=0,1,1+\ell\). Nonincrease and the bound
\(S(v)\le .447(1-v)^2\) follow from [agreement.md](agreement.md).
Any derivative jump of \(S\) is nonpositive, which also holds for
\(J=W(S\circ k)\) since \(k\) decreases and \(W>0\).

Now
\[
 J''=6tuS+(2-6tuk)S'+W(k')^2S''
 \le .44t+(1-.91t)^2(1+\ell+\ell^2)/2\le .70.
\]
Here \(6\cdot .71\cdot .447\cdot .48^2<.44\),
\(1+\ell+\ell^2\le21/16+1.27t\), and
\((1-.91t)^2\le1-1.54t\) on \(0\le t\le16/49\).
Using \(W'<0,\ k(0)=C/2\) also gives
\[
 J'_+(0)\le(1-tC^2/2)(1-C/2)(1+\ell+\ell^2)
 \le (1-1.5t)(21/16+1.27t)/8<.165 .
\]
Hence \(.35u^2+J'_+(0)u-J(u)\) is convex nondecreasing.
Its even extension stays convex under observation by \(z\) and is
therefore nondecreasing on the positive half-line. The observation
of \(u^2\) has slope in \(v^2\) at most
\((3+t\cdot .41^2)/4<.77\) here by [the moment lemma](../moment/README.md).
The slope for \(|u|\) is \(1/(2z)\). This proves (4).

## 4. The residual after disagreement

In (3) it remains to bound
\[
 q_a N(s_a)-q_b N(s_b)-p_b N(r_b).
\]
Suppose the first term is positive. Then \(k<c\) throughout
\([s_a,r_b]\), and \(L(s_a)<d\). We claim
\[
 q_a B(s_a)\le\min\{q_b B(s_b),p_b B(r_b)\}.
\]
Indeed, \(P(-k,c)\) increases in \(u\), whereas
\[
 0<-W'/W=\frac1{C-u}+\frac{t(C+2u)}{2-tu(C+u)}\le1.7
\]
by substituting \(t\le C^{-2}, C\ge7/4,u\le .71\).
The derivatives of \(s_v,r_v\) have absolute value at most
\(.5+3tv^2/[2-tv(z+v)]^2<.56\) here. As \(q'_v/q_v\le-1/z\le-1\),
the function \(q_v B(s_v)\) decreases. For the second comparison,
\[
 \log(p_b/q_a)\ge\log[(1+b/z)/(1-a/z)]\ge(a+b)/z,
\]
where the last inequality uses \(a>b\) (first set \(a=b\), then
increase \(a\)). Since \(r_0=s_0\), we have
\(r_b-s_a\le .56(a+b)\). This proves the claim.

We have \(B\le4L\) by \(W\le4k\), \(P(-k,c)/L\le1/c\).
Furthermore \(0\le L'\le .33\). Indeed \(K_v(-k,c)\le .5+(9/8)t\)
and \(-k'\le .5-.387t\) by \(C^2-3u^2\ge1.5502\).
Their product is at most \(.33\).

For clarity the square-root estimate of [firstseven](../firstseven/README.md)
with the present constants is as follows. For \(v<d\),
\[
 M_+(v)=g(d,v)+P(v,d)g(e,K(v,d)),
\qquad
 M_+'(v)\le-\frac{d-v}{2d}+\frac{(2+t)(d-v)^2}{16d^2}\le0.
\]
For \(v\ge d\) the value is zero. Thus \(F(v)=\sqrt{M_+(v)}\)
is nonincreasing. Applying Cauchy–Schwarz to the two square roots of
the gains and dropping the favorable \(P'\) term yields a Lipschitz
constant \(1.23/(2\sqrt d)\). In fact, where the second gain is
active, its multiplier in the norm bound satisfies
\[
 \sqrt{1+P K_v^2 d/e}\le
 \sqrt{1+(2+1/12)^2(2/3)^2/4}<1.23,
\]
using \(e>K\) and \(K_v\le2/3\) at positive inputs. Else the
multiplier is one, and the pieces join continuously.

Set \(w=F(L(s_b)),\ i=F(L(s_a))-w,\ j=w-F(L(r_b))\). Both
increments are nonnegative. The residual is bounded above by
\[
\begin{aligned}
 &q_a B(s_a)[(w+i)^2-w^2-(w-j)^2]\\
 &\quad\le 8q_a d\,i(i+j)\\
 &\quad\le 2q_a(1.23\cdot .33\cdot .56)^2(a^2-b^2)\\
 &\quad\le .052(1-a/z)(a^2-b^2).
\end{aligned}
\]
The first inequality completes the square in \(w\), using
\(B(s_a)\le4L(s_a)<4d\). The second uses the Lipschitz bounds on
the intervals \([s_a,s_b]\), \([s_a,r_b]\), whose lengths are at
most \(.56(a-b),.56(a+b)\). Combining with (4) proves (2) since
\(.77\cdot1.35+.052\le1.092\).

## 5. Final scalar comparison

Use bars for division by \(Y\), and write \(m\) for the piecewise
coefficient in (2). Since \(QV=P_0 U+\delta a\), applying Jensen to
\(A(v)-.28v^2\) gives
\[
 P_0 A(U)-Q A(V)
 \ge \delta[.28(V-a)(U-a)-A(a)] .
\]
The split terms add \(\delta E(b)+(1-Q)[E(b)-E(f)]\).
Thus (1) and (2) bound the total improvement divided by
\(\delta Y^2\) from below by
\[
 .42 R(\bar b^2-\bar f^2)+.28(\bar V-\bar a)(\bar U-\bar a)
 -m(\bar a^2-\bar b^2)-\mathcal X/Y^2 .
 \tag{5}
\]
Set \(T=tY^2,\ F=8-TX(2+X),\ H=8-T(1+X^2)\). Direct substitution yields
\[
\begin{aligned}
 \bar U&=2(2+X)/(8+TX(2-X)),&
 \bar V&=2(2X+1)/(8+T(2X-1)),\\
 \bar b&=2(2-X)/F,&
 \bar f&=2(2X-1)/(8-T(2X+1)),\\
 \bar a&=2(1+X+X^2)/((1+X)H),\\
 R(\bar b^2-\bar f^2)&=
 \frac{2(2X-1)[24-T(2+7X+2X^2)](\bar b+\bar f)}
 {(1+X)HF}.
\end{aligned}
\]
These formulas avoid singular denominators at the endpoints.

[net.py](net.py) certifies strict positivity of (5) using rational
intervals on \(X\in[1/2,1], t\in[0,16/49]\) and either
\(z=1,\ Y\in[0,1]\), or \(Y=1,\ z\in[1/2,1]\) with \(z\ge V\).
The midpoint splits prioritize the width of \(X\) by a factor five.
The first two bars increase in \(X\), decrease in \(T\), while
\(\bar b\) decreases in \(X\), increases in \(T\), and \(\bar f,\bar a\)
increase in both variables. These monotonicities follow by differentiation.
Use the lower bound on \(V\) to constrain \(z\), and truncate lower
bounds for nonnegative factors at zero. For the term multiplied by \(m\)
use the upper bound on \(\bar a^2-\bar b^2\) with multiplier .42 if
this bound is nonpositive, otherwise the upper bound on
\(1.092+(.083-.052a)/z\). In \(\mathcal X\), bound \(s\) below using
the upper \(a\) and lower \(z\) at \(t_0\). Boxes meeting \(Y=0\)
require zero extra term or further subdivision. This proves the claim.

The computational dependencies are the signed continuation check and
the final scalar check. Together they use 3,232 accepted boxes. The
other scripts are independent diagnostic tests. Run the package with
`sh n7/open_pair/run.sh` from the workspace root.
