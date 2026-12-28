# Moving ballot six to position three

**Theorem.** Work in the [six-vote problem](../six_positions/README.md) at quota four. Measure abilities in units of $M=a_7$, with $t=M^2$. Consider
$$
 (x,y,z,1,c,d),\qquad x<y,\quad c>d,\quad z\ge K(x/2,y).
$$
Every optimum of this form has $z>d$. In particular, an increasing triple must end above the final voter.

If $z<d$ and $z\ge3/8$, exchange $z,d$. At smaller $z$ use the direct comparison in §3. The proof uses outward integer interval arithmetic.

## 1. Conditional comparison

Use score twice expected normalized posterior magnitude. The [update formulas](../six_last/README.md#1-values-after-four-votes) give $D(v,h)=2+tv(h-v)$, $K(v,h)=(h+v)/D(v,h)$ and $P(v,h)=(h+v)D(v,h)/(4h)$. The expected score gain of one vote at input magnitude $u$ is $g(h,u)=(h-u)_+^2/h$.

After two ballots the margin toward the posterior favorite is $m_2=2$ on agreement and $0$ on a split. Either input magnitude $u$ is at most $\min(z,3/4)$. Write $\delta=d-z$ and put dots over quantities to denote their change divided by $\delta$, with primes for new values.

**Conditional claim.** The score secant exceeds $1/24$ on agreement and $-1/24$ on a split whenever $3/8\le z<d<c<1$. Agreement has probability at least $1/2$, so the unconditional improvement is strict.

Through ballot four the score is one plus the second moment after three. Its secant and the branch masses can use the [five-observation calculation](../five_last/last.md). Specifically, with $L=1-tu^2$ and $D_h^*=4L-t^2u^2(h^2-u^2)$, start the bound at
$$
 4L^3(z+d)/(D_z^*D_d^*).
$$

For signs $i,j=\pm1$ meaning confirmation or dissent, set $v=iu$, $A=P(v,z)$, $r=K(v,z)$, $V=jr$, $B=P(V,1)$, $a=K(V,1)$. Primes replace $z$ by $d$. By subtraction
$$
 \dot A=-\frac{v(2-t(v^2+zd))}{4zd},\quad
 \dot r=\frac{2L}{D(v,z)D(v,d)},\quad
 \dot B=\frac{2+t(1-V^2-VV'-V'^2)}4 j\dot r,\quad
 \dot a=\frac{1-at(1-V-V')}{D(V',1)}j\dot r .
$$
Write $m=1+j(1+i m_2)$. Skip $m=4$. If $a\ge c$ the old continuation is zero, so a zero lower bound suffices. Otherwise, for continuation $T$ add
$$
 (\dot A B+A'\dot B)T+A'B'\dot T.
$$
Where the denominator stays positive use also the direct difference $(A'B'T'-ABT)/\delta$.

## 2. The last two votes

At ballot five let $p=P(\min(a,c),c)$, $b_+=K(\min(a,c),c)+(a-c)_+$, $b_-=K(-\min(a,c),c)$. Then
$$
 T=g(c,a)+p\,\mathbf 1_{m\ne2}g(d,b_+)+(1-p)\,\mathbf1_{m\ne-2}g(d,b_-).
$$
Apply the same expression at $a'$ with last ability $z$. The secant of the first gain is $-2\dot a$ times a value between the endpoint fractions $(1-a/c)_+$ and $(1-a'/c)_+$.

For the other terms use the product rule with old gain and new probability. Set $r_0=\min(a,c)$, $r_1=\min(a',c)$. Take $\dot r_0=\dot a$ if both are active, otherwise enclose it between zero and $\dot a$. As in the [clipped formulas](../six_sec_order/interval.md#last-branches),
$$
 \dot p=\dot r_0[2+t(c^2-r_0^2-r_0r_1-r_1^2)]/(4c),\qquad
 \dot b_i=i\dot r_0\frac{1-t\bar K(c-i(r_0+r_1))}{\bar D}
 +\mathbf1_{i=1}(\dot a-\dot r_0).
$$
Bars average the two clipped evaluations at $ir_0,ir_1$ before adding the excess.

For $b=b_i$, put $l=(1-b/d)_+$, $r=(1-b'/z)_+$. The secant of $g(d,b)$ has two lower bounds.

* Along the segment joining the inputs the fraction stays between $l,r$. Minimize $v^2-2(1+\dot b)v$ on this interval, using the upper bound on $\dot b$.
* Use $(l+r)\min(0,-1-\dot b)+lr$. Indeed $g(d,b)=(d-b)_+^2/d$, so the exact secant is $(l+r)$ times the secant of $(d-b)_+$ plus $lr$.

Take the larger lower bound, including direct subtraction where possible. These inequalities include copying thresholds.

## 3. Coverage

For $z<3/8$ use the [direct comparison](small.cpp). The [separated rules](../single/README.md) already force $z$ second strongest at $C\ge13/8$. Thus $\max(y,c)>8/13$. Enforce $x\le y,\ z\le d\le c$ and $y/2\le K(x/2,y)\le z$. Compare $345621$ through four or six, $245631$ and $(x,y,d,1,c,z)$ using [stopped bounds](../six_positions/bounds.md). Split $(x,y,z,c,d,t)$ in the unit cube restricted by $z\le3/8$ with weights $(3,4,5,4,4,1)$. The run visited 195,410 boxes to depth 28.

The [exchange verifier](verify.cpp) splits $(u,z,d,c,t)$ in the unit cube with $u\le3/4$ and $u\le z\le d\le c$, using weights $(3,4,4,4,1)$. All boxes include their boundaries. At $d=z$ use only the uniform secant bounds. Testing the integer lower endpoint against $\lfloor2^{26}/24\rfloor$ on agreement and its negative on a split ensures the strict inequalities. Both programs use $2^{26}$ as denominator with outward rounding and overflow trapping.

| Third ability | Agreement visits | Split visits |
|---|---:|---:|
| $[3/8,1/2]$ | 32,629 | 5,502,063 |
| $[1/2,3/4]$ | 101,715 | 6,033,819 |
| $[3/4,1]$ | 118,115 | 1,180,235 |

Run `sh n7/six_zd/run.sh`. The [likelihood tests](check.py) cover 320 conditional scores and 96 direct comparisons. Exchanging ballots three and five alone can lose, for example at $(x,y,z,M,c,d)=(1,2,70,100,90,89)/1000$ in physical units.
