# At least one of the first three abilities exceeds five eighths

**Theorem.** Let $p=a_6$, $C=a_7/p\ge7/4$. A fixed order with the strongest voter fourth and every earlier ability at most $5p/8$ loses strictly to ADO through vote four. This proof uses 77 rational rectangles.

Normalize by $p$, put $h=a_5/p$, $r=a_4/p$, $t=p^2$, and score by
$$
 W=4C[(\rho-1/2)/p-C/4].
$$
The [one-voter moment](../moment/README.md) has slope at least $\beta=27/40$ for abilities up to one, since $t\le16/49$ and $(3-t+t^2/4)/4>\beta$. Thus ADO through four scores at least
$$
 L(h,r)=(1+\beta h^2+\beta^2r^2)/4.
$$

## Removing scale and ratio

Sort the [last pair](../suffix/README.md) and observe all seven votes without stopping. Conditional on a prefix magnitude $v$, let $G(v,T)$ denote the expected increase in half magnitude from the remaining observations $T$. By [convex continuation](../third/README.md), the unrestricted score increases weakly when any ability increases at fixed $C,t$, or when $t$ decreases to zero at fixed normalized abilities. Use $t=0$ throughout the upper bound.

Immediately before $C$, $v\le35/64$. The conditional unrestricted score is
$$
 v^2+4[k_+G(k_+,T)+k_-G(k_-,T)],\qquad k_\pm=(C\pm v)/2 .
$$
Indeed $P(\pm v,C)=k_\pm/C$. Both $k_\pm\ge1/2$. The function $G$ is convex for nonnegative input and vanishes above one. For $1/2\le a\le b<1$, $G(b,T)\le G(a,T)(1-b)/(1-a)$, so $bG(b,T)\le aG(a,T)$. Reduce $C$ to $7/4$ without decreasing the upper bound.

## Finite verification

Use upper endpoints $H,R$ for $h,r$. Set $s=5/8$, $w=\min(s,R)$.

* If $a_5$ appears in the first three, raise its normalized ability to $\min(s,H)$ and both others to $w$. The final triple is bounded by a permutation of $1,R,R$.
* Otherwise raise the first three to $w,w,w$. The final triple is bounded by a permutation of $1,H,R$.

The unit voter cannot be in the prefix. All three possible positions of the exceptional opening voter are tested. For the final triple, retain each possible first voter and the descending remaining pair.

At zero scale a voter $b>v$ gives children $u=(b+v)/2$, $w'=(b-v)/2$ with probabilities $u/b,w'/b$. Thus
$$
 G(v,bT)=\big[(w')^2+uG(u,T)+w'G(w',T)\big]/b .
$$
Skip copies and use zero for the empty tail. The [verifier](verify.py) starts on the unit square, tightens the endpoints using $r\le h$, and compares the largest upper score to $L$ at the lower endpoints. On failure it bisects the longer side at the midpoint, choosing $h$ on ties. Both halves are closed. An unresolved box raises an error.

Run **python3 n7/small_open/verify.py**. Maximum depth is 20. The least gap in $W$ exceeds $3/10^5$.
