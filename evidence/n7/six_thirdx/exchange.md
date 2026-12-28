# First and last exchange

Use [normalized magnitude and one-vote notation](../six_weakop/exchange.md). Compare $(x,y,1,w,c,d)$ with $(d,y,1,w,c,x)$, for $x<d$ and $y\ge2/3$. Dots are new minus old over $\delta=d-x$. Both second and third observations are active.

Write $H_y(X)$ for the [one-step moment](../moment/README.md) given squared magnitude $X$. Through vote three the score secant is
$$
\frac{H_y(d^2/4)-H_y(x^2/4)}{2\delta}\ge\frac{d+x}{8}H'_y(x^2/4).
$$
Evaluate the [derivative formula](../six_sec_order/interval.md) at the lower endpoint of $x$, then use lower $T$ and upper $k$ by the stated derivative signs.

Take signs $i,j=\pm1$. For paired inputs $U,V$ to ability $h$ and sign $e$, write $a=K(eU,h), b=K(eV,h)$ and $p,q$ for the associated probabilities. With bars denoting averages, subtraction gives
$$
\dot a=e\dot U\frac{1-t\overline{a,b}(h-e(U+V))}{\overline{D(eU,h),D(eV,h)}},\quad
\dot p=e\dot U\frac{2+t(h^2-U^2-UV-V^2)}{4h}.
$$
Apply twice, initially $(U,V,\dot U)=(x/2,d/2,1/2)$, with $(h,e)=(y,i)$ then $(1,j)$. Denote second-ballot probabilities by $p,q$, third by $f,g$. At margin $1+j(1+i)$ add
$$
 pf\dot R+(\dot p f+q\dot f)R_{\rm new}
$$
for future gain $R$. Use the [weighted recursion](../six_front/README.md#2-propagating-weighted-secants) starting at mass $pf$ and ratio $pD(jK(ix/2,y),1)^2/4$, with [the terminal adjustment](terminal.md).
