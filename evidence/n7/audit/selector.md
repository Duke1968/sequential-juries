# Exact selection

Run `.venv/bin/python3 -B n7/audit/selector_cells.py`. The [checker](selector_cells.py) verified six algebraic identities, 377 sign cells and 844 tally cases.

## Public state

For signed bias $v$ and ability $h>|v|$ integrate $(1+zv)(1+zhs)/4$ over $es>-ev/h$ for each state $z$. Sign $e$ has probability $(h+ev)D_e/(4h)$ and posterior $(eh+v)/D_e$ with $D_e=2+ev(h-ev)>0$. Thus the deciding sign agrees with the public favorite. At $|v|\ge h$ deterministic copying gains zero, including equality.

[exact.py](../core/exact.py#L18) represents $h=a/b,v=n/d$ and conditional history mass $md/l$, initially one by reflection. Substituting $u=ad+ebn$ gives $d'=2bd^2+en(ad-ebn),n'=eud,m'=mu,l'=4abd^2l$. Weighted gain equals $m(ad-b|n|)^2/(4abdl)$ on informative inputs. Python integers avoid overflow. See [rounding](likelihood.md).

## Shortlist

Number [orders](../EIGHT_ORDERS.md) from one. Delete entries 5–8 whenever $3a_6\le2M$.

| Weak count | Orders | Dependency |
|---|---|---|
| 0,1 | 1–3, 5–8 | [High](../EIGHT_ORDERS.md#zero-or-one-weak-voter) |
| 2 | 1–3, 5–7 | [Two](../positions/two_weak.md) |
| 3 | 1–8 | [Three](../v3quarter/README.md) |
| 4 | 1–5, 8 | [Four](../four_weak/README.md) drops 5 and 8 at $16a_6\le13M$ or $3a_5\le2M$ |
| 5,6 | 1–4 | [Half](../half_four/README.md) |

[Shortlist](../v3quarter/choose.py#L9) branches only at $1/2,2/3,13/16$ in maximum units. Strict ranks allow one per cut, arbitrary occupancy between. Hence $\sum_{j=0}^3\binom3j\binom{9-j}3=377$ cells, 293 with equalities. All lists match. Exact maximization preserves the first tie. Dominance remains conditional on the cited results.

## Copy placement

Grant [optimal deferral](../opening/README.md). On each active path a copier repeats the last sign. Its ability cannot exceed the least magnitude over paths reaching its slot, with equality feasible. Extra ballots cannot undo stopping. Thus even hypothetical counts past a majority detect prior stopping. Each next informative input must survive or strictly positive gain is lost. Testing every such input also detects loss after intervening deterministic ballots.

[Copy slots](../core/copy_slots.py#L37) limits reached slots by remaining room for their sign. Sorting bounds preserves feasibility by uncrossing inverted assignments. The code then tests every permutation in actual slot order. Direct ballot counting verified every live path and block pattern at lengths four through six. Exactly six of 210 interleavings of $3456$ win at $(1,2,3,4,5,6,100)/101$.

Expansion requires representatives of every optimal active word. The regional shortcuts of [solve](../core/select_order.py#L441) remain separate obligations.
