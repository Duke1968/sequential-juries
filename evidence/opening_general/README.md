# A forced decrease in the opening pair

[Section 8 of the paper](https://github.com/Duke1968/sequential-juries/releases/download/v3.0.1/main.pdf) gives rational profiles for every odd jury size from 21 onward. Every maximizing order starts with the median voter and the next weaker voter. The worked example gives the 21-voter instance and [witness21.txt](witness21.txt) lists the integer numerators over a common denominator. The comparison order strictly beats every order without the prescribed prefix. Its own global optimality is unnecessary.

The proof is analytic. The two optional checks use only the Python standard library. Run them from this directory.

```sh
python3 -B exact_core.py
python3 -B check_original.py
python3 -B check_original.py --profile
```

- `exact_core.py` independently checks Lemma 3 for m equal to 8, 9 and 10. The auxiliary problem observes every vote and ignores the zero types. It has 5,940, 8,580 and 12,012 distinct type orders respectively. For an integer ability h, after i observations the posterior magnitude in these units is v divided by 2^i. Set C to h times 2^i. The child magnitudes have numerators C+v and C−v, which also give their probability numerators over 2C. On copying the new numerator is 2v. The resulting common denominator for a length L score is the product of abilities times the unit ability times 2 to the power L(L+3)/2. All comparisons use integers.
- `check_original.py` checks rational inequalities and evaluates the proposed order and its opening reversal for 21 voters directly from the private signal densities, at 130 and 175 decimal digits. This comparison illustrates the size of the effect. The proof treats all permutations analytically.

The smallest odd size admitting a forced decreasing opening remains undetermined.
