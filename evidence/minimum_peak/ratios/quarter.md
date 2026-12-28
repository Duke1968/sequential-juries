# An all-size quarter bound

At **every odd size** $n\ge3$, all optimal orders put the strongest by $k+1$ if $B/M\le4/5$ and $C/B\le1/4$. Use the notation and elementary bounds of [regions.md](regions.md). Here $m\ge5/4$, $g\le1/4$ and
\[
 mG\ge m^2/2+J(g),\qquad J(g)=1/8+59g^2/800 .
\]
The opening $C,B,M$ is available for $n\ge5$. For $n=3$ the only late orders have both other voters before $M$, and the weaker bound $G\ge m/2+1/(8m)$ by opening $B,M$ suffices.

If $B$ precedes $M$, the all-confirmations magnitude is at most $5/8<G$. All fresh pre-$M$ magnitudes are at most $5/8$, so on either ballot by $M$ the magnitude is at least $(5/4-5/8)/2=5/16>g$. Every later voter copies. The first-dissent proof gives strict exclusion because each fresh list through $M$ is early.

If $B$ follows $M$, ignore stopping. All pre-$M$ magnitudes are at most $g$, and every voter between $M$ and $B$ copies. Use zero scale for these two leaders and replace the value after $B$ by $\max(|x|,1/4)$, an upper bound even for arbitrarily many further weak votes. This is even convex, and its ballot transforms are even convex as well. The extra value starting before $B$ at magnitude $v\ge1/2$ becomes
\[
 E(v)=2r^2+r(1/4-r),\quad r=(1-v)_+/2 .
\]
Indeed reversal has probability $r$, and confirmation forces weak copying. As in [regions.md](regions.md), $vE(v)$ decreases for $v\ge1/2$ because the continuation value is convex and equals $v$ at $v\ge1$. Thus an upper bound on $m$ times the score minus $m^2/2$ is
\[
 F(g)=g^2/2+\sum_{\pm} v_\pm E(v_\pm),\quad v_\pm=(5/4\pm g)/2.
\]
We used monotonicity in input magnitude to replace that input by $g$ and then decreased $m$ to $5/4$ in the excess. The function $F$ is convex in input $g$ because the terminal function and both zero-scale leader strengths are fixed. Since $F(0)=105/1024$ and $F(1/4)=132/1024$,
\[
 F(g)\le(105+108g)/1024<J(g).
\]
The last gap decreases on $[0,1/4]$ and equals $9/12800$ at the right endpoint. This proves strict exclusion without any finite calculation beyond the displayed arithmetic.

