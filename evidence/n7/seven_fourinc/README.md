# Strongest fourth, three weak final voters

**Theorem.** Let all seven positions in an optimal order be informative on some live histories. Write the order as $(x,y,z,1,c,d,e)$ in units of $M=a_7$. Then $x<y$ under any of these conditions.

* $\max(c,d,e)\le1/2$.
* $x\ge3/4$ and $\max(c,d,e)\le5/8$.
* $x\ge7/8$, $z\ge3/4$ and $e<c<d$ (separate certificate).

**Proof.** Suppose $x>y$. The [earlier rank theorem](../positions/threshold.md) settles $a_7/a_6\ge13/8$. Otherwise $\max(x,z)>8/13$. Put $t=M^2$, $r=y/x$. Informativeness gives $r>1/2$ and
$$
 z>x\,\frac{r-1/2}{2-tx^2(r+1/2)/2},
$$
the split magnitude after vote two. The [last-pair comparison](../suffix/README.md) gives $d>e$. If $c<e<d$, [spacing](../suffix_all/README.md) requires $15e<7c+8d$.

After two votes the magnitude is at most $3x/4$. After three it is at most $1/2+3x/8$, including copying. Even dissent by the strongest leaves magnitude at least $1/4-3x/16$. Hence $\max(c,d)>1/4-3x/16$ or every remaining voter copies.

The [exchange](exchange.md) improves the opening, or a [direct rival](direct.md) wins. The [integer traversal](coverage.md) certifies their disjunction, including the half-ability boundary. All comparisons are strict. No conclusion about an arbitrary interleaving of inactive voters is needed.

**Scope.** The opening exchange alone can fail. In chronological order $(100,97,80000,100000,69909,10000,5000)/10^6$, reversing the first pair strictly decreases correctness. Both lists use seven informative ballots. ADO beats both. This [exact example](check.py) extends the [six-vote obstruction](../six_fourinc/README.md).
