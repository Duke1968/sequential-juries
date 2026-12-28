# Excluding the second strongest from last place after an increasing triple

**Claim.** In the five-observation problem with quota four, $23465$ cannot maximize. For $a_7/a_6\ge13/8$ this follows from the [separated case](../five_close/README.md). Otherwise at least one of $34562,23564,24563$ strictly beats it.

Divide abilities by $M=a_7$ and put $t=M^2$. Write the disputed order as $(x,y,z,1,a)$, $0<x<y<z<a<1$, $a\ge8/13$. At bias magnitude $v<h$ a confirming or dissenting ballot has probability $P(\pm v,h)$ and new magnitude $K(\pm v,h)$, where
$$
 D(v,h)=2+tv(h-v),\qquad P(v,h)=(h+v)D(v,h)/(4h),\quad K(v,h)=(h+v)/D(v,h).
$$
At $v\ge h$ copy. The first four voters here always act informatively on every history. The confirming magnitude and probability increase with $v$, the dissenting magnitude decreases. Both magnitudes increase with $h$, while confirmation probability decreases. In $t$ the confirming magnitude decreases and the other two quantities increase. These signs follow directly by differentiation.

## Whole-score bounds

First compare $U=(\rho-1/2)/M$ on each box. Ignoring the quota makes this score nondecreasing in every ability and nonincreasing in $t$, by the [convex observation argument](../early_two/README.md). Thus for its upper endpoint take high abilities, low $t$, and conversely for the lower endpoint. Evaluate as the first ability divided by four plus the future gain starting at half that ability. Round the starting bias down for an upper gain and up for a lower gain, since future gain decreases in the prior magnitude. The [shared recursion](../early_two/verify.cpp) adds $(h-v)_+^2/(4h)$ for every observation and averages the remaining gain over the two outcomes.

Subtract the expected final gain lost to unanimity. Starting at half the opener, propagate intervals for the next three confirmations, multiplying their conditional probabilities. Multiply this mass by $(e-v)_+^2/(4e)$ at the fourth magnitude for final ability $e$. If $e\le1/2$ the loss vanishes. Use the opposite endpoint of this loss to enclose the stopped score. A strict lower-vs-upper comparison against any of the three alternatives ends the check for that box.

## A divided difference that stays informative as $a-z$ vanishes

Compare $23564$ against $23465$ using $4U-1$ and divide by $\delta=a-z>0$. Condition on the first two votes, giving magnitude $u=K(\pm x/2,y)$. Since the fourth voter has ability 1, through four the score in these units is the expected square of the magnitude after vote three. The [moment identity](../moment/README.md) makes this
$$
 m_b=u^2+\frac{(b^2-u^2)(1-tu^2)^2}{D_b},\qquad
 D_b=4(1-tu^2)-t^2u^2(b^2-u^2).
$$
Consequently $(m_a-m_z)/\delta=4(1-tu^2)^3(a+z)/(D_aD_z)$.

For votes three and four choose signs $\sigma,\tau\in\{-1,1\}$ denoting dissent and confirmation. Omit $(+,+)$ if the first two agreed, since only then is ballot five suppressed. Put
$$
 v=\sigma u,\ A=P(v,z),\ r=K(v,z),\ V=\tau r,\ B=P(V,1),\ h=K(V,1).
$$
Primes denote replacing $z$ by $a$ in these quantities, dots the corresponding differences divided by $\delta$. By subtraction,
$$
 \dot A=-\frac{v(2-t(v^2+za))}{4za},\qquad
 \dot r=\frac{2(1-tv^2)}{D(v,z)D(v,a)},
$$
$$
 \dot B=\frac{2+t(1-V^2-VV'-V'^2)}4\tau\dot r,\qquad
 \dot h=\frac{1-ht(1-V-V')}{D(V',1)}\tau\dot r .
$$
For $g(e,h)=(e-h)_+^2/e$, add to the moment difference the following term for each retained sign pair,
$$
 (\dot A B+A'\dot B)g(a,h)+A'B'\,\frac{g(z,h')-g(a,h)}{\delta}.
$$

The last quotient is the average of $\lambda^2-2(1+\dot h)\lambda$ along $(e,H)=(a-s\delta,h+s\delta\dot h)$, $0\le s\le1$, with $\lambda=(1-H/e)_+$. The ratio is monotone along the segment. Therefore take the upper bound on $\dot h$ and minimize the quadratic on the interval enclosing the two endpoint values of $\lambda$. This includes every copying equality.

Finally average the two conditional lower bounds, taking the worse endpoint of the probability $P(x/2,y)$. It never exceeds $27/32$ since $x/2\le y/2$. Strict positivity eliminates the disputed order even in boxes touching $z=a$.

## Verification

[The checker](last.cpp) intersects $[0,1]^5$ with the ordering and $a\ge\lfloor2^{26}8/13\rfloor/2^{26}$. It uses the divided difference only when $z\ge1/4$ throughout the box. All inequalities use outward integer rounding at scale $2^{26}$ with overflow trapping. Failed tests trigger bisection of the widest weighted coordinate, with weights $(2,3,5,6,1)$. The run visited 105,664,851 nonempty boxes to depth 41 and closed 11,400,285 by the divided difference. This is a computer-assisted proof.
