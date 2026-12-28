# Two suffixes suffice down to a ratio of 15/8

**Theorem.** Assume $a_7/a_6\ge15/8$ and fix any ordered first three voters followed by $a_7$. For the remaining abilities $a<b<c$ the best of the six completions is attained by $cba$ or $bca$. The completion $acb$ loses strictly whenever its first voter is informative on any live history. Thus at most 240 fixed orders suffice among the orders with the strongest fourth. This statement does not require a sorted prefix or optimality of fourth place.

Use [last-pair sorting](../suffix/README.md) to reduce to three suffixes. Normalize by the physical ability $c$, writing the suffixes as $A=a1b$, $B=b1a$, $E=1ba$ with $0<a<b<1$. Write $C=a_7/c$, $t=c^2$, $\gamma=15/8$, $w=C/\gamma\ge1$. The prefix is $x,y,z,C$ where $x,y,z\le w$, $tC^2<1$. For an informative ballot at signed prior $v$ in its direction and ability $d$, set
$$
 D(v,d)=2+tv(d-v),\quad K(v,d)=(d+v)/D(v,d),\quad P(v,d)=(d+v)D(v,d)/(4d).
$$
At magnitude at least $d$ copy the favorite, preserving the magnitude. Use $g(d,u)=(d-u)_+^2/(4d)$ for the gain at magnitude $u$. Values $V$ below are conditional correctness divided by the physical $c$.

## 1. Coupling four histories

Reflect the first vote to $+$. Confirmation from magnitude $v<d$ gives at most $(d+v)/2$, dissent at most $d/2$. Hence through the first three votes the magnitude is at most $7w/8$. The strongest voter always acts informatively. The following are the trailer-favored 3–1 history and **all** tied histories. Only positive probabilities are used.

| History | Magnitude | Lower bound | Tally |
|---|---|---|---|
| $+++- $ | $h$ | $w/2$ | 3–1 |
| $+--+ $ | $r$ | $9w/16$ | 2–2 |
| $+-+- $ | $R$ | $11w/16$ | 2–2 |
| $++-- $ | $J$ | $15w/16$ | 2–2 |

Indeed the pre-$C$ bounds are $7w/8,3w/4,w/2$ in the first three rows. In the last row $C$ confirms. Write $m$ for the split magnitude after vote two, $v$ for the agreement magnitude. Since $v\ge m$, confirmation by $z$ (including copying) preserves the inequality, and dissent by $C$ reverses it. Therefore $h\le r\le R$, and $h,r,R\le C/2\le J$ whenever defined. The second split tie $R$ requires existence of the first $r$. Every remaining live history favors the 3–1 leader with magnitude at least $11w/16$.

If $a$ copies on all ties, then $E$ dominates $A$ by the [suffix comparison](../suffix/README.md), strictly if $a$ is active at a 3–1 tally. Otherwise $h<a$ and $a>9/16$. Let $r_*$ be the smallest tied magnitude. For $s<a$ put
$$
 \lambda_s=\left(\frac{11(1-a)}{10(a-s)}-1\right)_+,\qquad
 U=\frac{V(B)-V(A)}{b-a},\quad W=\frac{V(E)-V(A)}{1-a},\quad
 S=U+\lambda_{r_*} W .
$$
We use the **same coefficient on every history**. The aim is a strict positive average of $S$. The first tie $r$ will cover any loss at $R$ and the trailer history $h$ will cover any loss at $J$.

## 2. Probability comparisons

Write $p_H$ for the mass of a history labeled $H$. In comparing confirmation and dissent by $z$, let $u<z$ be the incoming magnitude, $s=K(u,z)$, $s'=K(-u,z)$. We have
$$
 P(-u,z)P(-s',C)\le P(u,z)P(-s,C). \tag{1}
$$
Indeed $s-s'\le u$. At $0\le l\le 7w/8$,
$$
 -\frac{d}{dl}\log P(-l,C)
 =\frac1{C-l}+\frac{t(C+2l)}{2-tl(C+l)}
 \le\frac1w\left[1+\frac{\gamma+7/4}{2\gamma^2-(7/8)(\gamma+7/8)}\right]<2/w .
$$
Use $P(-u,z)/P(u,z)\le(z-u)/(z+u)\le\exp(-2u/z)$ and $z\le w$.

**Split.** Set $r_0=9/16$. When $R$ exists, apply (1) at $u=m$ and also use
$$
 p_R/p_r\le L(r)=\min\left(1,\frac{1-\delta}{1+\delta}
       \left(1+\frac{\delta}{\gamma-3/4}\right)\frac r{r_0}\right),
 \qquad \delta=(2\gamma-1-4r)_+. \tag{2}
$$
Indeed $m\ge2s-z\ge2C-4r-z$, so $m/w\ge\delta$. Bound $(C-s')/(C-s)$ by $1+(m/w)/(\gamma-3/4)$ and $D(-s',C)/D(-s,C)$ by $2/D(-s,C)=2r/(C-s)\le r/r_0$. The product $(1-q)(1+q/(\gamma-3/4))/(1+q)$ decreases for $0\le q\le1$.

**Agreement.** When $J<1$ use (1) at $u=v$. With $s'$ as above,
$$
 p_J/p_h\le P(s',C)/P(-s',C)
 \le1+\frac{6s'}{2C-3s'}\le1+2s'\le N(J),
 \quad N(l)=1+\min(8(l-15/16),4(l-h)). \tag{3}
$$
Here $J-C/2\ge s'/4$ by $t(2C+s')(C-s')\le2$, so $s'\le1/4$. Also $J-h\ge K(s',C)-K(-s',C)\ge s'/2$. For the latter inequality clear the positive denominators and use $2(1-tC^2)+t^2 s'^2(C^2-s'^2)/2\ge0$. Both affine pieces of $N(l)$ times $1-l$ decrease on $\max(h,15/16)\le l<1$.

## 3. Ties

Every tied input $l$ satisfies
$$
 l\ge\frac{r_0}{1-(3/8)(\gamma+3/4)t}.
 \tag{4}
$$
For $r$ use $K(-3w/4,C)$, then $w\ge1$. Use $R\ge r$ if applicable. For $J$ the right side is already below $15/16$ since $t\le64/225$.

**Copying at $l\ge a$.** Both differences vanish at $l\ge1$. For $a\le l<1$ the [copying argument](../thirdlast/README.md#3-tied-histories) yields, with $q=P(-l,1)$ and $s=K(-l,1)$,
$$
 U\ge-q/4,\qquad (1-a)W\ge qP(-s,b)g(a,K(-s,b)).
$$
For the first inequality, after the initial ballot of $B$ the continuation $v/2+P(-v,1)[K(-v,1)+g(a,K(-v,1))]$ is convex and increasing above $a$. Indeed the linear supports of the expression in brackets have slope in $[0,1]$ and intercept in $[0,1/4]$. The weighted supports are convex as in the cited proof, with slope at least $v/2-(2+t)/16>0$ for $v\ge a$. Jensen and the martingale property permit a lower bound in which this first ballot simply copies. The remaining difference from $A$ then costs at most $q(b-a)/4$.

Only $l=R,J$ can require this bound. In both cases $s\le(1-l)/(2-2t)\le1-a$, and $s/b\le2/5$ using $l\ge11/16$, $b>9/16$. At $J$ even $s/b\le1/10$. With $D=D(-s,b)$ we have
$$
 P(-s,b)g(a,K(-s,b))=\frac{(b-s)(aD-b+s)^2}{16abD}
 \ge\eta\,\frac{(2a-b)^2}{32a}.
$$
Indeed $aD-b+s\ge2a-b+7s/10$ since $a(b+s)\le1$, and $0<2a-b\le b$. The concave polynomial $(1-q)(1+7q/10)^2$ is at least $\eta=19/20$ on $[0,2/5]$, at least $\eta=1$ on $[0,1/10]$. Thus for $\lambda\ge0$,
$$
 U+\lambda W\ge-\frac{1-l}{8}D_\eta(\lambda),\qquad
 D_\eta(\lambda)=\left(1-\frac{\eta\lambda(2a-b)^2}{8a(1-a)}\right)_+ . \tag{5}
$$

**Informative at $l<a$.** The tied certificate in §5 proves
$$
 U>0,\quad U+\lambda_l W>
 L(l)\frac{1-\max(a,11/16)}8 D_{19/20}(\lambda_l). \tag{6}
$$
Since $\lambda_{r_*}\le\lambda_l$, linear interpolation gives $S>0$ on every such tie. If $r$ exists it equals $r_*$. Equations (2), (5) and (6) give a strictly positive sum on the split ties even if $R$ copies. If there is no split, only $J$ can be an informative tie and $S>0$ there.

## 4. The 3–1 histories

On these histories $W\ge0$ by [conditional dominance](../suffix/README.md). If the leader is favored at magnitude $d\ge11/16$, then $U\ge0$ by the [leader comparison](../thirdlast/README.md#4-the-two-31-histories). To check its constants, if $a>d$ increase $x$ from $a$ to $b$ and decrease $w'$ from $b$ to $a$ in $x1w'$. The logarithmic derivative of $P(-d,x)$ is at least $16/5-16/11-t/(2-2t)>1/2$. This covers the final ability's cost of at most $1/2$ since the second confirmation leaves magnitude at least $1/2$. If $a\le d$ then $A$ cannot change the verdict.

At the trailer input $h$, the second certificate proves
$$
 U+\lambda_h W>
 N(p)\frac{1-p}8 D_1(\lambda_h),\qquad p=\max(a,15/16). \tag{7}
$$
Because $\lambda_{r_*}\ge\lambda_h$, this lower bound holds also for $S$. If $a\le J<1$ use (3), $N(J)(1-J)\le N(p)(1-p)$ and the fact that $D_1$ decreases weakly in the coefficient. Thus (5) and (7) give a strictly positive sum on $h,J$. All cases give a strictly positive average of $S$, proving the theorem.

## 5. Reproducible integer inequalities

Run `sh n7/suffix_below/run.sh`. The [source](verify.cpp) uses the secants and directed integer operations in the [original two certificates](../thirdlast/README.md#5-reproducing-the-two-certificates), with changed right sides and domains. The proof depends on the two interval checks. Arithmetic uses units of $2^{-24}$, outward rounding and signed overflow traps. For $\min(1,x/y)$ at $x\ge0,y>0$ use the smaller numerator and larger denominator for a lower bound, and the opposite endpoints for an upper bound (one when the lower denominator is zero). Actual denominators are strictly positive. Retain both closed halves of each unresolved box and bisect on the widest weighted coordinate.

**Checking (7).** Use the trailer functions $f,T$ of the [3–1 calculation](../thirdlast/README.md#4-the-two-31-histories), with $d=1-h$, $u=(a-h)/d$, $v=(b-h)/d$. Divide both sides of (7) by $d$. The left side is at least
$$
 \frac{f(v,u)-f(u,v)}{v-u}
 +\mathbf 1_{\{a<K(h,1),\,T(u)<0\}}
 \left(\frac{11}{10}-\frac{u}{1-u}\right)_+[-T(u)] .
$$
This lower bound follows by comparing $1ab$ to $a1b$ when $a$ copies after confirmation by 1. The indicator term is used only when both inequalities hold throughout the box. The right side uses $(1-p)/d=\min(1-u,1/(16d))$. Cover $h\in[1/2,1]$, $0\le u\le v\le1$, $0\le t\le64/225$ with weights $(4,3,2,6)$. The run accepts 56,153 boxes at maximum depth 25.

**Checking (6).** Cover $(r,k,v,t)$ on $[9/16,1]\times[0,1]^2\times[0,64/225]$, imposing (4) for $r$ by clipping the upper endpoint of $t$. Use $r=l$ in (6), $a=r+(1-r)k$, $b=a+(1-a)v$ and $w'=[11(1-k)/10-k]_+$. The original tied secants give $U$ and $W$ since $a>1/2$ and every last-vote dissent magnitude under discussion is at most $1/2$. With $q=\min(1-a,5/16)$ require $U>0$ and
$$
 kU+w'W>L(r)\frac q{1-a}
 \left[\frac{k(1-a)}8-\frac{19w'(2a-b)^2}{1280a}\right]_+ .
$$
Indeed $\lambda_r=w'/k$. If $w'=0$ throughout a box require only $U>L(r)q/8$. Use weights $(8,5,2,3)$. The run accepts 15,101,636 boxes at maximum depth 33.

The [rational diagnostics](check.py) test all six suffixes on 452 profiles, including exact copying and informative examples at $++--$. These tests do not enter the proof.

