# Exchanging the third and sixth voters

Divide abilities by $M=a_7$, and set $t=M^2$. Consider an order $(x,y,z,1,c,d,e)$ with
$$
 x,y\le1/2,\quad 0<e\le c\le1/2<z<d,\quad d\ge8/13.
$$
Then exchanging $z,d$ improves reliability strictly, conditional on **either** opening outcome. The same fixed exchange works on all histories. For four weak voters this removes $ij46$ with rank 5 sixth. At a lower $d$ the [ratio rule](../positions/threshold.md) already requires rank 5 third.

## Conditional calculation

Use units of $4(\rho-1/2)/M$. At input magnitude $v$ an observation of ability $h$ has gain $g(h,v)=(h-v)_+^2/h$. Write
$$
 D(v,h)=2+tv(h-v),\quad K(v,h)=(h+v)/D(v,h),\quad P(v,h)=(h+v)D(v,h)/(4h).
$$
The sign of $v$ is positive for confirmation and negative for dissent. Opening agreement leaves bias $u\le3/8$ by $K(x/2,y)\le (x/2+y)/2$ on activity, and $x/2\le1/4$ on copying. A split gives $u\le y/2\le1/4$.

Put $\delta=d-z$. Primes describe the rival and dots mean new minus old divided by $\delta$. Use the [third and fourth ballot secants](../six_zd/README.md#1-conditional-comparison) unchanged through the path masses. In particular $L=1-tu^2$, $D_b^*=4L-t^2u^2(b^2-u^2)$, and the through-four score secant is
$$
 4 L^3(d+z)/(D_z^*D_d^*).
$$

At signs $i,j$ of votes three and four the lead of the posterior favorite is $m=1+j(1+i m_2)$ with $m_2=2$ for agreement and zero for a split. Omit $m=4$. When $j=1$ and $m=2$, the magnitude is at least half, the fifth voter necessarily confirms, and all remaining gains vanish. Otherwise add the continuation gain multiplied by its path probability. Both the probability and the continuation vary. For each product $AB$ intersect the enclosures from $\dot A B+A'\dot B$ and $\dot A B'+A\dot B$. Also use direct subtraction on a path if $\delta$ is bounded away from zero.

## Continuation

At five and seven the ability $b$ is unchanged. The gain secant is $-2\dot v$ times an intermediate value of $(1-v/b)_+$ between the endpoint fractions. For voter five, apply the [clipped update and probability secants](../six_zd/README.md#2-the-last-two-votes) with ability $c$, retaining the copying excess on confirmation. In the probability denominator one may raise the lower endpoint of $c$ to the smaller input lower endpoint, since below this both observations copy and the secant is zero. Skip a sign $k$ that decides the election. The new lead is $m_5=1+km=\pm1$.

Let $v,v'$ now be the two inputs at vote six. Its gain secant is bounded by the range of
$$
 q^2-2(1+\dot v)q
$$
between the endpoint fractions $(1-v/d)_+$ and $(1-v'/z)_+$, strengthened below by [both last-gain bounds](../six_zd/README.md#2-the-last-two-votes). Indeed differentiate along the segment from $(v,d)$ to $(v',z)$. The clipped fraction lies between its endpoint values. The sign needed for vote seven is $i=-m_5$.

Set $V=\min(v,d)$, $W=\min(v',z)$. Use $\dot V=\dot v$ on certain activity and the hull of $\dot v,-1$ if copying is possible. The sixth probability and output secants are
$$
\begin{aligned}
\dot P&=\frac i4\left[
 \frac{V(2-t(V^2+zd))}{zd}
 +\dot V\frac{2+t(z^2-V^2-VW-W^2)}{z}\right],\\
\dot K&=\frac{it\bar K\bar V-1+i\dot V(1-t\bar K(\bar b-i(V+W)))}{\bar D}.
\end{aligned}
$$
Here $\bar b=(d+z)/2,\ \bar V=(V+W)/2$ and the other bars average evaluations at $(iV,d),(iW,z)$. The first identity inserts the intermediate probability at $(iV,z)$. The second differences $DK=b+iV$ using the midpoint product identity. On sixth copying, dissent has zero probability and confirmation leaves at least $z\ge e$, so clipping preserves the last gain. If both orders copy at six both remaining gains are zero.

## Reproduction

Run `sh n7/q4zd/run.sh`. The [integer verifier](verify.cpp) uses the two $u$ intervals above, $z\in[1/2,1]$, $d\in[8/13,1]$, $c,e\in[0,1/2]$, $t\in[0,1]$ and closed constraints $z\le d,\ e\le c$. It bisects a widest weighted side with weights $(6,5,5,4,2,2)$ in that order. The grid is $2^{-26}$, endpoints overlap, and signed overflow traps are enabled. Strict positivity took 1,324,531 visits after a split and 724,377 after agreement, with maximum depths 34 and 35. [Direct joint likelihoods](check.py) verified 700 conditional secants including 400 exact fifth and 100 exact sixth thresholds.
