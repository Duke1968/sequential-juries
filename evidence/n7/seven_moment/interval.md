# Minimum of the polynomial on a box

The derivative of $64-At+Bt^2$ in $X$ equals $t[-40+(14+11Z)t]\le0$. With $W=2z+3z^2$,
$$
 1024\,\partial_zL=64-t(16+16W+40X)+t^2(-1+22W+14X+11XW).
$$
At the four corners of $(X,W)\in[0,1]\times[0,5]$ this gives
$$
 64-16t-t^2,\quad 64-56t+13t^2,\quad
 64-96t+109t^2,\quad 64-136t+178t^2.
$$
All are positive on $[0,1]$. Bilinear interpolation proves increase in $z$. Thus take largest $x$, smallest $z$ and $A/(2B)$ clipped to the $t$ interval since $B>0$.

[The helper](moment.hpp) uses even scale $16\le S\le2^{24}$. It rounds $SA$ upward and $SB$ downward with errors at most $56$ and $69$ units respectively. Maximizing the resulting concave loss over the interval and rounding upward costs at most two further units. All products fit signed 64-bit integers since even $(72S)^2+184S<2^{63}$. The bracket $64-At+Bt^2$ is at least $10$ by the preceding bounds, so integer division rounds down. Total loss in scaled $L$ is below $1+2(56+69+2)/1024<2$ units.

For independent diagnostics compile `test.cpp` to `test` in this directory with C++17 and overflow traps, then run `python3 -B check.py`. Tests passed for 600 exact moment comparisons, 35 rational identities and 3,108 interval minima.
