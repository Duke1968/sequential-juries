# Forcing the strongest juror beyond the middle three positions

[Section 10 of the paper](https://github.com/Duke1968/sequential-juries/releases/download/v3.0.1/main.pdf) constructs a strictly ordered rational profile for every integer k ≥ 1000 and each integer ℓ between 1 and 3 floor(k/1000). On that profile every optimal order places the strongest voter at k + ℓ. Different target positions use different profiles.

## Exact example

[profile-2001.csv](profile-2001.csv) gives k = 1000 and ℓ = 3. Ranks and positions start at one. Each row encodes the exact ability

    c1 / 2^d1 + c2 / 2^d2

Keep these terms symbolic. Ordinary floating-point arithmetic would round all the abilities to zero. The column comparison_position gives the proposed comparison order. It beats every order with the strongest outside position 1003. The proof does not require that it maximize over the remaining ranks.

## Reproduction

Run these commands from this directory. The profile generator uses the Python standard library. The optional algebra check also uses SymPy.

```sh
python3 -B profile.py --k 1000 --ell 3 > reproduced.csv
cmp reproduced.csv profile-2001.csv
python3 -B check.py
```

The mathematical argument uses analytical estimates throughout. The script checks moment identities, the marginal comparison and numerical constants. It does not enumerate voting orders. The construction provides an upper bound on the smallest counterexample size.
