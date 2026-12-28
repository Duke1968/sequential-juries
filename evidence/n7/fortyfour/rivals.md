# Two comparisons for 2456130

Write $M=a_7$ and $(a,b,x,c,y,H)=(a_1,\ldots,a_6)/M$, where $c\le1/2<y$ and $H>8/13$. In the [44-order table](README.md) the only outsider beginning $i456$ is $2456130$. To beat the family it must satisfy
$$
 b>r_0=K(-K(K(-x/2,y),H),1),\qquad b/c>69/100
$$
using $K(v,z)=(v+z)/(2+M^2v(z-v))$.

**Proof.** For $b\le r_0$, [sorting](../suffix/README.md) weakly improves the order. Otherwise $b/c>1/4$ since $r_0\ge1/8$ and $c\le1/2$. Apply the [weighted sorting inequality](../r4first/sorting.md) if $b/c\le69/100$. Its distance test only needs $x\le1/2$ and $x/c\ge1/8$, automatic since $x>b$. The remaining tests involve the sorted suffix, the three history magnitudes and their relative masses. None uses $x<b$.

The [exact checks](rivals.py) show why the two comparisons need different domains. Each row has $b>r_0$, seven informative votes in $2456130$ and $B_7>B_6$.

| Abilities | Orders beaten by $2456130$ | Unique optimum |
|---|---|---|
| $(290,291,400,402,626,627,1000)/100000$ | $3456120$ | $2456310$ |
| $(3190,3192,3984,3990,6154,6155,10000)/1000000$ | $3456120$ even at $b/c=4/5$ | $2456310$ |
| $(2667,2735,2798,2801,7244,7247,10000)/23000$ | $2456310,3456210$ | $3456120$ |
