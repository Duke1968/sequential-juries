# Active middle inversion in the large-ratio branch

[Original](../midseven/README.md) and [driver](../midseven/verify.cpp). Put $p=a_6,t=p^2,C=a_7/p$ and divide the other abilities by $p$. The [large opening](../between/README.md) separately handles $C\ge5/2$. Here $2\le C\le5/2,\ tC^2\le1$. For $x,y,z,C,c,d,e$ with $x<y>z$, assume $z\ge K(x/2,y)$, including equality. The shared seam also belongs to [copying](../copyseven/README.md), which this proof does not use. Take $d>e$ by the [suffix theorem](../suffix/README.md).

## Preparatory bounds

Write $D(u,b)=2+tu(b-u), K=(b+u)/D, P=(b+u)D/(4b)$, $g(b,u)=(b-u)_+^2/(4b)$. Put $k(u)=K(-u,C)$ and $W(u)=(C-u)D(-u,C)$. After multiplying by $4C$ and removing the fixed term, the score is the expected squared magnitude before $C$ plus gains after dissent weighted by $W\le4k$. All other histories after $C$ copy.

* For $X=(u/b)^2,L=tb^2$, the conditional second moment after $b$ divided by $b^2$ is $H=[1+3X-2LX(1+X)]/[(2-LX)^2-L^2X]$ on $X\le1$. [Slope checks](active_slope.py) prove $H_X\ge(3-L)/4$, $H+LH_L-XH_X\ge(1-LX)/4$ and $H\le(1+3X)/4$. Thus, as in [the three-observation bound](../late/early.md), raising the three remaining abilities to one and ignoring stopping bounds the weighted gain by $k(1-k)(23-9k)/16\le7(1-k)/8$ for $k<1$. Indeed the first two updates leave expected square at most $1-(3/4)^2(1-k^2)$ and the last value is $(1+\mathrm{square})/4$. The raising step uses [convex posterior averaging](../opening/README.md).
* If $y\le h=11/20$, sort the triple using [the moment theorem](moment.md), then replace its largest by one. The old prior at the last observation is at most $3h/4$, so the improvement is at least $(1-9h^2/64)(1-h^2)/4$. On unanimity the old magnitude is at most $7h/8$. Sort the trailer descending conditionally for an upper bound. Each active confirmation shrinks the gap by a factor at most $(1+t)/2\le5/8$, since $b-K(u,b)=(b-u)(1+tbu)/D$. The old gain is at most $1.58(7h/16)^2$. Otherwise the magnitude is at most $3h/4$, giving $7(3h/8)/8$. Unanimity has probability at least $1/4$ and the weighted upper bound is strictly smaller than the improvement, checked in [active_pair.py](active_pair.py).

## Pair margins and histories

For $y\ge11/20$ put $v=x/(2y),w=z/y,T=ty^2,\delta=1-w$. Compare $1,w$ to $w,1$ in units of $y$. In [active_pair.py](active_pair.py) evaluate both orders for each signed prior $\pm v$ directly from $H$ and $P$. Clear the positive denominators and divide by $\delta$. For the mass cap also remove $T$ by exact division, restoring equality at zero. The scaled Bernstein controls on $[0,1/2]\times[1/2,1]\times[0,1/4]$ are all positive. This checks the full box used by [the coefficient test](../sixsort/verify.py), wider than the application $w\ge.65$ in [sixsort](../sixsort/middle.md). The four magnitudes increase. For confirmations the mass losses lie in $[0,\delta(1+w)/(8w)]$. The moment gain exceeds $3(2-3T)(1+w)y^2\delta/100$. At $w=K_T(v,1)$ the old agreement–dissent history has zero mass, so the extrapolated zero magnitude is harmless.

Write $A,B$ for agreement and split followed by confirmation, $D,E$ for the respective dissents. The old tied inputs are $k_B\le k_E$, with $k_A\le k_B$. Only $B,E$ are tied after dissent by $C$. If $c<d$ and $c\le k_B$, the [conditional suffix result](../suffix/README.md) permits replacing the fixed old suffix by decreasing order. Hence $c\le k_A$ implies zero old unanimity gain. In particular $c<9/16$ can be omitted since $k_A\ge1-(7/8)/2$ and the other bounds are independent of $c$.

For $D$ the agreement probability rises and $A$ loses mass. The leader gain $G$ at 3–1 is $P(-k,c)B(K(-k,c))$ for $k<c$, zero otherwise. Here $B(l)=P(l,d)[K(l,d)+g(e,K(l,d))]$ below $d$, then $l$. A tangent $\alpha K+\gamma$ to $K+g(e,K)$ has $\alpha\ge1/2,0\le\gamma\le1/4$, giving curvature $(\alpha-3tl\gamma)/(2d)>0$ after weighting. This $B$ joins the identity smoothly, has nonnegative slopes and nonnegative intercepts (at $d$ the intercept is zero). The same support formula at $-k$ proves convexity of $G$, including the join to zero. Therefore $G'\le-G/(1-k)$. For $u\le2/3$, $[W(1-k)]'=2C-2u-2-t(C^2-3u^2)\ge0$ by minimizing at $t=C^{-2}, C=2,u=2/3$. Both $D$ magnitudes are at most $1/2$. This contribution cannot fall.

## Tied continuation and the loss bound

An independent route to [the slope lemma](../splitseven/stronger.md) uses the stopped 3–2 value $M(u)/d=(1+x^2)/4+qg(\lambda,s)$ for $x=u/d<1,\lambda=e/d,L=td^2,D=2-Lx(1+x),q=(1-x)D/4,s=(1-x)/D$. A tangent $\alpha-\beta s$ to $g$ has $\alpha\ge0,0\le\beta\le1/2$. Since $q''\ge0,(qs)''=1/2$, the supported value has curvature at least $1/4$. The join at $x=1$ to $x/2$ has nonnegative slope jump. To prove $M'(u)\ge3x/8$, multiply the excess by $16\lambda$ on the active part. This gives
$$2x\lambda-[2+L(1-3x^2)](\lambda^2-s^2)+4(1-x)(\lambda-s).$$
Concavity in $\lambda$ reduces the test to $s$ and one. The former gives $2xs$ and the latter has 27 positive Bernstein controls and one zero after multiplication by $D^2$. The inactive part is immediate. Thus $M$ extends evenly and convexly with $M'(u)\ge3u/8$ up to one, including copying.

For $k<c$ let $r=K(k,c)\ge s=K(-k,c)$, $P=P(k,c),Q=1-P$. The tied value $V=PM(r)+QM(s)$ is convex. Indeed the two supporting curvatures sum to $(\alpha_r+\alpha_s+3tk(\gamma_s-\gamma_r))/(2c)\ge0$, since tangent intercepts decrease. Jensen gives $V\ge M(k)$, so the join to copying is convex. Use $P'\ge0$, $Pr'+Qs'\ge0$ by [active_slope.py](active_slope.py), $r-s\le k$, $Q|s'|\le(1-k/c)/4$ by substitution. Then
$$V'\ge(3/8)[P'(r^2-s^2)/2+(Pr'+Qs')r]\ge(3/8)[kH_X-Q|s'|(r-s)]\ge3k(2-t+k)/32.$$
For $k\ge c$ the bound follows from $M$ directly. The convex gain $V-k/2$ vanishes for $k\ge1$. Above the smallest old input $k_B<1$ its right-derivative increments represent it as a mixture of $(\xi-k)_+$ of total mass at most $1/2-3k_B(2-t+k_B)/32$. Below $k_B$ the same mixture is a supporting line. The weighted old minus new hinge sum is nonpositive at $k_B$ and has just one possible interior downward slope jump, the new $E$ input. This justifies the two endpoint tests in [the driver](../midseven/verify.cpp), including coincidences and $k_B=1$. A single active new term is nonpositive, so zero is safe when $\delta$ can vanish.

On $A$ use [the original loss formula (2)](../midseven/README.md). For trailer continuation $M_+(u)=g(d,u)+P(u,d)g(e,K(u,d))$, the second summand is at most $(1+t)^2/4$ times the first. On $9/16\le u<d$ its negative log derivative times $1-u$ is at least $7/8-7/18$ when positive, since $D\le33/16$, $K_u\ge2/D^2\ge7/16$ and $P_u/P\le1/(2u)$. For the first the bound is two. The resulting weighted lower bound exceeds $3/2$. Integration from the new to the old input gives the loss formula, using $(1-u)^{-1}$ only below one. The positive part covers vanishing gains.

## Arithmetic and independent replay

* [Archived driver](../midseven/verify.cpp) uses signed dyadics at 24 bits. Its quotient endpoints select denominators by numerator sign, with negative remainders rounded down. All positive clips are monotone. Both coordinate cuts use outward endpoints. The exact counts $715797=2(357899)-1$ leave no discarded nodes. Overflow trapping was enabled in [the driver](../midseven/run.sh).
* [Independent checker](active_middle.cpp) changes the secant path to vary the prior first. For row weights $L,N$ and inputs $i,j$ it evaluates the hinge as $[(L-N)(\xi-j)-L(i-j)]/\delta$ and the quadratic loss using $(L-N)(c-j)^2-L(i-j)(2c-i-j)$. It rounds out to $2^{-32}$ and bounds every stored endpoint strictly below $2^{60}$ in modulus. Products use signed 128-bit temporaries. Denominators must be positive. Different split weights give 984,361 visits, 492,181 strict leaves, no pruned cells, maximum depth 43 and a minimum normalized gap of $45/2^{32}$ for the moment bound less the loss bounds. Closed children cover the parent and the final binary count is checked. [Identities](active_slope.py) verify the alternative secants and losses.

Run from the project root after the project gates. On macOS use the SDK include path as in the original driver.

```sh
.venv/bin/python3 -B n7/audit/active_pair.py
.venv/bin/python3 -B n7/audit/active_slope.py
D=tmp/n7/independent_audit/mid01
mkdir "$D" && clang++ -std=c++17 -O3 -ftrapv -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1" n7/audit/active_middle.cpp -o "$D/verify" && "$D/verify"
```
