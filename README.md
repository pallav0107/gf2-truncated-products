# Truncated binary polynomial products: explicit algorithms

Bilinear algorithms for the truncated product c = a·b mod xⁿ over F₂ (multiplication in F₂[x]/(xⁿ))
that, as far as we know, use fewer multiplications than any algorithm published before them.

| n | previous best | listed in | new | Bitcoin block | sha256 of the .json |
|---:|---:|---|---:|---:|---|
| 13 | 43 | arXiv:2612.34217, Table I; karma012382 v1.3.3 (23 Dec) | **42** | 981434 | `295f0f0ba57afb0316a7a153cc30e1e88bcba8143603087ed844b3c36afd5890` |


The algorithm for n = 13 builds on an idea in the witnesses published by karma012382, https://github.com/karma012382/finite-field-tensor-decompositions-v1 (v1.3.3, CC BY 4.0; doi:10.5281/zenodo.25573159). Our thanks.

## Check them

```bash
python3 check.py witnesses/*.json      # or witnesses/*.txt; prints OK for each file
python3 check.py --control witnesses/<file>.json   # removes one product: must print FAIL
```

`check.py` uses only the Python standard library. For every pair (i, j) it adds up the products that contain
both aᵢ and bⱼ and compares the sum with x^(i+j) (or 0 when i+j ≥ n). The map is bilinear, so these n² checks
decide correctness.

## Files

- `witnesses/t<n>_r<R>.json`: the algorithm, as lists `u`, `v`, `w` of `[index, coefficient]` pairs; product t is
  (Σ u_t·a)(Σ v_t·b) added to the outputs in w_t. The timestamp covers this exact file.
- `witnesses/t<n>_r<R>.json.ots`: its OpenTimestamps proof (Bitcoin).
- `witnesses/t<n>_r<R>.txt`: the same algorithm, one product per line as `a b c` in hex (bit i of a selects aᵢ).
- `check.py`: the checker. `SHA256SUMS`: hashes of all the other files.

## Timestamps

`ots verify witnesses/<file>.json.ots` checks a proof against a Bitcoin node. Without a node, `ots info` prints the
block height and the merkle root the proof commits to, in the byte order block explorers use: compare it with that
block's merkle root on any explorer.

## Context

Earlier values: Table I of P. Pokhriyal, *Fewer Multiplications for Truncated Binary Polynomial Products: New Bilinear
Upper Bounds with Lean Certificates*, arXiv:2612.34217 (submitted to IEEE Transactions on Computers), and the
witnesses of karma012382 (23 Dec 2026).
Discussion: https://github.com/wcgbg/tensor-rank-lower-bound/issues/2

## Licence

CC BY 4.0 (see LICENSE); `check.py` may also be used under the MIT License. Please cite: P. Pokhriyal,
*Explicit algorithms for truncated binary polynomial products*, 2026, https://github.com/pallav0107/gf2-truncated-products.
