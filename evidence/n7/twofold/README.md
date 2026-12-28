# Six informative voters at a two-to-one gap

**Final reduction.** The [two-candidate theorem](two.md) leaves only $3456210$ and $2456310$ for canonical optima with at most six informative positions. It also gives a test for when every optimum uses all seven positions informatively. The [one-score rule](pool.md) often suffices for the stopped six-voter maximum. The intermediate results below establish the final-pair comparison and truncation bound used in that proof.

**Theorem.** Let $C=a_7/a_6\ge2$. Every [canonical optimum](../opening/README.md) with exactly six informative positions uses the six strongest voters first. The strongest acts fourth and the last three are decreasing. More generally, every optimum with a canonical representative having at most six informative positions has such a representative in
$$
 \{\,xyz6cd0:\ \{x,y,z,c,d\}=\{1,2,3,4,5\},\quad c>d\,\}.
$$
These are 60 orders. Thus if the global optimum exceeds their maximum, every globally optimal order must use information from all seven voters. This conclusion uses the [position theorem](../third/README.md), including the integer computation below $12/5$. The pair comparison below is analytical.

## Two observations after a tied tally

Fix any prefix with the strongest fourth. At a 2–2 history consider the next two voters, with abilities $p x,p$ where $0<x<1$, and put $t=p^2\le1/4$. Write $r$ for the absolute bias in units of $p$. We claim that observing the stronger before the weaker maximizes the expected correctness of the posterior favorite after these two observations. The gain is **strict when $r<x$**.

A tied history requires a 2–1 initial triple. Its absolute bias is at most $3a_6/4$. Indeed after a split the magnitude is at most $a_6/2$ and if the first two agree then the third must dissent. A confirmation by the strongest leaves magnitude at least $a_7/2$. On dissent use the monotonicity of the update in both arguments with the preceding bound. In either case
$$
 r\ \ge\ \frac{5/8}{1-t}.
$$
For dissent the lower bound before division by $p$ is $(5a_6/8)/(1-33a_6^2/32)$. This dependence on scale matters. At $r=5/8,x=.99,t=1/4$ the ascending pair would be better, but this combination is infeasible.

Use the normalized notation $D(v,a)=2+tv(a-v)$, $K(v,a)=(a+v)/D(v,a)$, $P(v,a)=(a+v)D(v,a)/(4a)$ and $g(a,v)=(a-v)_+^2/(4a)$. If $r\ge x$ the weaker copies first and can only add value second. Assume $r<x$. Define
$$
 D_a=(2-tr^2)^2-t^2r^2a^2,\qquad F_a=(a^2-r^2)(1-tr^2)^2/D_a .
$$
The [two-observation formula](../descending/README.md) gives ascending gain $g(1,r)+F_x/4$. When $K(r,1)\le x$ the descending gain is $g(x,r)+F_1/(4x)$. Multiply ascending minus descending by $4x/(1-x)$. Since $D_1\le D_x\le(2-tr^2)^2$, the result satisfies
$$
 x-r^2-\frac{F_1-xF_x}{1-x}
 \le x-r^2-\frac{(1-tr^2)^2}{(2-tr^2)^2}(1+x+x^2-r^2)<0 .
$$
For the last step $(x-r^2)/(1+x+x^2-r^2)$ increases in $x$ through 1. At 1 the cleared margin equals
$$
 3r^2-1-2tr^2(1+r^2)+2t^2r^4
 \ge(3-4t)r^2-1>0 ,
$$
using $(3-4t)/(1-t)^2\ge3$ on $[0,1/4]$.

For $x<K(r,1)$ the weaker voter copies on confirmation. Put $s=K(-r,1)\le1/2$. Descending gain is $g(1,r)+P(-r,1)g(x,s)$. The ratio $F_x/g(x,s)$ increases in $x$ through $K(r,1)$ since $xs\le s\le(1-r)/(2-2t)\le1/4<r^2$ and
$$
 \frac{d}{dx}\log\frac{F_x}{g(x,s)}
 =\frac{2t^2r^2x}{D_x}+\frac{d}{dx}\log\frac{x(x^2-r^2)}{(x-s)^2}
 \ge\frac1x+\frac{2(r^2-xs)}{(x^2-r^2)(x-s)}>0 .
$$
The strict comparison already proved at that endpoint gives the result.

## Consequences for seven voters

Consider an increasing fifth and sixth pair with the fifth voter informative somewhere. If the seventh voter always copies on descendants of tied four-vote histories, the comparison just proved applies there. The seventh vote after the exchange can only add value. On 3–1 histories sorting the pair weakly improves even with the seventh vote, by [unanimous-trailer sorting](../suffix/README.md). On either tally the improvement is strict whenever the fifth voter was informative. At least one such positive-mass history exists, so the original order loses.

In particular a canonical six-informative optimum has a decreasing fifth and sixth pair. In physical units write the order as $x,y,z,b,c,d,a$, so $b=a_7\ge2c$ and $c>d$. The [six-strongest criterion](../sixstrong/trio.md) applies since $K(b/2,c)=b/2\ge d$ with copying, and $c\le b/2< b(6-b^2)/(4+2b^2)$. Thus $a$ is weakest.

With only [four](../opening/README.md) or [five](../five/README.md) informative positions the strongest four or five act first, respectively. Putting their copying tails in descending order gives the claimed 60-order set in either case. For five positions the [finer theorem](../topfive/README.md) leaves just two possibilities for the informative block.

[Exact diagnostics](check.py) include points on both sides of the copying boundary, equality, and the infeasible comparison showing why a scale constraint is necessary.

## Stronger comparison for suboptimal competitors

In fact the 60-order maximum weakly dominates **every** order with at most six informative positions, including suboptimal ones. To see this let $M$ be the largest stopped value through six observations among all six-element sublists of the seven voters, stopping at four votes and choosing the posterior favorite. Deleting an always-copying voter preserves the other posteriors up to the old stopping point and can only add observations. Equivalently delete all original copiers together, preserving all original gains, then pad the informative list to length six. This bounds every such competitor by $M$.

If a list attaining $M$ has a copier, deleting that voter leaves a five-observation list attaining at least $M$. The [insertion theorem](../five/README.md) bounds that value by the best five-observation value on the strongest five. By the [five-vote theorem](../topfive/README.md), either maximizing block can be extended by rank 1 with no loss. Thus $M$ is attained on the six strongest.

Otherwise fix a maximizer of $M$ with all six informative. Its omitted voter $a$ is weaker than the sixth voter $d$, since replacing an informative last voter by a stronger one increases the last gain strictly somewhere. In particular the strongest is present. Apply the [one-weak-voter theorem](../single/README.md) to this fixed set of six with an auxiliary sufficiently small seventh. This forces the strongest fourth in every six-observation maximizer for this set. The pair argument above then forces $c>d$. It uses only the two-observation comparison on ties and the strict two-confirmation bias-mass comparison on 3–1 histories, without needing a seventh vote.

Now $a<d<c<b$, where $b$ is the strongest. If the third voter were weaker than $a$, the [third-position proof](../sixstrong/README.md) would improve the value through six by deleting that voter or interchanging it with $a$. If the second or first were weaker, the [middle-triple proof](../sixstrong/trio.md) would do the same since $b\ge2c$. In these proofs the comparisons are all through vote six for replacement or vote five for deletion. The hypothesis on a copying seventh is used only to identify the original full value with the truncated value, which holds here by definition. A deletion can be padded to six without loss. This contradicts maximality of $M$. Therefore $a$ is weakest, and extending the maximizing list by $a$ gives one of the 60 orders, with value at least $M$.

In both cases $M=B_4$, the largest stopped six-voter value on the six strongest. The equality concerns stopped values. The full seventh vote may strictly raise reliability.

## Limits of the reduction

**Exact counterexample to sorting the whole opening triple.** Take
$$
 a_1=10^{-20},\qquad(a_2,\ldots,a_7)=(1,13,14,750,3516,7036)/116119 .
$$
Then $C>2$, both orders below belong to the 60, and
$$
 685\cdot10^{-12}<\rho(1326540)-\rho(1236540)<686\cdot10^{-12}.
$$
The [check](check.py) uses two independent calculations of the probabilities. All six completions of $3456$ are globally optimal here. Thus the loss from sorting defeats one proposed exchange, without giving an additional necessary order.

The [small opening lemma](pool.md#small-opening-lemma) excludes both displayed lists by changing the opening set. For a sufficiently weak seventh voter the [two-candidate theorem](two.md) determines the maximum over all 5,040 orders. For general abilities the same two completions still dominate every competitor with at most six informative positions. A competitor using all seven informatively requires separate comparison.
