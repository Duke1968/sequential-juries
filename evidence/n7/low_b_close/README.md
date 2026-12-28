# Sorting the suffix of \(2456\) down to \(13/8\)

**Theorem.** In units of \(p=a_6\), let \(C=a_7/p\in[13/8,7/4]\),
\(t=p^2\) and \(0<a<b<x<c<y<1\). If \(B=b/c\le17/20\), then
\[
 \rho(x,y,1,C,c,b,a)\ \ge\ \rho(x,y,1,C,b,c,a).
\]
The comparison is strict if \(b\) is informative on any tied history after
the first four ballots. The proof uses integer interval certificates.
Physical abilities in each score are \(p\) times the displayed values.

## 1. Histories

Use \(D(v,z)=2+tv(z-v),\ K(v,z)=(z+v)/D(v,z)\) and
\(P(v,z)=(z+v)D(v,z)/(4z)\) on active branches. Reflect the first vote
to plus. Define
\[
 v=K(x/2,y),\quad m=K(-x/2,y),\quad
 u=K(v,1),\quad s=K(m,1),\quad d=K(-m,1).
\]
The magnitudes on \(+++-\), \(+--+\), \(+-+-\) are respectively
\(h_0=K(-u,C),\ r_0=K(-s,C),\ R_0=K(-d,C)\). They satisfy
\(3/8\le h_0<r_0\le R_0\) and \(r_0\ge7/16\), since
\(d\le s<u,\ s\le3/4,\ u\le7/8\). Let \(q,q'\) be the last two
history probabilities divided by the first. Their common denominator is
\(P(x/2,y)P(v,1)P(-u,C)\) and their numerators are
\(P(-x/2,y)P(m,1)P(-s,C)\) and \(P(-x/2,y)P(-m,1)P(-d,C)\).

The third tie \(++--\) leaves magnitude **greater than \(17/20\)**
even at the new lower ratio. Indeed \(v\le3/4\), so
\(\eta=K(-v,1)\ge1/(8-21t/4)\). Then
\[
 1-\frac{3}{40\eta}\ \ge\ \frac25+\frac{63t}{160}
 >\frac{51t}{40}\ \ge\ \frac{17t}{20}(13/8-\eta),
\]
using \(t\le64/169\). This gives \(K(\eta,C)\ge K(\eta,13/8)>17/20>b\).

By [suffix dominance](../suffix/README.md) all 3–1 histories weakly
favor descending order, as does each tie at which \(b\) copies.
Thus \(r_0\ge b\) settles the weak comparison. Suppose \(r_0<b\).
Set \(A=a/c,\ \theta=tc^2,\ (h,r,R)=(h_0,r_0,R_0)/c\).
Use the [conditional gains](../low_b_below/README.md#2-eliminating-the-last-ability)
\(L(w)\) and \(T(w)\) of \(1BA\) over \(B1A\) at scale \(\theta\),
in units \(pc\), for a trailer-favored 3–1 history and a tie respectively.
It suffices to prove
\[
 L(h)+q\min(0,T(r))+q'\min(0,T(R))>0. \tag{1}
\]

## 2. Opening estimates

The [opening certificate](open.cpp) proves
\[
 r\ge .45/(1-.83\theta),\qquad R\ge .60+.28\theta .
\]
Each applicable row below gives simultaneous upper bounds on \(q,q'\)
and lower bounds on the two gaps. Decimals denote rationals.

| Conditions | \(q\) | \(q'\) | \(r-h\) | \(R-r\) | Boxes |
|---|---|---|---|---|---:|
| All | \(.67-.45\theta\) | \(.43-.28\theta\) | \(\max(.020,.052-.180\theta)\) | \(.078-.160\theta\) | 2,028 |
| \(B\ge.80\) | \(.62-.50\theta\) | \(.40-.30\theta\) | \(\max(.025,.071-.180\theta)\) | as above | 16,709 |
| \(B\ge.83,\ r\le.79\) | \(.60-.50\theta\) | \(.39-.30\theta\) | \(.077-.180\theta\) | \(.089-.170\theta\) | 15,075 |
| \(B\ge.83,\ r\le.76\) | \(.59-.50\theta\) | \(.39-.30\theta\) | \(.081-.180\theta\) | \(.092-.170\theta\) | 13,191 |

Since \(x>r_0\), start \(x,y\in[7/16,1]\), \(C\in[13/8,7/4]\),
\(t\in[0,64/169]\). Impose \(x\le y,\ tC^2\le1\).
In a row with \(B\ge B_*,r\le r^*\), taking defaults \(0,.85\), use
\[
 c_-=\max(x,r_0/r^*)\le c\le c_+=\min(y,x/B_*),
\]
omitting the quotient for \(B_*=0\). Skip empty intervals and \(r_0\ge x\).
Use the upper ends of \(c,\theta\) for the two magnitude tests and
the upper end of \(\theta\) for the probability ratios, cross-multiplying
positive denominators.

For the gaps use the better lower bound from subtraction or the
[secant identities](../low_b_below/open.md#reductions).
To prove \(\delta/c\ge m_0-n\theta\), where
\(\delta=r_0-h_0\) or \(R_0-r_0\), put \(z=\inf c_-\) on the box and
\(\theta_*=(\inf t)z^2\). If \(3n\theta_*\ge m_0\), then
\(c(m_0-ntc^2)\) decreases in \(c\) there. Use the upper bound
\(z(m_0-n\theta_*)\). Otherwise use
\((\sup c_+)(m_0-n\theta_*)\). The verifier bisects the widest
weighted coordinate with weights \((5,4,4,8)\).

## 3. Conditional certificate

The [second verifier](tied.cpp) uses the
[earlier gain and knot routines](../low_b_below/README.md#2-eliminating-the-last-ability).
For fixed intervals of \(B,\theta,w\), minimize the signed last-vote
terms over \(0\le A\le\sup B\). Between successive knots four times
the lower function has form \(P_*A+Q_*+Z_*/A\). Check endpoints and
any interior minimum at \(\sqrt{Z_*/P_*}\) for \(P_*,Z_*>0\), with
outward rounding. Independent minima for distinct histories give a
lower bound for (1).

Partition \([3/8,\sup B]\) into closed cells as in the
[previous grid](../low_b_below/README.md#3-covering-the-history-magnitudes).
Record prefix minima of \(L\) and suffix minima of \(\min(0,T)\), including
zero for \(R\ge B\). For each possible \(r\) cell \([l,u]\), clipped to
the lower bound on \(r\), use the applicable rows of §2. With certified
gaps \(\delta_h,\delta_R\), take the prefix through \(u-\delta_h\)
and the suffix from \(\max(l+\delta_R,.60+.28\theta)\), including
the cells containing the endpoints. Skip \(u-\delta_h<3/8\).
Use the cell's own lower bound for \(\min(0,T(r))\).
The test requires strict positivity after multiplying the two nonpositive
bounds by the respective upper probability ratios.

Start with \(B\) endpoints \(.45,.80,.83,.85\) rounded outward
and \(0\le\theta\le64/169\). Bisect undecided boxes with weights
\((3,1)\). Both verifiers retain closed halves, use integer intervals
of step \(2^{-24}\) with overflow traps, and fail on unresolved boxes.
The second accepts 21,148 boxes at maximum depth 18, evaluating
31,100,322 cells including intermediate subdivisions.

Run **sh n7/low_b_close/run.sh**. The separate [exact diagnostics](check.py)
compare 327 profiles by two probability recursions, including nine
threshold equalities and 240 with an informative tied history.
