# Stopping and the extra comparison

Use [normalized units](gains.md). Let $v$ be magnitude and $m$ the vote margin of the posterior favorite. At a live node voter $h$ adds $g_h(v)=(h-v)_+^2/(4h)$ to expected score. Confirmation sends $m$ to $1+m$, dissent to $1-m$. After four votes, $m=2$ suppresses ballot six on confirmation by $c$, and $m=-2$ suppresses it on dissent.

**Old order.** Third confirmation forces $w$ to copy. After initial agreement this decides, otherwise $m=2$ after four. Following third dissent, ballot four starts at $m=-1$ after agreement or $1$ after a split. Bound the last three gains directly and by their [unstopped sum](../six_positions/bounds.md) less the missing gain after $m=2$ and confirmation.

**Additional comparison when $c\ge1/2$.** Compare $w,x,y,1,c,d$. Let $Z$ be the magnitude after four. Multiply score by $4c$. The result is
$$
 c^2+\mathbb E Z^2-\mathbb E L +4c\,\mathbb E G_d,\quad
 L=\begin{cases}(Z-c)^2&\text{already decided},\\(Z-c)_+^2&\text{otherwise},\end{cases}
$$
with $G_d$ the live gain. Use [convexity](convexity.md) for the new square. The old square increases over that after $x,y,1$ only on third dissent to magnitude $v$, by at most $(w^2-v^2)_+/4$ conditionally, by the [moment estimate](../moment/README.md). Old third dissent and new fourth dissent both yield $Z\le1/2$ without decision. Hence only confirmations incur losses. Bound $G_d$ by the stated margin rule.
