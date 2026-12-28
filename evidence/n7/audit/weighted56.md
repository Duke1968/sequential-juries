# Weighted exchange after the separated prefix

The [weighted inequality](../single/weighted.md) needs only the [two-vote exchange](suffix_base.md). Work in its units. Reflect the first ballot. The three possible ties are B, E, D. At 3–1, ignore all nonnegative descending advantages except A. All first four ballots are informative since $X/2<Y$, $U<3/4$, $u<7/8<C$. Substituting $u,s,a\le7/8,3/4,1/2$ respectively into $K_t(-w,13/8)$ and using $t\ge\theta=tc^2$ gives
$$
 3/8\le h\le r_B\le r_E,\quad
 r_B\ge \frac{7/16}{1-57\theta/64},\quad
 r_E\ge \frac{9/16}{1-17\theta/32},\quad r_D\ge13/16 .
$$
The log probability ratio B/A is at most $-2v/Y+(5/2)(u-s)<0$ since $U-m\le v$, $u-s\le(1+t)v/2<0.69v$. For E/A only the last ratio can exceed one. Its denominator exceeds $1/8$ and its numerator is at most $1/2$.

### Conditional scores

Use $x=b/c$. For $|w|<x$ the joint mass of two trailer confirmations times the posterior bias is
$$
 (i+w)^2/(4i)+\frac{(i+w)[jD(w,i)-i-w]_+^2}{16ijD(w,i)}
$$
for $(i,j)=(1,x),(x,1)$. Subtract to get $Q(w)$. At a tie, add both first-vote gains and the two weighted second gains to obtain $T(r)=d_0-Q(r)-Q(-r)$ for the opposite order. For $r\ge x$ the weaker first voter copies, giving $T\le0$. At equality $Q(x)=0$. On $7/16\le r<x$, $K(-r,1)<7/16$ by the endpoint $\theta=64/169$, so only $Q(r)$ can clip.

On the active piece $Q(r)$ decreases for $r\ge3/8$. The positive bracket $B(r)$ has negative derivative since $2-\theta(x+3r^2)>0$. Each remaining variable factor $(1-\theta r^2)/D(r,d)$ has derivative $-\theta(d+2r+\theta dr^2)/D^2$. On the clipped piece differentiate at fixed $x$ before substitution. The two pieces join continuously. The sign tests are $-Q'\ge0$ on this latter piece and $(1+\alpha)Q(r)+Q(-r)-d_0\ge0$ on both pieces for the three ties. If $h<x$ the total improvement exceeds $pc\Pr(A)Q(h)/10>0$. If $h\ge x$, B and E cannot cost anything and D has $\alpha=0$.

### Independent integer calculation

[Verifier](weighted56.py) derives the seven cleared expressions directly from the mass formula. Clipping implies $j=(x-r)/(1-r)\le(1-\theta r)/D(r,1)$. Use $j=y(1-\theta r)/2$ for the derivative and $j=y/2$ for the clipped tie inequality, enlarging the respective domains. The active case uses $j=y$. With $W,X,Z\ge0$ let
$$
 y=W/(1+W),\quad \theta=64Z/[169(1+Z)],\quad
 r=(L/(1-\beta\theta)+X)/(1+X).
$$
For original coordinate degrees $(e,f,g)$, multiplying by the respective positive denominators to those powers bounds the lifted degrees by $(e,f,f+g)$. The original checker expands binomial products. Independently evaluate the lifted integer polynomial on every integer grid point from zero through those degrees. In each coordinate, forward differences of order $i$ divided by $i!$ give the falling-factorial coefficients. Three successive conversions recover all monomial coefficients by tensor interpolation. The counts are $850,936,825,936,825,560,825$, all 5,757 strictly positive. Closure gives the weak inequalities even on faces represented by infinite parameters.
