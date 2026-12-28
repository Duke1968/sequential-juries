# Which high voter should be strengthened?

In the [winning type order](placement.md), let $g_j$ be the derivative of the stopped auxiliary score when changing just the unit voter at absolute position $Q+j$. All inputs to unit ballots have magnitude strictly below one. For fixed finite $k$ this remains true locally. The expected terminal payoff at $Z$ is continuously differentiable even at clipping. Thus these derivatives exist.

## 1. Remote positions

Every conditional continuation from a unit-vote node has values in $[|x|,1]$ and is 1-Lipschitz in the signed posterior $x\in[-1,1]$. This holds at stopping and at $Z$. For a unit step the probability derivative contributes at most half the difference between two values in $[0,1]$, and each child argument has derivative $1/2$.

If at least $r$ further unit votes are compulsory, the value is in $[1-\lambda^r,1]$ because $\mathbb E(1-X_r^2)\le\lambda^r$, with $\lambda=3/4$. The Lipschitz constant is at most $2\lambda^r$ by induction, using the child oscillation bound $\lambda^{r-1}$ and the preceding recursion. For the current voter's ability derivative, the positive probability has derivative $-x/2$ at ability one, and the two child derivatives are $\pm1/2$. Thus
$$
|g_j|\le(3/2)\lambda^{-j}\quad(j\le0).
$$
In particular $j<-40$ gives $|g_j|<10^{-4}$. Without compulsory votes the same reasoning bounds any local ability derivative by one.

## 2. A reference process

Run infinitely many unit voters starting at zero. Their signed posterior $X_i$ is a bounded martingale with $\mathbb E(1-X_i^2)=\lambda^i$. Its limit is a sign $S=\pm1$, and only finitely many ballots oppose $S$ almost surely. Indeed
$$
\Pr(e_i\ne S)=\mathbb E(1-|X_i|)/2\le\lambda^i/2
$$
by conditioning on the first $i$ votes. Write $p_m$ for the probability of exactly $m$ such minority ballots and $D_a=\sum_{m\ge a}p_m$. The probability of any minority ballot from time $t$ onward is at most $2\lambda^t$. These inequalities hold from any initial posterior. From zero, $S$ is fair and independent of the minority count by reflection.

## 3. Continuations near a settled sign

Orient the settled sign as positive. Let $V_{a,r}(x)$ be the score with $a$ further positive votes needed, $r$ ordinary unit voters left, and $Z$ at the end. Assume the negative quota cannot be reached before exhaustion. Set $V_{0,r}=|x|$. For $a\ge1$,
$$
|V_{a,r}(0)-(1-D_a)|\le\lambda^r.
$$
To see this, first continue the reference process until the $a$th positive vote, using $S$ at infinity if that vote never occurs. Its score is the expected product of the decision and $S$, by the posterior martingale. The error event is $S=-1$ with at least $a$ positive votes, of probability $D_a/2$. Replacing this continuation by $Z$ after $r$ unit ballots costs at most $\mathbb E(1-|X_r|)$, since either remaining score lies in $[|X_r|,1]$ on surviving histories.

Put $d_0=1$ and $d_a=(d_{a-1}+D_a)/2$. For $0<x<1$ and $r\ge a$,
$$
|V'_{a,r}(x)-d_a|\le3(1-x)+\lambda^{r-a}.
$$
For $a=0$ this is immediate. Write $y=1-x$, $p=(1+x)/2$, $A=V_{a-1,r-1}(p)$ and $B=V_{a,r-1}(-y/2)$. Primes on children denote derivatives in their own arguments. Then
$$
V'=(A-B)/2+[p A'+(1-p)B']/2.
$$
Here $|A-1|\le y/2$ and $|B-(1-D_a)|\le y/2+\lambda^{r-1}$. The child derivative term differs from $d_{a-1}/2$ by at most $(3y/2+\lambda^{r-a})/2+y/2$. Together these prove the induction.

With $a\ge1$ and $r$ unit voters **after** the voter being strengthened, the local ability derivative is
$$
-x(A-B)/2+[pA'-(1-p)B']/2
$$
using children with $r$ in place of $r-1$. The same estimates, with an extra $y/2$ for $x$, bound its distance from $(d_{a-1}-D_a)/2$ by $3(1-x)+\lambda^{r-a}$ for $r\ge a$. For a negative input this error bound follows directly from the absolute bounds. Unfolding the recursion gives
$$
d_{a-1}-D_a=\sum_{i=0}^{a-1}p_i 2^{-(a-1-i)}.
$$

## 4. Uniform approximation in the finite jury

For $-40\le j\le1$ there are $N=k+j-3$ preceding unit ballots and $r=76+2-j$ following. Generate the preceding votes even on stopped histories. Couple their infinite extension to the reference process from zero using common uniforms. While signs match the difference in means halves each step, so the probability of any mismatch is at most $\epsilon$.

In the reference process let $m$ count all minority votes and $b$ count opening votes against the reference sign. The independent reference stream starts from zero. Hence $b$ and $m$ are independent. Reflection and the three opening probabilities give
$$
(\beta_0,\beta_1,\beta_2,\beta_3)=
(657,1391,1391,657)/4096,\qquad
\beta_0=\tfrac12\cdot\tfrac9{16}\cdot\tfrac{73}{128}.
$$
Exclude a coupling failure, $m\ge38$, or any reference minority ballot after time $N$. The total excluded probability is at most $\epsilon+2\lambda^{38}+2\lambda^{N+1}$. Otherwise the remaining quota toward $S$ is
$$
a=1+m+b-j\le81.
$$
If $a\le0$ the position was never reached. Otherwise the opposite quota exceeds $r+2$ and $r-a=77-m-b\ge37$. Orient the incoming posterior toward $S$ solely to evaluate the derivative at that node. Future votes in the derivative calculation retain their unconditional transition probabilities.

For the actual infinite extension with eventual sign $S'$ and incoming mean $X_N'$ we have $\mathbb E(1-S'X_N')\le\lambda^N$. On the good event $S=S'$. Therefore, defining $u_s=0$ for $s<0$ and $u_s=\sum_{i=0}^s p_i 2^{-(s-i)}$ otherwise,
$$
\left|2g_j-\mathbb E u_{m+b-j}\right|
\le 6\lambda^N+2\lambda^{37}
+4(\epsilon+2\lambda^{38}+2\lambda^{N+1})<2^{-12}.
$$
Earlier histories are unaffected by changing this voter, so averaging the local derivative is exact.

[Next, compare the minority-count expressions.](minority.md)
