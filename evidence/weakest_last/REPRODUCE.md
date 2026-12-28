# Verification record

Each line in [profiles.txt](profiles.txt) lists the common denominator followed by the nine numerators. Profile 1 is the smaller counterexample. Profile 2 was found first. All score comparisons use zero-based ranks.

| Command from this directory | Scope | Output |
|---|---|---|
| `python3 -B verify.py` | Profile 1, all 40,320 weakest-last orders | [Short proof](evidence/weakest-last.txt) |
| `python3 -B verify.py --all --both` | Both, exact posterior updates for all 362,880 orders each | [Unrestricted](evidence/all.txt) |
| `python3 -B mechanism.py` | Profile 1, exact decomposition of every final triple after 356784 | [Histories](evidence/ties.txt) |
| `python3 -B independent/check.py` | Both, decimal integer enclosures of state masses for every order | [Independent](evidence/independent.txt) |

The Python runs used 3.14.11. The optional [C++ checker](independent/dyadic.cpp) scales by $2^{51}$ and uses signed 128-bit products. It conditions on a positive first vote by reflection, integrates at both endpoints of the clipped threshold and rounds child masses outward. On these inputs every product is below $2^{125}$. A strict lower bound beats every other upper bound in each of the [two output lines](evidence/dyadic.txt).

~~~sh
c++ -std=c++17 -O3 -ftrapv independent/dyadic.cpp -o dyadic
./dyadic < profiles.txt
~~~

Require two successful output lines. The discovery search used floating point only to propose inputs. The proof uses no search heuristic.
