# Prepending the sixth voter

Compare $(d,x,y,1,w,c)$ with $(x,y,1,w,c,d)$ in [the theorem's units](README.md). Ignore the rival's final gain. Use $4w/d^2$ times the score difference throughout. Apply either of the following lower bounds for the improvement through $w$ and subtract [the old tail bound](tail.md).

**Moment bound.** Let $m_j=(12-4tj^2+t^2j^4)/16$. If the incoming magnitude is $v$, the score after $w$ is
$$
 (w^2+v^2-Z)/w,\qquad Z=(v-w)_+^2.
$$
If a decision has already occurred, take $Z=(v-w)^2$ instead. Omitting $Z$ for the incumbent gives an upper bound. [Two-step convexity](../six_thirdw/convexity.md) shows that prepending $d$ increases the second moment after $x,y,1$ by at least $m_1m_y m_x d^2/4$. Thus use
$$
 m_1m_y m_x -4\mathbb E_{\rm new}Z/d^2.
$$
Dissent by the strongest never contributes to $Z$ since the output is at most $1/2$. On confirmation apply the decision formula only after three unanimous ballots.

**Tangent bound.** Write $F(v)$ for the unstopped score after $y,1,w$ from magnitude $v$. It is [convex](../opening/README.md). After $d,x$, the mean magnitude is $x/2+d^2/(8x)$. Jensen and the tangent at $x/2$ yield an improvement of at least $w F'(x/2)/(2x)$ before stopping. Only four identical first votes suppress $w$, at a cost of $4\Pr(\text{unanimity})(w-v_*)_+^2/d^2$, where $v_*$ is the corresponding magnitude.

See [the derivative estimate](tail.md) for the implementation.
