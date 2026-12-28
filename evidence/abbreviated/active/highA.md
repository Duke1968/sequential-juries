# The larger fifth ability in the exchange from 02431

Suppose $z\ge.59$, $z/2\le y\le z$ and $z/4\le X,W\le y$. Use the path of AU with $X$ increasing at unit speed and $W$ decreasing at unit speed. We bound the cost, minus the derivative of the gains outside the baseline $F$ divided by $W$, for $W\ge z/2$.

Use $b=y/z$, $h=1/b$, $B=z/W$, $q=1-P(X/2,y)$, $s,v$ from AU with $v$ truncated at zero. Then
$$
 1\le h\le B\le2,\qquad 5/32\le q\le1/2-h/16,\qquad
 0\le s\le.75,\qquad 0\le v\le.5 .
$$
The upper bound on $q$ uses $X\ge z/4$. For $v>0$ we have $s-v\ge(1-t/2)bq$ from AU since $M\ge yq$. Put
$$
 J=h/4+t(3-h)/16,\qquad
 L=.0725-.014t+(.006-.0025t)(h-1).
$$
Then $J\ge zP'$ and $F_X/X\ge L$ by BD and the chord $1/h\le(3-h)/2$. We prove the cost is strictly less than $L$.

## Separable bounds

For the split histories we use (2) and (3) of AU with the new $J$. For (2) the derivative comparison is supplied by the confirmation lemma with $y\le z$. For (3) the proof only needs $M\le1/2$ and the same slope bounds. In both cases $r\le1$ since $B\le2$. The factors $\alpha^2\beta$ are at most $1-tC_s$ for dissent and $1-tC_v$ for confirmation, where
$$
 C_s=.242+.284s,\qquad C_v=.09+.50v.
$$
To see this use the convex functions at the end of AU. For dissent take the tangent at $(M,s)=(.17,.45)$, with intercept above $.201$, slopes at least $.563,.284$, and use $M\ge y/4\ge.07375$. For confirmation take the tangent at $(.11,.45)$, with intercept above $.091$ and slopes above $.002,.509$. Also $1\le\alpha^2/\beta\le3$ for confirmation as in AV.

Put $l=Bs/2$, $H=4.6875B-3.90625$, and
$$
 \begin{aligned}
 R&=1-3l+ts(3-2s)(1+l)/2,\qquad
 k=.008+.025(B-1),\quad j=.008+.0085(B-1),\\
 S&=\frac{(1-s)(1-tC_s)}4\left[
 (q(B-Hs^2/4)+J(1-l)^2)s/2+q(1-l)R_+/16\right]+ks,\\
 V&=\frac{(1-v)v}8\left[(1-tC_v)(qB+J)+J(1+t/8)^2 Bv+Uv^2/4\right]
 -[k+.055(1-q)(2-B)]v,\\
 U&=B^2\max\{3(J-qB),J-qB\},\qquad
 D=L-.05(1-q)(2-B).
 \end{aligned}
$$
Here $U$ denotes a coefficient only. As in AV use $B^3\ge H$ in the dissent cost. For confirmation, expanding the last square in (2) of AU gives the signed quadratic term bounded by $Uv^2/4$ inside the bracket. Together with the agreement estimate $(1-q)(2-B)(.05-.055v)$ it therefore suffices to prove
$$
 S<D,\qquad S+V<D+j(1-t/2)q. \tag{1}
$$
Indeed for $v=0$ one may add $ks$ freely. Otherwise $k(s-v)\ge j(1-t/2)q$ since $k/B\ge j$ by concavity.

## Endpoint reductions

Both left sides minus right sides in (1) are convex in $q$. We can therefore use either $q_0=5/32$ or $q_1=1/2-h/16$. Replace $U$ by
$$
 U_0=3[JB^2-6q_0(B-1)],\qquad U_1=JB^2-q_1(12B-16)
$$
respectively. The first bracket is nonnegative by $J\ge1/4$ and $B^2\ge4(B-1)$, and $B^3\ge6(B-1)$ by minimization. For the second use $J\le3B/8\le q_1B$ and the tangent to $B^3$ at $2$. The differences are now affine in $h$, so take $h=1,B$.

After adding $.0044(1-t)^2$ the differences are convex in $t$. Indeed, choosing either $R$ or zero before taking the maximum, the magnitude of the possible negative quadratic contribution is bounded by
$$
 .455(1/256+3\cdot.4375/512)+.34/256<.0044
$$
from $s(1-s),v(1-v)\le1/4$, as in AV. The cubic $J(1+t/8)^2$ is convex. Thus take $t=0,1$.

Finally add $.0075(B-1.6)^2$. The resulting differences are convex in $B$. For $h=1$ all terms are already convex. For $h=B$, consider half the second derivative. The term $q(1-l)R_+$ is convex as a product of nonnegative decreasing convex factors. Write $J=J_0+aB$, $3/16\le a\le1/4$. The negative contribution from the remaining terms of $S$ has magnitude at most
$$
 \frac1{32}\left[\frac{1-75s^2/64}{16}+\frac14(s-3s^2/4)\right]\le\frac1{256}.
$$
Indeed $q'$ is zero or $-1/16$, and half the second derivative of $J(1-l)^2$ is $-as+(J_0+3aB)s^2/4$. The last numerical bound follows by completing the square.

Both $U_i$ are convex, as is $-jq_i$. The remaining possible negative contribution, from $V-D$, is bounded in magnitude when negative by
$$
 \frac{.05-.055v}{16}
 +\frac{v(1-v)}8(1/16-3v/16)
 \le .003125+.004375v-3v^2/256<.00355 .
$$
Here the term in $v$ inside parentheses uses the positive curvature of $JBv$ and the last bound uses $v\le1/2$. For $S-D$ alone use $.05/16$. The sum of the two allowances is below $.0075$. The only pairs $(B,h)$ left are $(1,1),(2,1),(2,2)$.

## Quadratic bounds at the endpoints

Write
$$
 D_*=D-.0044(1-t)^2-.0075(B-1.6)^2 .
$$
At $B=t=1$ use $R_+=R$, as in AV. Otherwise replace $R_+$ by $[1-.75(B-t)s]^2$. At $t=0$ this is the square majorant of $(1-3Bs/2)_+$, and at $B=2,t=1$ it is the bound from AV.

Use the completing-square rule of AV. The table gives $(a,b',d,m)$ for the two functions $10^4S,10^4V$ with centers $.43$ for $s$ if $B=1$, $.55$ for $s$ if $B=2$, and $.40$ for $v$ throughout. Thus for displacement $u$ the function is bounded by $a+\max(b'u,0)+du^2$ when $b'u\ge0$ and by $a$ otherwise. This last bound holds also at the sole positive $d$ since the linear coefficient there exceeds $125>45(.55)$.

| $B,h$ | $t$ | $i$ | $10^4 S$ | $10^4 V$ |
|---|---|---|---|---|
| $1,1$ | 0 | 0 | $133,43,-292,135$ | $-56,-291,-370,2$ |
| $1,1$ | 0 | 1 | $225,34,-579,226$ | $105,23,-596,106$ |
| $1,1$ | 1 | 0 | $116,6,-185,117$ | $-34,-261,-439,5$ |
| $1,1$ | 1 | 1 | $180,-36,-347,181$ | $100,-29,-693,101$ |
| $2,1$ | 0 | 0 | $275,148,-178,298$ | $100,24,-559,101$ |
| $2,1$ | 0 | 1 | $413,-46,-644,414$ | $236,-24,-1531,237$ |
| $2,1$ | 1 | 0 | $243,163,-4,276$ | $149,187,-461,164$ |
| $2,1$ | 1 | 1 | $328,-3,-185,329$ | $225,-56,-1540,226$ |
| $2,2$ | 0 | 0 | $290,72,-99,301$ | $271,497,-446,317$ |
| $2,2$ | 0 | 1 | $398,-79,-461,402$ | $352,313,-1412,370$ |
| $2,2$ | 1 | 0 | $250,126,45,277$ | $273,540,-354,324$ |
| $2,2$ | 1 | 1 | $316,-4,-98,317$ | $310,224,-1376,320$ |

For instance in the last row the shifted $10^4V$ is
$$
 309.421875+223.125u-1741.11328125u^2-818.84765625u^3+234.375u^4 .
$$
The maximum of the coefficient after removing the constant and linear terms and dividing by $u^2$ occurs at $-.4$ and is below $-1376$. For $10^4S$ in that row the constant is below $315.94$, the slope lies between $-4$ and $-3$, and the remaining coefficient after the same division is at most
$$
 -271.93+940.83(.2)+[-372.70+8.33(.2)](.2)^2<-98
$$
by monotonicity on $[-.55,.2]$. The first $m$ is more than $19$ below $10^4D_*$ in every row. The two $m$'s together are more than $1.9$ below $10^4[D_*+j(1-t/2)q_i]$, the smallest margin being $1.9375$ in the last row. This proves both inequalities in (1).
