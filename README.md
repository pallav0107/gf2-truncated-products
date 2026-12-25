# Truncated binary polynomial products: explicit algorithms

Bilinear algorithms for the truncated product c = a·b mod xⁿ over F₂ (multiplication in F₂[x]/(xⁿ)).
The table below lists those that, as far as we know, use fewer multiplications than any algorithm published
before them. A second table, where present, lists explicit witnesses for values that were published without one:
those match the published number of multiplications rather than improving on it.

| n | previous best | listed in | new | Bitcoin block | sha256 of the .json |
|---:|---:|---|---:|---:|---|
| 13 | 43 | arXiv:2612.34217, Table I; karma012382 v1.3.3 (23 Dec) | **42** | 981434 | `295f0f0ba57afb0316a7a153cc30e1e88bcba8143603087ed844b3c36afd5890` |
| 22 | 84 | arXiv:2612.34217, Table I; karma012382 v1.3.3 | **83** | 981499 | `37c62e0d7b371b38af7fc0ae877a25aa1bd05fd8a3cd2405b467ce1d6626eaa3` |
| 25 | 99 | arXiv:2612.34217, Table I | **98** | 981503 | `e3e44cbf2f618ed00beab13409922d8b74fff34e9614cca56e29b7f61043fb6b` |
| 28 | 114 | arXiv:2612.34217, Table I | **113** | 981503 | `e0b865cb1e750ac934c271dfd9a043b8b83e83af96fbd1f3033bd3082bc51c43` |
| 29 | 119 | arXiv:2612.34217, Table I | **118** | 981503 | `e1be4df61ac05554a4b85ca2d3581bdaa4fad21aa97042f8e111b88406481a2a` |


The algorithms for n = 13, 22, 25, 28, 29 build on an idea in the witnesses published by karma012382, https://github.com/karma012382/finite-field-tensor-decompositions-v1 (v1.3.3, CC BY 4.0; doi:10.5281/zenodo.25573159). Our thanks.

### Witnesses for values already published

These are **not** improvements. Each uses exactly the number of multiplications already published for
that n; it is here because no explicit algorithm was published alongside that value, so until now it
could not be checked against one.

| n | published value | listed in | this witness | Bitcoin block | sha256 of the .json |
|---:|---:|---|---:|---:|---|
| 14 | 47 | arXiv:2612.34217, Table I | 47 | 981549 | `5accc95a09f506f391aa8c4b75f967fc538760a5e23995868c318b1d188af49c` |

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
