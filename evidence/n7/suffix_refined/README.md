# A sharp scale test for the weakest-first suffix

Write the remaining abilities as $ca<cb<c$, with $0<a<b<1$. Compare $E=(c,cb,ca)$ against $A=(ca,c,cb)$. Assume $q=(b-a)/(1-a)\ge1/2$, and set $w=2q-1$. On a tied history of absolute posterior bias $cr<ca$, put $Y=(r/a)^2$.

**Theorem.** $E$ strictly beats $A$ on this conditional input for every $0<c<1$ exactly when
$$
 X=a^3(5Y-1)+a^2[11+4a+(6a-5)Y]w
 +a(1-a)(3+4a+aY)w^2+(1-a)^2w^3\ge0 .
$$
This sharpness concerns a conditional comparison. It does not require a prefix realizing the input at every scale.

**Proof.** $X$ increases with $w$ and is nonnegative if $5Y\ge1$, $w\ge1/15$ or $b>a+1/2$ (then $w>a/(1-a)$). The [spacing theorem](../suffix_all/README.md) handles $w\ge1/15$ and its Short test handles $b>a+1/2$.

Otherwise use the [Full numerator](../suffix_all/README.md) divided by $1-a$, denoted $N(t)$ at $t=c^2$. Its sign is exact even at $q=1/2$. Indeed $b\ge(1+a)/2$ covers both posteriors after the unit voter and every dissent magnitude after that voter is at most $1/2$. In $E$ the smallest input to $b$ is at least $d=(1-a)/2$. Its dissent leaves at most $a$ since $a[2-td(b+d)]-b+d\ge a^2(1+a)/4$.

Expansion gives $N(0)=2^{18}X$. Thus $X<0$ reverses the comparison at small scale. The [integer verifier](verify.py) proves the converse.

| $q$ | $Y$ | Strictly positive expression |
|---|---|---|
| $[1/2,8/15)$ | $[0,1/5)$ | $N(t)-(1-t)^2 N(0)$ |
| $[1/2,1)$ | $[1/5,1)$ | $N(t)$ |

The Full polynomial is even in $r/a$. Transform each interval $[l,h)$ by $(l+hz)/(1+z)$, using $[0,1)$ for $a,t$. Clear positive denominators to degrees $(40,5,18,18)$ in $(a,q,Y,t)$. All 88,806 coefficients per row are nonnegative, including a positive monomial in $a,t$ alone after transformation. The lower row covers $Y=1/5$. Run `sh n7/suffix_refined/run.sh` for the certificates and 324 independent likelihood checks.

**Consequence.** If $q\ge1/2$ and the first voter of $A$ is informative somewhere, optimality of $A$ requires some tied input with $X<0$ by [dominance elsewhere](../suffix/README.md). Thus $5r^2<a^2$. The [opening bound](opening.md) translates this into a restriction involving only the first and fourth abilities, the strongest ability and the remaining triple.
