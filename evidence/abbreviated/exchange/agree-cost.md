# A bound for the fifth-vote cost after agreement

Continue with Appendix AE's opening-agreement variables $n,\alpha,\beta,l,N$ and the notation of the joint gain calculation. We show that the agreement cost vanishes if $B\ge2$ and otherwise is at most
$$
 (1-q)(2-B)(.04925-.06v). \tag{5}
$$
Indeed $l=B(1+N)/2\ge B/2$, and $l\ge1$ gives no gain. Assume $l<1$. As in AE, $n\alpha^2\beta^2\le N$ since both bounds on $L/H$ there hold up to $t=1$. Also the change in $k=K(-U,1)$ helps by the sign test of Appendix I, since
$$
 Wt(z-2k)\le1/2 .
$$
For $z-2k>0$ use $k\ge K(-3/4,1)=1/(8-21t/4)$ and $t[1-2/(8-21t/4)]\le1/2$ by completing the square. Hence by Appendix I the cost divided by $1-q$ is at most
$$
 a\,n\alpha^2\beta^2+b,\qquad
 a=l(1-l^2)/4,\quad b=.06l(1-l)^2,
$$
since $3\beta^2/64\le3(9/8)^2/64<.06$.

For $v>0$ also $n\alpha^2\beta^2+v\le.56$. Indeed $(1-U)/(2z)\le(1+t/8)(1-v)-1/2$ since $U+M\ge z$, and
$$
 \alpha\beta^2\le(1-tz(2+z)/8)(1+tz^2/8)^2\le1-.10t-.014t^2
$$
by $z\ge.59$. Multiply and add $v$. At $v=0$ the resulting bound is at most $.5+.075t-.0195t^2<.56$. At $v=.42$ it is at most $.5+.0645t-.00837t^2<.56$.

Now put $m=n\alpha^2\beta^2\le N\le2l-1$. Dividing the cost estimate by $2-B$ gives at most
$$
 (am+b)\frac{1+m}{2(1+m-l)}
$$
by decreasing $N$ to $m$ in the ratio. When $m\le.56$ it suffices to show
$$
 h(m)=2(.01565+.06m)(1+m-l)-(am+b)(1+m)>0.
$$
The leading coefficient $.12-a$ is positive. Write $u=l-.7$.

* If $-.2\le u\le0$, then
$$
 h'(2l-1)=-.00113+u(.2343+1.409u+2.49u^2+u^3)<0,
$$
since the bracket is positive by $u^3\ge-.2u^2$. Also
$$
 h(2l-1)/l=.00034+.0166u+.878u^2+2.18u^3+u^4>0
$$
by the same substitution and completing the square.
* If $0\le u\le.25$, the discriminant of $h$ is
$$
 -.0000279971-.002112458u-.03204645u^2
 +.03692u^3+.328235u^4+.32922u^5+.0961u^6<0.
$$
The positive terms total less than $.036u^2$.
* For $.95\le l\le1$, $h'(0)=.0313+.12(1-l)-a-b>0$ and $h(0)>0$ for $l<1$.

Finally if $m>.56$ we must have $v=0$. The ratio increases in $m$ by division, since the reciprocal term has numerator $l[b-a(1-l)]/2<0$. At $2l-1$ the ratio is $a(2l-1)+b$. For $l\ge.78$ this is less than $.04925$ by Appendix V's $3/64$ estimate with the extra $.005l(1-l)^2$. This proves (5).
