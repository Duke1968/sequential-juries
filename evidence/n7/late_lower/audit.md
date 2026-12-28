# Independent review of the late-position bounds

I checked both drivers and the shared recursion in
[late_close](../late_close/verify.cpp). Both project verification
gates passed before the review. This is a code and mathematical audit,
separate from the recorded traversals.

* **Scale.** The outward endpoints enclose \(C=6/5\) and
  \(t=25/36\). For the strongest voter first move the incoming
  magnitude at the true feasible \(C,t\). Then vary ability and
  scale at fixed prior. This avoids requiring \(TC^2\le1\) at
  every upper box corner. The signs for the two weight factors
  hold on the enclosing rectangle since
  \(2-.695(3-1.199^2)>0\) and \(2-2(.695)(5/4)>0\).
* **Rank caps.** Unlimited copies and greedy consumption of the
  smallest adequate unused cap preserve feasibility. At exact grid
  boundaries an active ability belongs to the cell with open lower
  and closed upper endpoint. An exact match to the prior copies.
  In the four-cap recursion, scanning retained bits from low to high
  produces the two largest remaining caps with free-cap padding.
* **Fifth-position split.** With \(\ell=11/16\), the direct
  three-cap upper bound covers all abilities. On \(a_2/p\ge\ell\)
  one may raise the lower endpoints of \(x,y,r\) to \(\ell\)
  and add the ADO gain on ballot six. Only after this strict
  comparison passes may the four-cap bound with free cap \(\ell\)
  be used on the remaining range. Equality is covered, including
  a box with \(R=\ell\), where the driver keeps the direct test.
* **Sixth gain.** After fourth dissent the fifth ballot must confirm
  on \(+++-\), dissent on \(++-+\), and can go either way after
  a split. After fourth confirmation the code uses only fifth dissent
  outside unanimity. All omitted gains are nonnegative. The lower
  magnitude after second dissent must use the lower scale \(t\) since
  \((x-v)/(2-tv(x+v))\) increases in \(t\). Review caught the use
  of \(T\) here. I confirmed that the corrected implementation uses
  \(t\). The sixth-position driver never uses this extra term.
* **Seven initial regions.** The corrected fifth driver first covers
  \(x\le14/16\), then \(x\ge14/16,\ y\le12/16\). For the remaining
  rectangle it splits \(r\in[0,1]\) at \(10,11,12,14\) in sixteenths.
  All new boundaries belong to both adjacent regions.
