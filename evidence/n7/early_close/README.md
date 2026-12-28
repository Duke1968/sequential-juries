# The first two positions when the top abilities are close

Write \(p=a_6,\ t=p^2,\ C=a_7/p,\ q=a_5/p,\ r=a_4/p\), and normalize
all abilities and posterior biases by \(p\).

**Theorem.** Suppose \(1<C\le4/3\) and
\[
 q\le H(C,t)=\min\{1/2,\ 2C/5,\ 2/7+t/9+(C-1)/2\}.
\]
Then ADO (zero-based order \(3456210\)) strictly beats each of the
1,440 orders with \(a_7\) first or second. This result uses 13,144
rational boxes. For \(q\le3/11\), §§1–3 give a hand proof.
Combined with [early_two](../early_two/README.md), this excludes
the first two positions for all ratios when \(q\le3/11\).

## 1. The loss through the two strongest ballots

Use the score \(W=4C[(\rho-1/2)/p-C/4]\), and put
\[
 D(v,b)=2+tv(b-v),\qquad
 K(v,b)=(b+v)/D(v,b),\qquad P(v,b)=(b+v)D(v,b)/(4b).
\]
At an active observation these are the posterior magnitude and
probability for signed prior \(v\) toward the ballot. A voter copies
at incoming magnitude at least its ability. As in the
[gain identity](../opening/README.md), ADO is bounded below by its
score through vote four. Bound the rival above by observing every
ballot, ignoring stopping and choosing the final posterior favorite.

Call \(1,C\) the two leaders. At most one weaker voter precedes both
leaders. Let \(u\) be half its ability if present, zero otherwise.
Let \(n=4\) or \(5\) respectively be the number of other weak voters
and \(L\) their maximum ability. A rival with \(1\) before \(C\)
must start with \(1,C\). Otherwise the magnitude after \(C\) is at
least \((C-u)/2\ge q\), so any voters before \(1\) subsequently copy.
The incoming magnitude at \(1\) is at most \((C+u)/2<1\).

Write \(M_B(s)\) for the expected squared magnitude after observing
ability \(\sqrt B\) at squared prior \(s\). We use the
[moment bounds](../moment/README.md) on the active range
\[
 M_B(0)=B/4,\qquad \partial_s M_B\ge (3-tB)/4,\qquad
 \partial_B M_B\le1/4,\qquad M_B(s)\le B/4+3s/4 .
\]
The last bound follows by decreasing \(t\) to zero. The function
\(M_B\) is convex in \(s\); see also the
[two-leader comparison](../twostrong/README.md).

The ADO score through four is the second moment after \(r,q,1\).
By Jensen this is at least \(M_1(M_{q^2}(r^2/4))\). Its excess over
\(M_1(u^2)\) is at least \(m_n L^2\), where
\[
 m_5=(3-t)/16,\qquad m_4=(3-t)^2/64 .
\]
Indeed, the excess is at least
\((3-t)(q^2-4u^2)/16+(3-t)^2r^2/64\).
For \(n=5\), \(u=0,L=q\). For \(n=4\), either \(2u=q,L=r\),
or \(2u\le r,L=q\) and the same bound follows since \(m_5\ge m_4\).

The rival's score through \(1,C\) is \(M_1(0)=1/4\).
Through \(C,1\), it is \(C+CM_{C^2}(u^2)-C^2\), which falls short
of \(M_1(u^2)\) by at least
\[
 \Delta=(C-1)[C(3-C)-1-3u^2]/4
\]
by the moment bounds above. For the order \(1,C\) set \(\Delta=0\).

## 2. Residual observations

After the second leader, confirmation leaves magnitude at least
\(1/2\ge q\). Only dissent allows further gains. Enlarge all remaining
weak abilities to \(L\) and decrease their scale parameter to zero.
Both operations increase the unstopped value weakly by the
[observation and scale argument](../early_two/README.md).
At magnitude \(k<L\) the gain in expected half magnitude from \(n\)
such observations equals
\[
 G_n(k)=\frac{L-k}{4}[2-\lambda(1+k/L)],\qquad
 \lambda=(3/4)^{n-1}.
\]
Indeed the second moment before the last ballot is
\(L^2-\lambda(L^2-k^2)\), and the last expected magnitude is
\(L/2\) plus that moment divided by \(2L\). For \(k\ge L\) the gain
is zero.

Let \(z\) be the prior magnitude at the second leader \(b\), and set
\[
 k=K(-z,b),\qquad
 \Phi_n(v)=v(1-v)_+[2-\lambda(1+v)] .
\]
Since \(4bP(-z,b)=kD(-z,b)^2\), the residual score divided by \(L^2\)
is at most
\[
 \mathbb E\left[\frac Cb\left(\frac{D(-z,b)}2\right)^2
                         \Phi_n(k/L)\right].                         \tag{1}
\]
For \(1,C\) take \(b=C,z=1/2\). For \(C,1\) take \(b=1\), with
\(z=K(\pm u,C)\) of probabilities \(P(\pm u,C)\). It suffices to
bound (1) strictly below \(m_n+\Delta/L^2\).

## 3. Hand proof for \(q\le3/11\)

Put \(H=3/11,\ U=H/2,\ d=C-1,\ A_n=2(1-\lambda)/(4H)\).
Because \(v[2-\lambda(1+v)]\) increases up to \(v=1\),
\(\Phi_n(v)\le2(1-\lambda)(1-v)_+\) for \(v\ge0\).

For \(1,C\), \(k\ge1/4\). Thus (1) is at most
\(A_5(4H-1)=A_5/11<1/8\le m_5\).
For \(C,1\) we have \(\Delta/L^2\ge d(1-3U^2)/(4H^2)>3d\).
Writing \(\alpha=z(1+z)/2\), the integrand of (1) is at most
\[
 C A_n(1-\alpha t)[4H-2+2z-4H\alpha t]_+.
\]
With no opener \(z=C/2\), giving the bound \(C A_5(d+1/11)\).
Its excess over \(A_5/11\) is \(d A_5(C+1/11)<2d\). This proves the
claim for \(n=5\).

With an opener \(u\le U=3/22\),
\(z\ge(1-U)/2=19/44\) and \(4H\alpha>1/3\). Confirmation gives
\(2z\le C+u\) with probability at most
\[
 p_*(t)=\tfrac{25}{44}(1+t/11)
\]
by \(u/C\le3/22\), \(uC\le2/11\). Dissent gives
\[
 2z=C-\zeta u,\qquad
 \zeta=\frac{2-tC(C+u)}{2-tu(C+u)}\ge1-t,
\]
since \(C(C+u)<2\). For \(t\le3/10\) use \(\zeta\ge.7\).
For \(t\ge3/10\) already \(1/11-t/3<0\), so after separating \(d\)
by \([d+v]_+\le d+[v]_+\), the remaining dissent term is zero.
Thus in both cases (1) is at most \(C A_4\) times
\[
 d+p_*[1/11+u-t/3]_++(1-p_*)[1/11-.7u-t/3]_+ .
\]
This is convex in \(u\); the larger endpoint bound is at \(U\),
since \(1/11-.7U<0\) and \(p_*\ge1/2\). Put
\(f(t)=p_*(t)[5/22-t/3]_+\). The bound \(C A_4(d+f(t))\) exceeds
\(A_4 f(t)\) by \(d A_4(C+f(t))<2d\). Finally \(A_4 f(0)<9/64\)
and while positive,
\[
 (A_4 f)'\le-\tfrac{25}{44} A_4(1/3-5/242)<-3/32\le m_4' .
\]
Hence \(A_4 f(t)<m_4\), proving the exclusion.

## 4. Wider bound by rational inequalities

For the theorem's stated \(H(C,t)\), [verify.py](verify.py) checks
(1) against \(m_n+\Delta/H^2\) on boxes in \((C,t,u)\). Start with
\([1,4/3]\times[0,1]\times[0,1/4]\), fixing \(u=0\) when \(n=5\).
Clip the upper endpoints by \(t\le1/C^2,\ u\le H/2\).
The upper endpoint of \(H\) uses the upper endpoints of \(C,t\).
Use \(t_H\) in \(m_n\), and \(C_L,u_H\) in the numerator of
\(\Delta/H^2\).

The update \(K(v,C)\) increases in signed prior and ability, decreases
in \(t\) at positive priors, and increases in \(t\) at negative priors.
For each \(z\) this gives the endpoint enclosure by substitution.
For example the upper bound on \(K(-u,C)\) uses \(u_L,C_H,t_H\):
decrease \(u\), increase \(t\) and increase \(C\) using the algebraic
formula. Here \(K_C=2(1-tu^2)/D^2>0\) even if the enclosing endpoint
has \(t_H C_H^2>1\). All denominators are positive on the indicated
boxes and \(z_H<1\). For the upper \(K(u,C)\) use \(u_H,C_H,t_L\).
For the lower bounds evaluate at the opposite endpoints.

For each branch use the upper bound \(D(-z_L,b_L;t_L)\) for its
denominator factor, and \(v_*=K(-z_H,b_L;t_L)/H_H\) as a lower bound
on \(k/L\). For \(v_*\ge1/2\), \(\Phi_n\) is nonincreasing on
\([v_*,\infty)\) by differentiation, so use \(\Phi_n(v_*)\).
Otherwise bound it by \((2-\lambda)/4\). In the reverse order
multiply the weighted average by \(C_H\). Use the endpoint of
\(P(u,C)\) favoring the larger bound: \(P\) increases with \(u,t\)
and decreases with \(C\) here, since \(t(C^2+u^2)<2\) even on the
initial box.

Bisect unresolved boxes at the midpoint of the widest coordinate
after weighting widths by \((4,1,3)\). The three cases \(1,C\),
\(C\) first, and \(C\) after a weak opener require 80, 95 and 12,969
boxes, at depths 10, 11 and 23 respectively.

Run [run.sh](run.sh) to reproduce the certificates and
[independent exact diagnostics](check.py). Outside this range ADO
can lose to an early rival. At \(a=(570,575,810,950,985,1000,1001)/10^6\),
\[
 \rho(2456310)>\rho(2645301)>\rho(3456210).
\]
This example concerns the comparator and leaves the strongest voter's
optimal position undetermined on the remaining domain.
