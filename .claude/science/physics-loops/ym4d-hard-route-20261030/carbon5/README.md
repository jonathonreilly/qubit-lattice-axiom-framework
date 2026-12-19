# Carbon Run 5 Certificates and Exact Rational Verifiers (`carbon5/`)

Companion code, Lean 4 certificate, and certified rational outputs for `library/gap-band-carbon.md`.
All Python scripts use **only the Python 3 standard library** (`fractions`, `math`, `itertools`, `json`, `re`, `hashlib`, `pathlib`) and run cleanly under `python3 -I` with zero third-party dependencies.

## Files

| File | Description |
|---|---|
| `BandStrongEdges.lean` | Pure `import Init` Lean 4 certificate (`686` lines, `29,038` bytes, SHA-256 `0eab55857a943cfcf99ce54622dc5ed8524cc88a6afd3a376d6219c255e530c3`), using pure `Nat` packed-cycle arithmetic (`radix = (2^64)^6`, `short = 192`) and `decide +kernel` only. Certifies `K = 64` Bessel enclosures for `Lemma 2L-J(1)` at $\beta \in \{12/25, 63/125, 5041/10000\}$, Section 2 walk majorants at $\beta' = 51/100$, bulk 2L-nested square contraction at $\beta = 63/125 = 0.504$ ($N \ge 2^{34}$) and $\beta = 5041/10000 = 0.5041$ ($N \ge 2^{40}$), the 3D slab cubic Perron bracket, and Part IV weak-strip arithmetic. |
| `generate_and_verify_strong_edges.py` | Exact `fractions.Fraction` generator and coordinate-by-coordinate supersolution verifier for finite planar squares $Q_{4\times 4}$ (`periods >= 6`, $\beta = 91/200$ [1L] and $229/500 = 0.458$ [2L]), $Q_{8\times 8}$ (`periods >= 10`, $\beta = 239/500 = 0.478$ [1L] and $12/25 = 0.480$ [2L]), and bulk squares at $\beta = 63/125 = 0.504$ and $\beta = 5041/10000 = 0.5041$. Writes `strong_edge_certificates.json`. |
| `verify_polymer_and_pcae.py` | Exact `fractions.Fraction` verifier for Part I (`Theorem 1.3` leading `(REL-PCAE)` coefficient and vanishing order), Part II (`Theorem 2.5` 3D cubic characteristic polynomial and Dirichlet-window divergence at $\beta = 23/50 = 0.460$), Part III (`Theorems 3.1–3.3` exact $S^3$ vertex integrals, $\mathbb{Z}^4$ small-polymer enumeration, link-BFS polynomial/Chernoff bounds, and $512\times$ Dobrushin zero-free disc $|\beta| \le 1/25 = 0.04$), and Part IV (`Propositions 4.1–4.2` widened ternary strip $t = 5/64$, $9,398\times$ 4D grid reduction, and 4D $U(1)$ scheme shift). Writes `polymer_pcae_weak_certificates.json`. |
| `parse_and_check_lean.py` | Independent source-level parser and dual-path exact verifier for `BandStrongEdges.lean` (never imports `strong_edge_certificates.json`): checks Lean 4.36 hygiene, parses all numeric constants and `Data2L` tables directly from `BandStrongEdges.lean`, and verifies both the base-$2^{384}$ `short = 192` packed reduction (Path A) and the unpacked full-period `1536` / `2048` row-by-row inequalities (Path B). Writes `lean_parser_audit.json`. |
| `strong_edge_certificates.json` | Certified exact rational outputs of `generate_and_verify_strong_edges.py`. |
| `polymer_pcae_weak_certificates.json` | Certified exact rational outputs of `verify_polymer_and_pcae.py`. |
| `lean_parser_audit.json` | Dual-path audit receipt and SHA-256 of `BandStrongEdges.lean`. |

## Replay Commands

From the repository root:

```sh
python3 -I .claude/science/physics-loops/ym4d-hard-route-20261030/carbon5/generate_and_verify_strong_edges.py
python3 -I .claude/science/physics-loops/ym4d-hard-route-20261030/carbon5/verify_polymer_and_pcae.py
python3 -I .claude/science/physics-loops/ym4d-hard-route-20261030/carbon5/parse_and_check_lean.py
```

On the Mac mini Lean 4.36.0 host (matching `lean/strongedge/RECEIPT-BigBlockEdge.md`):

```sh
lean -j1 -M 4000 .claude/science/physics-loops/ym4d-hard-route-20261030/carbon5/BandStrongEdges.lean
```
