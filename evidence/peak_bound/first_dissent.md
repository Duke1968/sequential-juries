# A first-dissent comparison for arbitrary odd juries

Use the [model](model.md) with $n=2k+1$, $k\ge1$, keeping abilities in their original units. Work in units $2\rho-1$. A public posterior mean $x$ is the probability of state $+$ minus that of $-$. The terminal payoff is $|x|$, since the decisive vote agrees with the updated posterior. Even if voting is hypothetically continued, the posterior is a martingale. Thus ignoring a stop and taking the final absolute mean gives an upper bound in expectation. On any prefix through position $k+1$ no earlier stop intervenes.

## Ballots without stopping

Let $T_h$ average a function at the updated posterior for ability $h$. When $|x|<h$ a ballot $e=\pm1$ has probability $p_e$ and posterior $r_e$, where
$$
D_e=2+x(eh-x),\quad p_e=(h+ex)D_e/(4h),\quad r_e=(x+eh)/D_e.
$$
These follow by integrating the two densities above and below the cut $-x/h$. For $|x|\ge h$ the voter copies and the posterior stays fixed. At equality the exceptional signal is null. On a positive-mass path starting at zero the absolute bias lies strictly below the largest ability observed.

For even convex $f$, $T_hf$ is even convex and nondecreasing in $h$. Approximate $f$ by even piecewise-linear interpolants, each a constant plus nonnegative combinations of $(|x|-c)_+$ with $c\ge0$. On $0\le x<h$, $r_+\ge h/2\ge-r_-$ since the derivative of $r_+$ is $(2-h^2+2hx+x^2)/D_+^2>0$ on $[-h,h]$. The hinge expectation is the maximum of
$$
0,\quad (h+x)^2/(4h)-c p_+,\quad (h^2+x^2)/(2h)-c.
$$
All are convex in $x$ since $(p_+)_{xx}=-3x/(2h)$. At zero the right derivative is nonnegative. At $h$ the active one-branch expression for $0<c<h$ has left derivative $1-c(p_+)_x\le1$. For $c=0$ it joins with slope one, and for $c\ge h$ the inner piece vanishes. This proves convexity including the copy region. All three expressions are nondecreasing in $h$ since $(p_+)_h=x(h^2+x^2-2)/(4h^2)\le0$. They join the copy value continuously. Composition now proves the claim for any fixed list without stopping.

## Splitting at the first dissent

Write any late order as $P,A,M,T$ with $M$ strongest, $|P|=d\ge1$, $|A|=k$, $|T|=k-d$. Condition after $P$ and orient $+$ by its last vote. The posterior is positive. On the path of $k$ further positive votes there must be a majority before $M$. Its probability $p$ exceeds $2^{-k}$. Its terminal magnitude is strictly below $b=\max(P,A)$.

Replace the old rule by one that always observes all of $A$, stops on all confirmations, and otherwise observes the entire remaining order. This is a stopping time no earlier than the old one. The submartingale inequality therefore applies before conditioning on any future event.

Let $j$ be the first negative vote in $A$, when one exists. Its posterior magnitude is at most $A_j/2$. The relaxed continuation is bounded by the unstopped score $H_j$ starting from zero with $A_j,\ldots,A_k,M,T$. Indeed its first ballot gives magnitude $A_j/2$ and the remaining value is nondecreasing in magnitude. Consequently
$$
2\rho_{\rm late}-1 < \bar p b+(1-\bar p)\max_j H_j,
\qquad \bar p=\mathbb E p.
$$
All comparison orders below are fixed before voting.

## A finite test

Let $G$ be any achievable lower bound on the best early score. If $G\ge b$ and each $H_j\le G+(G-b)/(2^k-1)$ then the late order loses strictly. This includes the case $T$ is empty, $G\ge b$, and $G$ is the maximum score through $k+1$ observations over early orders. One may append all unused voters to each short list.

One can replace $2^{-k}$ by a larger lower bound on $\bar p$. If $u$ is the magnitude after $P$, then $p>u/b$ since a confirmation with input $v$ has probability times output magnitude $(h+v)^2/(4h)\ge v$ or exactly $v$ on copying. Multiply along the path. In particular $\bar p>a_{\min}/(2b)$ by the submartingale inequality.
