# Two suffixes when the unit voter acts third

**Theorem.** Fix either order of two voters followed by $a_6,a_7$, with $a_7\ge7a_6/4$. Write the remaining abilities as $a<b<c$. Among the six completions, either $cba$ or $bca$ attains the maximum. If $a$ is informative as voter five on any live four-vote history then $acb$ loses strictly. Otherwise $cba$ weakly dominates $acb$. This includes copying at equality.

The proof uses two integer interval checks. The key improvement over the [ratio $15/8$ argument](../suffix_below/README.md) is a probability comparison between a trailer-favored history and a split tie. A contribution from the first pays for a possible loss on the second.

## 1. Histories

Normalize all abilities and biases by the physical $c$ and put $t=c^2$. Write the prefix as $x,y,z,C$ in these units. Thus $1<z\le w=C/\gamma$, $\gamma=7/4$, $x,y<z$ and $tC^2<1$. For a ballot of ability $d$ at signed prior $v$ in its direction use
$$
 D(v,d)=2+tv(d-v),\qquad K(v,d)=(d+v)/D(v,d),\qquad P(v,d)=(d+v)D(v,d)/(4d).
$$
At or above the ability threshold the favorite is copied and the magnitude stays fixed. Write $g(d,v)=(d-v)_+^2/(4d)$ for the one-vote gain at magnitude $v$.

[Sort the last pair](../suffix/README.md), leaving $A=a1b$, $B=b1a$, $E=1ba$. Reflect the first ballot to $+$. After two ballots let $v,m$ denote the agreement and split magnitudes, omitting the split if impossible. They satisfy $m\le v\le3z/4$ and $m\le z/2$. For incoming magnitude $u=v,m$, put $s_u=K(u,z)$, $d_u=K(-u,z)$. Confirmation gives at most $(z+u)/2$, dissent at most $z/2$. Voter $C$ always acts informatively. The following list covers all ties and the unique trailer-favored 3–1 history.

| Votes | Magnitude | Lower bound |
|---|---|---|
| $+++- $ | $h=K(-s_v,C)$ | $7w/16$ |
| $+--+ $ | $r=K(-s_m,C)$ | $w/2$ |
| $+-+- $ | $R=K(-d_m,C)$ | $5w/8$ |
| $++-- $ | $J=K(d_v,C)$ | $7w/8$ |

Here $h\le r\le R\le C/2\le J$, omitting nonexistent rows. The remaining live histories favor the 3–1 leader at magnitude at least $5w/8$. If $a$ copies on all ties, [suffix dominance](../suffix/README.md#the-tied-case) proves the result, with a strict swap on a 3–1 history where $a$ is active. Henceforth some tie is informative, so $a>1/2$. Write $l_*=r$ when the split exists, $l_*=J$ otherwise. Then $h\le l_*<a$.

Write $V$ for conditional correctness divided by the physical $c$. Define
$$
 U=\frac{V(B)-V(A)}{b-a},\qquad W=\frac{V(E)-V(A)}{1-a},\qquad
 \lambda_l=\left(\frac{11(1-a)}{10(a-l)}-1\right)_+\quad(l<a).
$$
We prove that the expectation of $S=U+\lambda_{l_*}W$ is positive. This suffices since its coefficient is fixed before voting.

## 2. Probability comparisons

Write $p_h,p_r,p_R,p_J$ for the four history masses. Let $L(u)=-\log P(-u,C)$. On $0\le u\le7w/8$,
$$
 L'(u)=\frac1{C-u}+\frac{t(C+2u)}{2-tu(C+u)}\le \frac{21}{10w}.
$$
The right side follows at $u=7w/8,t=C^{-2}$. The derivative is increasing and convex, and at $u=w/2$ it is at most $27/(20w)$. The update identities give $s_u-d_u\le u$ and $s_u+d_u\ge z$.

**Agreement versus split.** When a split exists,
$$
 p_h\ge p_r. \tag{1}
$$
Indeed the log odds of agreement on ballot two are at least $\log[(y+x/2)/(y-x/2)]\ge x/y$. Confirmation by $z$ is more likely from $v$ than from $m$. The log cost of dissent by $C$ is at most $(21/10w)(s_v-s_m)\le(21/10w)(2/3)(x/2)<x/y$, since $K_u(u,z)\le(1+tz^2)/2\le2/3$ for positive inputs and $v-m\le x/2$.

**Within each pair.** The secant of $L$ between $d_u,s_u$ is at most the average of its endpoint derivatives, hence below $2/w$. Since $P(-u,z)/P(u,z)\le\exp(-2u/z)$,
$$
 P(-u,z)P(-d_u,C)\le P(u,z)P(-s_u,C).
$$
In particular $p_R\le p_r$. Sharpen this by defining
$$
 \xi_0=(\gamma-2r)_+,\quad
 \xi_{i+1}=\xi_0+tr\,\xi_i(\gamma+\xi_i)\quad(i=0,1),\qquad
 F(r,t)=\min\left(1,\frac{4r(1-\xi_2)}{\gamma-\xi_2}\right).
$$
Then $p_R/p_r\le F(r,t)$. In fact $\xi=s_m/w\le3/4$ satisfies
$\xi=\gamma-2r/w+trw\xi(\gamma+\xi)$, giving $\xi\ge\xi_2$ (trivial if $\xi_0=0$). For $q=m/w$ bound the three factors of the probability ratio by
$$
 \frac{1-q}{1+q},\qquad
 \frac{C-d_m}{C-s_m}\le1+q,\qquad
 \frac{D(-d_m,C)}{D(-s_m,C)}\le\frac{2r}{C-s_m}.
$$
Use $q\ge2\xi-1$ and decrease $\xi$ to $\xi_2$.

We also need $r+R\ge5/4$. Put $s=s_m,d=d_m$. For $u=s,d$,
$$
 K(-u,C)\ge(C-u)/2+tu(C^2-u^2)/4\ge(C-u)/2+5tw^2u/8 .
$$
By direct addition,
$$
 (s+d-z)/(s+d)=t^2m^2(z^2-m^2)/[4(1-tm^2)]\le tw^2 .
$$
Thus $r+R\ge C-z/2\ge5/4$.

**Confirmation tie.** If $J<1$,
$$
 \frac{p_J}{p_h}\le\frac{P(d_v,C)}{P(-d_v,C)}
 \le1+\frac{6d_v}{2C-3d_v}\le1+12(J-7/8).
$$
Indeed $J-C/2\ge d_v/4$ by $t(2C+d_v)(C-d_v)\le2$, so $d_v\le1/2$. Also $C/2-h\ge s_v/5$ by taking $t=C^{-2}$ and $s_v\le C/2$. Hence $J-h\ge z/5\ge1/5$. Maximizing the preceding affine bound times $1-J$ gives, for $J\ge a$,
$$
 (1-J)p_J/p_h\le M=\min\{1/7,(5/2)(1-a),(5/2)(4/5-h)_+\}. \tag{2}
$$

## 3. Conditional estimates

**Copying tie.** For $l=R,J$ with $a\le l<1$, put $q=P(-l,1)$ and $s=K(-l,1)$. As in [the copying comparison](../thirdlast/README.md#3-tied-histories),
$$
 U\ge-q/4,\qquad (1-a)W\ge qP(-s,b)g(a,K(-s,b)).
$$
The Jensen argument there still applies. The continuation through $1,a$ after the first vote of $B$ is convex on $[0,1]$, with supporting slopes at least $v/2-(2+t)/16>0$ for $v\ge a>1/2$, since $K(-v,1)\le1/2$. Replacing that first vote by a copy gives the lower bound, with a final-ability cost at most $q(b-a)/4$.

Put $D=D(-s,b)$. Since $s\le(1-l)/(2-2t)\le1-a$ and $a(b+s)\le1$,
$$
 P(-s,b)g(a,K(-s,b))=\frac{(b-s)(aD-b+s)^2}{16abD}
 \ge\frac{(2a-b)^2}{32a}(1-s/b)(1+2s/(3b))^2 .
$$
At $R$, $s/b\le\min(3/8,r-1/4)/[(2-2t)r]\le9/20$ by §2. At $J$ use $s/b\le1/5$. The polynomial $(1-u)(1+2u/3)^2$ is concave on these intervals and bounded below by $9/10,1$ respectively. Thus, for any $\lambda\ge0$,
$$
 U+\lambda W\ge-\frac{1-l}{8}D_\eta(\lambda),\quad
 D_\eta(\lambda)=\left(1-\frac{\eta\lambda(2a-b)^2}{8a(1-a)}\right)_+,\qquad
 \eta_R=9/10,\quad\eta_J=1. \tag{3}
$$
At $l\ge1$ both differences vanish.

**Leader favored.** At a 3–1 tally $W\ge0$ by descending suffix dominance. When the favorite leads at magnitude $d\ge5/8$, $U\ge0$ by the [leader calculation](../thirdlast/README.md#4-the-two-31-histories). In its informative case the first probability has log derivative at least $8/3-8/5-t/(2-2t)>1/2$, covering the cost of reducing the final ability. If $a\le d$ the order $A$ cannot change the verdict.

**Remaining inequalities.** Set $G(l)=(1-l)\mathbf 1_{l\le5/8}/64$. The two certificates in §4 give
$$
 \begin{aligned}
 U+\lambda_h W&>G(h)+MD_1(\lambda_h)/8 &&\text{at }h, \tag{4}\\
 U&>0 &&\text{on any informative tie }l,\\
 U+\lambda_l W+G(l)&>F(l,t)\min(1-a,3/8,l-1/4)D_{9/10}(\lambda_l)/8
 &&\text{on that tie}. \tag{5}
 \end{aligned}
$$
In (5) the code credits the endpoint $l=5/8$ only on intervals to its left. Intervals to its right verify the stronger version without the credit.

At $h$, $W\ge0$ and $\lambda_{l_*}\ge\lambda_h$. Thus (2)–(4) cover a possible copying loss at $J$, leaving more than $p_hG(h)$. An informative $J$ or $R$ has magnitude strictly greater than $5/8$, so $S>0$ there by interpolation between $U$ and (5), since $\lambda_{l_*}\le\lambda_l$. If a split exists, $r=l_*$. With (3), the bounds $p_R/p_r\le F(r,t)$ and $1-R\le\min(1-a,3/8,r-1/4)$ on a copying $R<1$ show that (5) leaves the split contribution greater than $-p_rG(r)$. By (1) and $h\le r$, $p_hG(h)\ge p_rG(r)$. This proves strict improvement in all cases.

## 4. Certificate and reproduction

Run `sh n7/suffix_ordered/run.sh` from the repository root. [verify.cpp](verify.cpp) uses the [directed integer secants](../thirdlast/README.md#5-reproducing-the-two-certificates), with scale $2^{24}$ and trapped signed overflow. Minima and maxima are taken endpointwise. For $\min(1,n/d)$ with $n\ge0,d>0$, use opposite endpoints, clipping the upper bound to one when the lower denominator is zero. Bisect a widest weighted coordinate, retaining both closed halves. Reject unresolved boxes.

Both checks start at $0\le t\le16/49$. For the first magnitude $j=h$ or $j=l$ clip the upper bound on $t$ by
$$
 j\ge\frac{(\gamma-u)/2}{1-u(\gamma+u)t/2},\qquad
 u=7/8\text{ for }h,\quad u=3/4\text{ for }l.
$$
This follows by applying $K(-uw,C)$ and $w\ge1$ to $h,r$, then using $R\ge r$. For $J$ the right side is less than $7/8$.

**Trailer.** Cover $(h,u,v,t)$ with $7/16\le h\le1$ and $0\le u\le v\le1$, using weights $(4,3,2,6)$. Put $d=1-h$, $u=(a-h)/d$, $v=(b-h)/d$. The [trailer secant](../thirdlast/README.md#4-the-two-31-histories) gives the following lower bound on the left of (4) divided by $d$:
$$
 \frac{f(v,u)-f(u,v)}{v-u}
 +\mathbf1_{\{a<K(h,1),\,T(u)<0\}}
 \left(\frac{11}{10}-\frac{u}{1-u}\right)_+[-T(u)] .
$$
Here $f,T$ are the rational functions in the linked calculation. The lower bound uses the ordering $1ab$ when $a$ copies after confirmation by 1, then sorts its final pair. Count the additional term only if both strict inequalities hold throughout the box. Subtract $1/64$ whenever $h\le5/8$ is possible. If $h\ge4/5$ throughout, the remaining right side is zero. Otherwise use
$$
 M/d=\min\left(\frac1{7d},\frac52\min\left(1-u,\frac{(4/5-h)_+}{d}\right)\right).
$$
Clipping the first fraction at one is harmless since it matters only for $h<4/5$. The run accepts 155,881 boxes at depth at most 38.

**Tied.** Cover $(l,k,v,t)$ with $1/2\le l\le1$, $0\le k,v\le1$, using weights $(9,5,2,2)$. Put $a=l+(1-l)k$, $b=a+(1-a)v$, $w'=[11(1-k)/10-k]_+$. The [tied secants](../thirdlast/README.md#5-reproducing-the-two-certificates) apply because all final dissent magnitudes are at most $1/2<a$ and only the confirmation path in $E$ may meet the second ballot's copying threshold. First require $U>0$. Write $q=\min(1-a,3/8,l-1/4)$ and use $G$ only if $l\le5/8$ throughout. Check
$$
 k[U+G(l)]+w'W>
 F(l,t)\frac{q}{1-a}
 \left[\frac{k(1-a)}8-\frac{9w'(2a-b)^2}{640a}\right]_+ .
$$
This is (5) times $k$. If $w'=0$ throughout check $U+G(l)>F(l,t)q/8$ directly. The run accepts 40,479,338 boxes at depth at most 39.

The [separate rational tests](check.py) compare all six suffixes on 550 profiles, with 356 informative examples and 44 exact threshold equalities. They also check 492 scores by summing joint likelihoods. None of these tests enters the proof.
