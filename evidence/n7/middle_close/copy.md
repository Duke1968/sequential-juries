# Third-voter copying on opening agreement

**Theorem.** Let \(p=a_6,\ C=a_7/p\ge13/8,\ t=p^2\).
In units of \(p\), an order \(x,y,z,C\) followed by any permutation
of \(b>h>l\) loses strictly if \(z\le K_t(x/2,y)\). This holds in
either orientation of \(x,y\), including both copying equalities.

Use the [previous theorem](../middle_below/copy.md) at \(C\ge7/4\).
We give the changes to its proof for \(13/8\le C\le7/4\). There is
no lower restriction on \(\max(x,y)\) here.

## Argument

Use the normalized notation and gain decomposition of
[the previous comparison](../middle_below/copy.md#1-decomposition-and-comparator).
Let \(u=K_t(x/2,y)\) on agreement and \(v=K_t(-x/2,y)\) on a split.
Copying gives \(u=x/2\) and zero split mass when \(y\le x/2\).
As before \(z\le u<\max(x,y)\), \(u\le3/4,\ v\le1/2\).
The old suffix gains vanish when \(K_t(-u,C)\ge b\), including
\(b\le7/16\) since
\[
 K_t(-u,C)\ge(C-u)/2\ge7/16.
\]
Then the [strict moment comparison](../moment/README.md) sorts the
opening to gain strictly. Otherwise sort the five abilities
\(x,y,z,b,h\) as \(a<i<r<q<1\) and use the fixed comparator
\(r,q,1,C,i,a,l\). Use its moment and the fifth gain after dissent
by \(C\), discarding the other gains.

On old agreement the calculation in
[the previous upper bound](../middle_below/copy.md#2-upper-bound-on-the-original-score)
still applies. The suffix acts only following dissent by \(C\).
Sorting it descending on this history is an upper bound.

On an old split raise the input and third ability to their box upper
bounds, capping them at \(1/2,3/4\) respectively. Allow all further
votes, use upper abilities \(b,h,h\) and the lower \(t\), as before.
The essential sharper estimate is that **on either sign at vote
three**, the magnitude reaching \(C\) is at most \(5/8\). Indeed
copying leaves at most \(1/2\); confirmation gives at most
\((1/2+3/4)/2=5/8\) and dissent is no larger. Thus even at the
enlarged inputs, either sign at \(C\) leaves magnitude at least
\[
 (13/8-5/8)/2=1/2.
\]
This retains the decreasing product bound for magnitude times
unstopped gain. Consequently the previous split bound applies without
any extra factor. Maximize over the agreement probability interval.

## Reproduction

[copy.cpp](copy.cpp) uses the previous directed arithmetic at scale
\(2^{-24}\), with signed overflow traps. Start on
\[
 (x,y,z,b,h,C,t)\in[0,1]^2\times[0,3/4]\times[7/16,1]\times[0,1]
                 \times[13/8,7/4]\times[0,64/169].
\]
Fix either the larger opener or \(b\) to one. Both orderings of the
openers are checked. Intersect with \(tC^2\le1,\ h\le b,\ z\le u\).
Bisect by widths weighted \((8,10,6,8,4,6,7)\). The strict comparison
passes 4,098,940 boxes in the increasing orientation and 1,827,725
in the decreasing orientation, maximum depths 52 and 51. The 1,968
independent rational comparisons in [check.py](check.py) include
second- and third-voter copying thresholds.
