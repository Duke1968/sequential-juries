# Sorting the suffix when its middle voter is relatively weak

**Theorem.** In units of $p=a_6$, put $C=a_7/p\in[2,5/2]$, $t=p^2$ and
$$
 0<a<b<x<c<y<1,\qquad b/c\le17/20.
$$
For the prefix $x,y,1,C$, completion $cba$ weakly dominates $bca$. The comparison is strict if $b$ is informative on any tied history after vote four. The proof uses three finite integer certificates.

## 1. Relevant histories

With signed prior $v$ toward an informative ballot of ability $w$, use
$$
 D(v,w)=2+tv(w-v),\quad P(v,w)=(w+v)D(v,w)/(4w),\quad K(v,w)=(w+v)/D(v,w).
$$
At $|v|\ge w$ copy. Use the [orientation after four votes](../thirdlast/README.md). Only dissent by $C$ can permit further gains. Up to reflection let
$$
 v=K(x/2,y),\quad m=K(-x/2,y),\quad u=K(v,1),\quad s=K(m,1).
$$
The histories $+++-$, $+--+$ and $+-+-$ leave magnitudes
$$
 h_0=K(-u,C),\qquad r_0=K(-s,C),\qquad R_0=K(-K(-m,1),C).
$$
The first has the trailer favored at 3–1. The others have a tied tally with $r_0\le R_0$. Their probability ratios to the first are $q,q'$ respectively, where
$$
 q=\frac{P(-x/2,y)P(m,1)P(-s,C)}{P(x/2,y)P(v,1)P(-u,C)},\qquad q'\le q
$$
by the [mass comparison](../thirdlast/README.md). Other 3–1 histories favor descending order by [suffix dominance](../suffix/README.md). The same proof gives the result if $r_0\ge b$.

Assume $r_0<b$. Then $5/8\le r_0<\min(x,.85y)$, using $s\le3/4$. The first certificate gives
$$
 r_0(1-3t/4)\ge .655,\quad r_0-h_0\ge.03,\quad
 R_0\ge y(.81+t/5),\quad q\le.48. \tag{1}
$$

## 2. Lower bound after unanimity

Change units to the largest remaining ability $c$, so the suffix abilities become $1,B=b/c,A=a/c$. Put $h=h_0/c$, $r=r_0/c$, $R=R_0/c$ and use $\theta=tc^2$ in place of $t$ in $D,P,K$. By (1)
$$
 9/16\le h\le r-.03,\quad .655/(1-3\theta/4)\le r<B\le.85,
 \qquad R\ge .81+\theta/5.
$$
Let $g(w,v)=(w-v)_+^2/(4w)$ be normalized gain. After unanimity and dissent by $C$, only further confirmations can keep the vote live. Retain just the first gain for $1BA$ and all three for $B1A$. The conditional benefit of descending order is at least
$$
 g(1,h)-g(B,h)-P(h,B)g(1,K(h,B))-g(B,z),\qquad
 z=K(K(9/16,B),1).
$$
Indeed the final gain for the rival is at most $g(B,z)$ by monotonicity, even ignoring its probability factor.

Write $d=B-h$, $j=1-B$, $L=(1+\theta B^2)/2$. Since
$$
 1-K(h,B)=j+d(1+\theta hB)/D(h,B)\le j+Ld,
 \quad P(h,B)\le1-d(1-\theta B^2)/(2B),
$$
the first three terms together are at least
$$
 H(d)=\frac d4\left[2j(1-L)-d(j/B+L^2)+\frac{1-\theta B^2}{2B}(j+Ld)^2\right].
$$
This cubic is concave on $[0,B-9/16]$. Indeed the quadratic coefficient of $4H$ is at most $-L^2$, the cubic coefficient at most $L^2/(2B)$, and $d<B/2$. Consequently the total conditional benefit is at least
$$
 U=\min(H(B-r+.03),H(B-9/16))-g(B,z).
$$

## 3. Combining the two ties

At a tie of magnitude $w<B$ the gain of suffix $ijA$, where $\{i,j\}=\{1,B\}$, is
$$
 G_{ij}(w)=g(i,w)+\sum_{v=\pm w} P(v,i)
 \big[g(j,l)+\mathbf1_{l<j} P(-l,j)g(A,K(-l,j))\big],\qquad l=K(v,i).
$$
The first ballot favors the new leader, so only dissent on the next ballot permits $A$ to act. Define $T(w)=G_{1B}(w)-G_{B1}(w)$. For $w\ge B$ take zero as a lower bound on the benefit by [copying dominance](../suffix/README.md).

The second and third certificates give respectively
$$
 U>.48\big[(-T(r))_++ .0003\big],\qquad
 T(R)\ge-.0003\quad(R<B).
$$
Thus the probability-weighted benefit is strictly positive by (1). No conditional ordering is selected after observing votes.

## 4. Reproduction

Run [the verifier](run.sh). The [source](verify.cpp) uses signed integer arithmetic at scale $2^{24}$ with outward rounding and overflow traps.

* Part 0 uses $(x,y,C,t)\in[5/8,1]^2\times[2,5/2]\times[0,1/4]$, clipped by $x\le y$, $tC^2\le1$. Skip cases where $r_0\ge\min(x,.85y)$. Check (1), cross-multiplying probabilities. This uses 4,587 accepted boxes.
* Parts 1 and 2 use $(B,w,\theta,A)\in[.655,.85]^2\times[0,1/4]\times[0,.85]$, $A,w\le B$. Impose the corresponding lower bound for $w=r,R$ in §2. Treat $w=B$ by continuity. They use 11,201 and 3,436 accepted boxes respectively.
* Use the [monotone posterior enclosures](../dmove/README.md#3-reproducing-the-certificate). At a possible crossing $l=j$ use the active expression on the clipped interval $l\le j$, which includes its zero value at the crossing. Evaluate $g$ by increasing ability and decreasing magnitude, extending by zero for zero ability. Bisect closed halves on the widest weighted coordinate, using $(4,4,2,5)$ for part 0 and $(7,10,1,2)$ otherwise.
