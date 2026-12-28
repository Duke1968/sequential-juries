# Sorting voters five and six in the stopped value

**Theorem.** Let \(p=a_6,\ t=p^2,\ C=a_7/p\ge13/8\).
Use abilities in units of \(p\). For \(0<X<Y<1,\ 0<b<c<1\),
the stopped value of the [six-voter list](README.md) satisfies
\[
 V_4(X,Y,1,C,c,b)\ \ge\ V_4(X,Y,1,C,b,c).
\]
The comparison is strict when \(b\) can use a signal after \(+++-\).
The proof uses seven integer coefficient checks without subdivisions.

This is a weighted comparison. On the list \((1,97,100,175,98,99)/10000\)
in physical units, conditional on \(+--+\), the ascending pair beats
the descending pair by more than \(10^{-6}\). Overall the descending
pair wins strictly. [Exact diagnostics](weighted_check.py) verify both signs.

**Consequence.** Append an auxiliary sufficiently small voter to each
six-list maximizing \(V_4\), as in the [one-weak-voter theorem](README.md).
Whenever the seven-voter opening theorem forces \(ij56\), \(i<j<5\),
the two initial ranks must belong to \(\{1,2,3,4\}\), giving six
opening pairs. Keep one descending ending per pair. At \(C\ge7/4\),
the [four-candidate theorem](../four/README.md) leaves just
\(345621,245631,235641\) after sorting. Test each maximizing
representative's reversal for equality in \(V_4\), and compute
insertion slots separately on every maximizing list.

## 1. Histories and weights

Use
\[
 D_t(v,d)=2+tv(d-v),\quad
 K_t(v,d)=(d+v)/D_t(v,d),\quad
 P_t(v,d)=(d+v)D_t(v,d)/(4d)
\]
on active ballots, orienting the prior toward the ballot. Reflect the
first ballot to \(+\). At 3–1, only two trailer votes change the choice
from the current leader to the trailer. Their probability times the
final bias toward the trailer is the gain over always choosing the
leader, in scaled units. The [two-vote lemma](../suffix/README.md)
makes descending weakly better at every such history.

Write \(v=X/2,\ U=K_t(v,Y),\ m=K_t(-v,Y)\), and
\[
 u=K_t(U,1),\quad s=K_t(m,1),\quad a=K_t(-m,1),\quad
 k(w)=K_t(-w,C).
\]
Then \(a\le1/2,\ s\le3/4,\ a\le s\le u\le7/8\).
All first four ballots are active. The following are the only rows
needed, with magnitudes now divided by \(c\). Put \(\theta=tc^2\).

| Row | Ballots | Tally | Magnitude | Lower bound |
|---|---|---|---|---|
| A | \(+++-\) | trailer favored 3–1 | \(h=k(u)/c\) | \(3/8\) |
| B | \(+--+\) | 2–2 | \(r_B=k(s)/c\) | \((7/16)/(1-57\theta/64)\) |
| E | \(+-+-\) | 2–2 | \(r_E=k(a)/c\) | \((9/16)/(1-17\theta/32)\) |
| D | \(++--\) | 2–2 | \(r_D=K_t(K_t(-U,1),C)/c\) | \(13/16\) |

The bounds follow by monotonicity in both active arguments at
\(C=13/8\), using \(t\ge\theta\). In particular \(h\le r_B\le r_E\).
Write \(q_B,q_E\) for the probabilities relative to row A. Then
\[
 q_B\le1,\qquad q_E<4.
\]
Indeed \(P_t(-u,C)\ge(6/13)(198/169)/4>1/8\), and each of the
first two probability ratios for E is at most one. Also
\(P_t(-a,C)\le1/2\), proving the E bound.

For B,
\[
 q_B=\frac{P_t(-v,Y)}{P_t(v,Y)}
      \frac{P_t(m,1)}{P_t(U,1)}
      \frac{P_t(-s,C)}{P_t(-u,C)} .
\]
The first factor is at most \(\exp(-2v/Y)\), the second at most one.
On \(0\le w\le7/8\), using \(t\le1/C^2\),
\[
 -\frac{d}{dw}\log P_t(-w,C)
 =\frac1{C-w}+\frac{t(C+2w)}{2-tw(C+w)}
 \le\frac43+\frac{216}{198}<\frac52 .
\]
Moreover \(u-s\le(1+t)(U-m)/2\le .69v\), by differentiating
\(K_t(\cdot,1)\) on \([0,3/4]\) and using
\(U\le(Y+v)/2,\ m\ge(Y-v)/2\). This proves the B bound.

## 2. Conditional inequalities and conclusion

Scale suffix abilities to \(1,x=b/c\) and use parameter \(\theta\)
in \(D,K,P\). Define \(g(d,r)=(d-r)_+^2/(4d)\). At a 3–1 tally let
\(Q(w)\) denote the descending advantage scaled by \(pc\), for
signed bias \(w\) toward the trailer. For \(|w|<x\) this is
\[
 \begin{split}
 Q(w)&=d_0+P(w,1)g(x,K(w,1))-P(w,x)g(1,K(w,x)),\\
 d_0&=(1-x)(x-w^2)/(4x).
 \end{split}                                                   \tag{1}
\]
Indeed the two-trailer bias mass for abilities \(i,j\) is
\(P(w,i)[K(w,i)+g(j,K(w,i))]\), including copying by \(j\).
The two first terms \(P K\) differ by \(d_0\).

At a tie with absolute bias \(r\), write \(T(r)\) for the **ascending**
advantage in these same units. If \(r\ge x\) the weaker ballot copies
first and can only add value second, so \(T(r)\le0\). For \(r<x\), both
observations enter and their expected gains give
\[
 T(r)=d_0-Q(r)-Q(-r),                                         \tag{2}
\]
with \(w=r\) in \(d_0\). This uses \(g(1,r)-g(x,r)=d_0\) and both
signs of the first observation in (1).

The certificate below proves that \(Q\) is nonincreasing on
\([3/8,x]\) when this interval is nonempty. Also, for the three lower
bounds of §1, whenever \(r_i<x\),
\[
 T(r_i)\le\alpha_i Q(r_i),\qquad
 (\alpha_B,\alpha_E,\alpha_D)=(1/2,1/10,0).                    \tag{3}
\]
If \(h\ge x\), the B and E rows cannot cost anything, and the D row
never costs anything. If \(h<x\), the two-vote lemma gives \(Q(h)>0\).
Combining the rows yields a descending advantage of at least
\[
 pc\,\Pr(A)\,Q(h)(1-q_B/2-q_E/10)>0 ,
\]
where probabilities condition on the reflected first ballot. This
proves the theorem, including \(h=x\) in the weak case.

## 3. Polynomial tests

Write \(D_\pm=D(\pm r,1)D(\pm r,x)\) and
\[
 B(w)=(1+x^2)(2-\theta w^2)+2x(1-\theta w^2)
 -(1+x)w[2-\theta(w^2+x)]-2w^2 .
\]
The [bias-mass identity](../suffix/README.md) when \(K(w,1)\le x\)
is
\[
 Q(\pm r)=\frac{(1-x)(1-\theta r^2)^2 B(\pm r)}
                       {16xD_\pm}.
\]
It always applies at \(w=-r\) for \(7/16\le r<x\), since
\(K(-r,1)\le K(-7/16,1)<7/16\) even at \(\theta=64/169\).
At \(w=r\) on this piece, \(B(r)>0\) by strict two-vote sorting and
\(B'(r)<0\) by \(2-\theta(x+3r^2)>0\). Both factors
\((1-\theta r^2)/D(r,d)\) for \(d=1,x\) are nonincreasing.
Thus \(Q(r)\) decreases there. By (2) the active test for (3) is
\[
 (1-\theta r^2)^2\big[(1+\alpha)B(r)D_-+B(-r)D_+\big]
                 -4(x-r^2)D_+D_-\ \ge0.                       \tag{4}
\]

If \(K(r,1)\ge x\), set \(j=(x-r)/(1-r)\),
\(D=D(r,x)\), \(H=2-j+\theta rj\), and \(u=\theta(x-2r)\).
Then \(0\le j\le(1-\theta r)/D(r,1)\le(1-\theta r)/2\), and
\(D-x-r=(1-r)H\). Now
\[
 16xQ(r)=4(1-x)(x-r^2)-(x+r)(D-x-r)^2/D .
\]
Differentiating at fixed \(x\) and multiplying \(-16xQ'(r)\)
by \(D^2/(1-r)\) gives the monotonicity test
\[
 8r(1-j)D^2+\big[(1-r)H^2+2(x+r)H(u-1)\big]D
                  -(x+r)(1-r)H^2u\ \ge0 .                    \tag{5}
\]
The two expressions for \(Q\) agree at the join and \(Q(x)=0\).
For (3), multiply \((1+\alpha)Q(r)+Q(-r)-d_0\) by
\(16x D D_-/(1-r)\) to obtain the clipped test
\[
 (1-j)(1-\theta r^2)^2B(-r)D
 +4\alpha(1-j)(x-r^2)D D_-
 -(1+\alpha)(x+r)H^2(1-r)D_-\ \ge0 .                          \tag{6}
\]

## 4. Reproduction

Run `python3 -B n7/single/weighted.py` with SymPy. The
[checker](weighted.py) clears positive constant denominators. Its
variables are \(y,r,\theta\). In (4) substitute \(x=r+(1-r)y\).
In (5) and (6) substitute \(x=r+(1-r)j\), with
\(j=y(1-\theta r)/2\) and \(j=y/2\), respectively. In all cases
\(0\le y\le1,\ 0\le\theta\le64/169,\ L/(1-\beta\theta)\le r\le1\).
For (5) use \((L,\beta)=(3/8,0)\). For (4) and (6) take the B, E,
D lower bounds of §1, respectively.

Use independent nonnegative variables \(W,X,Z\) and substitute
\[
 y=\frac W{1+W},\qquad \theta=\frac{64Z}{169(1+Z)},\qquad
 r=\frac{A+B X}{B(1+X)},\qquad
 A=dL(1+Z),\quad B=d[1+(1-64\beta/169)Z],
\]
where \(d\) clears the constant denominators in \(A,B\). For respective
degrees \(m,n,l\) multiply by
\((1+W)^m[B(1+X)]^n[169(1+Z)]^l\).
The checker expands by the binomial theorem, including zero
coefficients. All 5,757 coefficients are nonnegative. Counts are
850 for (5), then 936 and 825 for B, 936 and 825 for E, and
560 and 825 for D, each pair for (4) and (6). Continuity covers the
endpoints.

The separate command `python3 -B n7/single/weighted_check.py`
compares 274 exact pairs, including 124 threshold cases and 50 pairs
also evaluated by state likelihoods. These diagnostics are independent
of the coefficient proof.
