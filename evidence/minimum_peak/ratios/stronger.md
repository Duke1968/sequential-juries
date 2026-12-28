# Larger admissible third ability

In the [two-leader theorem](two_leaders.md) the following weaker hypothesis on $C/B$ suffices at every odd size. With $m=M/B>1$, let
$$
h=
\begin{cases}
(2m+3)/25,&1<m\le3/2,\\
(14m-9)/50,&3/2<m<11/6,\\
1/3,&m\ge11/6.
\end{cases}
\qquad C/B\le h.
$$
Throughout, $h\le1/3$, $5h\le2m-1$ and $(1+h)/2<m/2+1/(8m)$. Thus the voters between the leaders copy, as do those after $1,m$. The proof for the second-strongest acting first is unchanged.

For $1<m\le3/2$, $h-r\le7(m-1)/20$ on an active second ballot in the reverse pair. The scaled gain of later weak voters is at most $7mh(m-1)/10$. The earlier bound on the loss from reversal is strictly larger, since
$$m(3-m)-1-3h^2-(14/5)mh>0.$$
The left side is concave in $m$ with endpoint values $8/25$ and $173/2500$. The all-confirmation comparison remains strict because $(3/2)(6/25)^2+4/27<1/4$.

For $m\ge3/2$, consider the strongest acting before voter 1, with incoming magnitude at most $h$. The magnitude after $m$ is at least $m/2$ on confirmation and $(m-h)/2$ on reversal. Put
$$
r_1=(2-m)_+/4,\quad r_2=(2+h-m)_+/4,\qquad f(r)=r^2+hr.
$$
Both $r_i$ are at most $h$. Voter 1 and all later voters add at most $2r^2+r(h-r)=f(r)$ for $r=(1-v)_+/2$ at magnitude $v$ after $m$. Since $r\le r_1$ on confirmation and $r\le r_2$ on reversal, their expected gain is at most $(f(r_1)+f(r_2))/2$.

It suffices to show $F=1/4-h^2-m[f(r_1)+f(r_2)]>0$. Then $1,m$ from zero beats this order even without stopping. On $[3/2,11/6]$ write $u=3(m-3/2)$. Expanding $F$ in the basis $\binom3j u^j(1-u)^{3-j}$ gives the four positive coefficients
$$241/40000,\quad553/360000,\quad41/43200,\quad1/192.$$
Thereafter $h=1/3$ is constant and both $m f(r_i)$ decrease weakly, since $m(A-m)_+$ and $m(A-m)_+^2$ do so for $m\ge A/2$ and $A\in\{2,2+h\}$.
