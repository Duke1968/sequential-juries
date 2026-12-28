# The last vote

On an undecided path of [the exchange](high.md), let $h=\pm1$ denote the response of voter $c$. Skip this response if it produces margin three, ending voting. With $D(v,c)=2+tv(c-v)$ and bars denoting means, define
$$
 k=K(hr,c),\quad l=K(hs,c),\quad P=P(hr,c),\quad Q=P(hs,c).
$$
Subtract $K D=c+v$ at the two inputs and expand $P$ to get
$$
 \dot k=h\dot r\frac{1-t\bar k(c-h(r+s))}{\bar D},\qquad
 \dot P=h\dot r\frac{2+t(c^2-r^2-rs-s^2)}{4c}.
$$
Let $g_d(v)=(d-v)_+^2/(2d)$, and let $\lambda$ be the average of $(1-v/d)_+$ between $k$ and $l$, using its value at equality. Then the divided difference of the sixth gain on this path is
$$
 (\dot A Q+A\dot P)g_d(l)-A P\dot k\,\lambda .
$$

[high.cpp](high.cpp) sums lower endpoints of all these terms and the preceding contributions. It requires strict positivity throughout the two boxes in $(a,w,t,c,d)$, with $w,c\in[7/8,1]$, $t,d\in[0,1]$ and $a$ as above. It uses [gain secants](../six_front/verify.cpp), outward arithmetic at $2^{-24}$ and longest-side weights $(3,5,4,2,1)$. Overflow traps are enabled. No division by $1-w$ is needed on boxes touching unity.

| Margin | Visits | Depth |
|---|---:|---:|
| 0 | 1,364,317 | 23 |
| 2 | 5,821,391 | 30 |
