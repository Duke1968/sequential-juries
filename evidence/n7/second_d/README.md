# Excluding an undersized second voter when the largest suffix voter is sixth

**Theorem.** Normalize by $p=a_6$ and let $C=a_7/p\in[2,2.46]$, $t=p^2<1/C^2$. Suppose
$$
 0<x<y_0<d_0<1,\qquad 0<e<c<d_0.
$$
Then $(x,y_0,1,C,c,d_0,e)$ is strictly suboptimal. For $y_0\ge.30$ simply exchange voters two and six, even when $e>y_0$. For smaller $y_0$ we permit a change of opening set. The small-ability proof is analytical. The exchange uses a computer-assisted derivative comparison. All decimals denote rational numbers.

Use the [normalized formulas](../dmove/README.md)
$$
 D(a,b)=2+ta(b-a),\quad P(a,b)=(b+a)D(a,b)/(4b),\quad K(a,b)=(b+a)/D(a,b)
$$
for an informative ballot at signed prior $a$ and ability $b$. Otherwise copy. With $u$ the magnitude before $C$, write
$$
 F=4C[(\rho-1/2)/p-C/4]=M+R,\quad M=\mathbb E u^2.
$$
Only dissent by $C$ can give later gains. The magnitude and weight for subsequent normalized gains are
$$
 k=(C-u)/D(-u,C),\qquad W=(C-u)D(-u,C)\le4k .
$$
These follow from the [gain identity](../opening/README.md). The [one-step second moment](../moment/README.md) from squared magnitude $a$ at squared ability $b$ is
$$
 H_b(a)=a+\frac{(b-a)_+(1-ta)^2}{(2-ta)^2-t^2ab}.
$$
For $0\le a\le b\le1$ it is between $b/4+\beta a$ and $b/4+3a/4$, where $\beta=11/16$, by convexity and the slope at zero for the lower bound, and the increment formula for the upper bound.

## 1. Small second voter

Suppose $y_0\le.30$. Since $u\le1/2+3y_0/8$, we have $k\ge s=111/160$. If $d_0\le s$, every suffix ballot copies. Swapping $y_0,d_0$ strictly improves the moment by the [sorted moment derivatives](../sixend/README.md). This argument also applies at any $y_0$ whenever $d_0\le9/16$, since $u\le7/8$ always.

Let $d_0>s$. Our old moment satisfies $M\le1/4+21y_0^2/64$. A new opening $a,d_0,1$ with $a<d_0$, followed by $C$ and the remaining voters in any order, gives moment at least
$$
 1/4+\beta d_0^2/4+\beta^2 a^2/4 .
$$
Set $f_j(r)=r(1-r)[2-(3/4)^{j-1}(1+r)]$. On a history with $s\le k<d_0$, an upper bound on $R/d_0^2$ from $j$ remaining observations of ability at most $d_0$ is $f_j(k/d_0)$ by the [unstopped estimate](../late/early.md). Both $f_2,f_3$ decrease on $[s,1]$ by differentiation. At $k\ge d_0$ use zero.

* For $c\ge s$ use $a=c$. The first three ballots agree unanimously with probability at least $1/4$. On this history dissent by $C$ gives a 3–1 tally favoring the trailer. By [suffix dominance](../suffix/README.md) upper-bound the gains there by sorting the remaining abilities in descending order. Only confirmations keep this history live. Each active confirmation at ability $b$ from bias $v$ leaves gap $b-K(v,b)\le(5/8)(b-v)$. Thus successive gains decrease by at least the factor $(5/8)^2$ in the sense that the next gain is at most this multiple of the preceding gain. Use $W\le4k$ and decrease $k/d_0$ to $s$. The resulting bound is $U=[1+(5/8)^2+(5/8)^4]s(1-s)^2<f_3(s)$. Hence
$$
 R/d_0^2\le [U+3f_3(s)]/4<.192<.199<\beta/4+\beta^2 s^2/4-(21/64)(.30)^2 .
$$
The final expression bounds the moment increase divided by $d_0^2$ below, since $\beta^2 s^2/4-(21/64)(.30)^2>0$ and $d_0\le1$.
* For $c<s$ use $a=y_0$. Voter five copies. On an initial agreement, either this ends the election or the trailer requires the final two votes. In the latter case dissent by $d_0$ ends the election and confirmation leaves magnitude at least $k>e$. Thus the only gain comes from $d_0$, bounded in units of $d_0^2$ by $s(1-s)^2$. An opening split has probability at most $1/2$ and permits at most $f_2(s)$. Therefore
$$
 R/d_0^2\le [s(1-s)^2+f_2(s)]/2<.111<.132<
 \beta/4-(21/64-\beta^2/4)(.30/s)^2 .
$$
Again the moment increase suffices.

## 2. Exchange when $y_0\ge.30$

Take $y=y_0+l$, $d=d_0-l$ over $0\le l\le d_0-y_0$ and use dots for differentiation in $l$. We need only $d_0>9/16$ as noted above. We prove
$$
 \dot F>.34(y-d). \tag{1}
$$
The right side integrates to zero. All values are continuous piecewise rational with the same limits through copying thresholds, so integration gives strict improvement.

The [sorted moment derivative estimate](../sixend/README.md) gives
$$
 \dot M\ge (.375-.32t)y.
$$
Indeed $\partial M/\partial(y^2)\ge(3-t)(1-t/4)/16-t(1+9/16)/32\ge .1875-.16t$. It remains to bound the cost $-\dot R$.

For each $i=\pm1$ and $j=\pm1$ indicating agreement or split on vote two and confirmation or dissent on vote three, set $v=x/2$ and
$$
 r=K(iv,y),\quad p_i=P(iv,y),\quad h=K_2(iv,y),\quad
 u=K(jr,1),\quad P_0=p_iP(jr,1),
$$
where the subscripts 1 and 2 denote partial derivatives in signed prior and ability, as in the [third–sixth exchange](../dmove/README.md). Both ballots are active throughout. Then
$$
 \alpha=\dot u=jhK_1(jr,1),\qquad
 \dot P_0=P_2(iv,y)P(jr,1)+jp_i hP_1(jr,1).
$$
For each such history after dissent by $C$ use the following inputs to the cost formulas of that exchange:
$$
 B=P_0W,\quad A=-\dot B=P_0\alpha[2+t(C^2-3u^2)]-\dot P_0 W,
 \qquad s=-\dot k=\alpha K_1(-u,C).
$$
Here $s$ can be negative.

To spell out the cost, let $g(b,v)=(b-v)_+^2/(4b)$. For active $c$ the fifth cost is
$$
 \frac{c-k}{2c}[A(c-k)/2-Bs].
$$
After sign $a=\pm1$ at $c$ put
$$
 X=K(ak,c),\quad L=as K_1(ak,c),\quad
 b=B P(ak,c),\quad h_0=A P(ak,c)+asB P_1(ak,c).
$$
These give $L=-\dot X$ and $h_0=-\dot b$. For $k\ge c$ the fifth cost vanishes and only $a=1$ occurs, with $X=k,L=s,b=B,h_0=A$. For $i=1$ retain only $a=j$ since the trailer needs every remaining vote. For $i=-1$ retain both signs at a 2–2 tie.

If $X<d$ put $m=(d-X)/(2d)$. The sixth cost is
$$
 m[h_0(d-X)/2+b(1-m-L)] .
$$
Only sign $i$ at $d$ allows $e$ to vote. Put
$$
 V=K(iX,d),\quad Q=P(iX,d),\quad
 D_y=K_2(iX,d)+iL K_1(iX,d),\quad
 D_w=h_0 Q+b[P_2(iX,d)+iL P_1(iX,d)].
$$
Then $D_y=-\dot V$, $D_w=-\dot{(bQ)}$. We have $D_y>0$ since $h<.75$, $K_1(\pm r,1),K_1(\pm k,c)\le.75$, $0<K_1(-u,C)\le.5$, hence $|L|<.375$ and $D(iX,d)^2D_y\ge1.5-.375(2+2t)>0$. The seventh cost is bounded above by
$$
 \frac{(c-V)_+}{2c}\left[(c-V)_+D_w/2-bQD_y\right]_+ .
$$
Indeed when positive its exact expression uses $e$ instead of $c$ and both factors increase with $e$.

If $X\ge d$ the sixth voter copies. For $i=-1$ this ends the election. For $i=1$ the remaining cost is at most $(h_0)_+g(c,X)$, since $L\ge0$ on every live agreement branch. For active $c$ this follows from $a=j$ and $s$ having sign $j$, and for a copying $c$ one must have $j=1$. These bounds allow $e>d$.

## 3. Verification

The [integer verifier](verify.cpp) proves that the sum of the upper costs in §2 is strictly less than $(.375-.34-.32t)y+.34d$, as required by (1). It uses 381,037 closed boxes, maximum depth 30. Run `sh n7/second_d/run.sh` to reproduce the certificate and separate [exact diagnostics](check.py).

* Use coordinates $(w,y,d,t,C,c)$ with $w=v/y\in[0,1/2]$, $y,d\in[.30,1]$, $t\in[0,1/4]$, $C\in[2,2.46]$, $c\in[9/16,1]$. Smaller $c$ always copies and may be raised to $9/16<d_0$. Propagate $t\le1/C^2$, $y_0\ge\max(.30,2wy)$, $y_0\le d$, $y+d=y_0+d_0\ge y_0+c$, discarding empty intersections only.
* Evaluate $r=yK(iw,1)$ and $p_i=P(iw,1)$ at parameter $T=ty^2$. The derivatives $h$ and $P_2(iv,y)$ are respectively $K_2(iw,1)$ and $P_2(iw,1)/y$ at this parameter. These identities rescale derivatives already taken at fixed $v$. Use the [same directed rounding and threshold rules](../dmove/README.md#3-reproducing-the-certificate) as the third–sixth exchange. In particular intervals use multiples of $2^{-24}$ with overflow traps. At ambiguous copying tests retain both alternatives. Intersect $k$ with $k\le1$ for nonzero costs, since the copying alternative includes zero for $k\ge1$.
* If the lower bound on the strict margin is nonpositive, bisect the widest weighted axis using weights $4,4,7,8,4,7$ respectively. Both halves include the rounded midpoint. Unresolved boxes at the limits of the search halt with an error.
