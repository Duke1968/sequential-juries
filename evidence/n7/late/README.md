# Excluding the last three positions at a two-to-one gap

**Theorem.** If $c=a_7\ge2p$ with $p=a_6$, every order placing $c$ fifth, sixth or seventh is strictly worse than ADO $3456210$. This excludes 2,160 permutations. The proof does not require the suffix after $c$ to copy.

Use physical units, $q=a_5$, $r=a_4$, $y=q^2/p^2$ and $z=r^2/p^2$. For each order compare
$$
 W=4c(\rho-1/2-c/4).
$$
We use the [one-voter formulas](../regimes/separated.md) and the fact that the decisive vote names the posterior favorite. Each vote before a majority therefore adds the conditional gain $g(b,u)=(b-u)_+^2/(4b)$, with $u$ the incoming magnitude of the public bias.

## The moment budget

For a voter of ability $b\le p\le1/2$ set $B=b^2$ and let $t$ be the squared incoming bias. Always $t\le p^2$ before $c$. For $t\le B$ the expected new squared bias is
$$
 h_B(t)=t+(B-t)\frac{(1-t)^2}{4(1-t)-t(B-t)}.
$$
For $t>B$ it is $t$. The fraction lies in $[(1-t)/4,1/4]$. Hence on the informative branch
$$
 h_B(t)\ge B/4+\beta t,\qquad \beta=11/16 .
$$
ADO always reaches $c$ with a bias of magnitude below $c$. Using its first three votes $r,q,p$ and discarding later gains after $c$ gives
$$
 W_{\rm ADO}\ \ge\ L=p^2(1+\beta y+\beta^2 z)/4 .
$$

Consider $m$ voters before $c$. Stop on a majority, freezing the posterior if necessary, and let $T$ be the resulting squared bias. Since $(B-t)_+\le B(1-t/p^2)$,
$$
 \mathbb E T\le p^2\left[1-\prod_{i=1}^m(1-b_i^2/(4p^2))\right].
$$
Indeed the conditional expectation of $1-t/p^2$ after each step is at least its previous value times the corresponding factor. This remains true for frozen histories. Therefore, for $m=4$ or $6$,
$$
 \frac{\mathbb E T-L}{p^2}
 \le \frac34[1-(1-y/4)(1-z/4)^{m-2}]
      -\frac{\beta y+\beta^2 z}{4}
 \le D_m=\frac34[1-(3/4)^{m-1}]-\frac{\beta+\beta^2}{4}.
$$
For the second inequality first increase $z$ to $y$, then $y$ to one. The derivatives on the two segments are bounded below respectively by
$$
 [3(m-2)(3/4)^{m-2}/4-\beta^2]/4,\qquad
 [3(m-1)(3/4)^{m-2}/4-\beta-\beta^2]/4 ,
$$
both positive. In particular $D_4<37/256$ and $D_6<3/8$. The $D_6$ bound also applies to $m=5$ by adding a factor at most one.

## What can be gained after the strongest voter

Write $E$ for a majority before voter $c$. Using the conditional correctness advantage $c/4+T/(4c)$ upon observing $c$, we get the identity
$$
 W=\mathbb E T-\mathbb E[\mathbf1_E(c-\sqrt T)^2]+R ,
$$
where $R$ is $4c$ times the expected gains from votes after $c$. Indeed an early decision instead has advantage $\sqrt T/2$.

Suppose $c$ acts at incoming magnitude $u\le p$. Confirmation leaves magnitude at least $c/2\ge p$. Dissent has probability at most $(c-u)/(2c)$ and leaves magnitude $k\ge(c-u)/2$. Put $s=(c-u)/(2p)\ge1/2$. For $s\ge1$ no subsequent voter adds value. For $s<1$ and one remaining vote the conditional contribution to $R$ is at most $p^2s(1-s)^2\le p^2/8$.

With two votes left order them as $b\ge w$ by the [last-pair lemma](../suffix/README.md). Conditional on a live history, the gain beyond $k/2$ is at most
$$
 (b-k)_+(3-k/b)^2/32 .
$$
If $k\ge b$ both copy. Otherwise orient the bias $j=\pm k$ toward the 3–2 leader. The gain equals
$$
 \frac{(b-k)^2}{4b}+
 \frac{(b-j)(wD-b+j)_+^2}{16bwD},
 \qquad D=2-j(b+j).
$$
Only a vote against the leader leaves the last voter a say. Increasing $w$ to $b$ increases the second term. At $j=k$ increase $D$ to two to bound that term by $(b-k)(b+k)^2/(32b^2)$. At $j=-k$ use $D\ge2$ in the denominator and $bD-b-k=(b-k)(1+kb)$ in the numerator. This gives the same upper bound since $(b-k)(1+kb)^2\le b+k$. Adding the two terms proves the claim.

The bound increases in $b$ and decreases in $k<b$. Thus at two remaining votes the conditional contribution to $R$, given the history just before $c$, is at most
$$
 4c\,\frac{c-u}{2c}\,\frac{p(1-s)(3-s)^2}{32}
 =p^2s(1-s)(3-s)^2/8\le25p^2/128 .
$$

## Sixth and seventh

If the favorite has bias magnitude $vp$ with $0\le v\le1$, the next weak voter confirms it with probability at least $(1+v)/2$ and on confirmation leaves magnitude at most $p(1+v)/2$. Both assertions hold on copying. Put $f(v)=(1+v)(3/2-v/2)^2$. Then $f(v)\ge2$ on $[0,1]$, by its endpoint values and its single interior maximum.

After three unanimous votes, confirmation on vote four alone contributes at least $p^2 f(v)/2\ge p^2$ to the conditional early loss. After an opening split, vote three leaves a 2–1 leader favored by the posterior. Two confirmations suffice to decide before vote six. The first has probability at least $1/2$ and the second then contributes conditional expected loss at least $p^2$. The probability of three unanimous votes is at least half the probability of opening agreement. Summing these disjoint cases yields
$$
 \mathbb E[\mathbf1_E(c-\sqrt T)^2]\ge p^2/2 .
$$
Since $D_6+1/8<1/2$, we obtain $W<L$.

## Fifth

Write $v_i$ for the magnitude divided by $p$ on the unanimous history of length $i$. Unanimity through vote four has probability at least $1/8$. Its contribution to the loss is at least
$$
 p^2(1+v_2) f(v_3)/8 .
$$
When $v_2\le3/10$, we have $v_3\le13/20$ and $f(v_3)\ge9/4$ by the endpoint values. For $v_2\ge3/10$ use $f(v_3)\ge2$.

If $v_2\ge3/20$, the loss divided by $p^2$ is therefore at least $(23/20)(9/32)$. This exceeds
$$
 D_4+(7/8)(25/128)
$$
by direct substitution. Thus $W<L$.

If $v_2<3/20$, the magnitude after two votes is everywhere at most $p v_2$, since a disagreement leaves no greater magnitude than an agreement. The next two votes add at most $(p^2+q^2)/4$ to the expected squared bias. Accordingly
$$
 (\mathbb E T-L+R)/p^2
 \le (3/20)^2+(1-\beta)/4+(7/8)(25/128)<9/32 .
$$
The loss is at least $9p^2/32$. This finishes the proof.
