## Repo search

At `d01b518df`, FINISH row 1852 assigns this Lean file. The target-specific prior note is absent. The open registry and the November 8 digest list no matching certificate. [Registry](open-registry.md) · [Prior search](prior/repo-search-2026-11-08.md)

I searched `origin/main` (`8b11ae2bb95`), `pr/10114`, `pr/10133`, `pr/10134`, and `pr/10141`. The exact terms `Square3x3Edge`, `SquareBlockStrongEdge`, `1248683009`, and `417/1000` gave no Markdown or TeX hits. A Lean search for the 3×3 name and numerator also gave no hits.

- **CITED** — The method search used block Dobrushin, gauge-fixed walks, M-matrix witnesses, and block heat-bath contraction. The archived Wilson-staggered note `1129_MASSIVE_WILSON_STAGGERED_DOBRUSHIN_SPATIAL_UNIQUENESS_WEDGE_BOUNDED_THEOREM_NOTE_2026-07-12.md:354` proposes block influences and gives no optimized block calculation. On main, `marginal-regional-chart-prior-art-20261109.md:27` cites comparison under a weak-dependence hypothesis for another law.
- **CITED** — On `pr/10133`, `MASS_GAP_CW_CROSSOVER_ATTACK.md:101–111` asks whether a block bound gives uniqueness and uniform decay for its specifications. It leaves OL-DS open. `MASS_GAP_CROSSOVER_REDUCTION.md:200,227` uses it conditionally. `MASS_GAP_RECORD_RG_HYBRID_SKETCH.md:302` proposes measuring a crossover window. These hits supply no finite Wilson witness.
- **CITED** — The outline chunks, obligations, and complete-account index gave no hit for this certificate. Sussman and Alpoge, with Claude and Codex, assume a contractive insertion and prove the trace bound GL10. CA-II's Dobrushin hit concerns conditional island removal. Neither supplies a forest or its weights. See `YM4_sketch_500.tex` 2313–2348, 2371–2381 and CA-II 104098–104110 at the supplied revision `31a47c543775`. [Outline index, chunk 02](sa-index/chunk-02.md) · [Obligations](sa-index/obligations.md)
- **CITED** — Carbon's Proposition 5.3(b) gives the exact 3×3 fraction below. Row 1848 reran that Python calculation. Its independent enumeration and the existing Lean receipt cover the 2×2 block. The receipt records 5.29 GB at the 6 GB limit for $101/250$. [Carbon, Step 5](gap-crux-carbon.md) · [Check 1848, §§5a–5e](gap-crux-carbon-check-opus.md) · [2×2 receipt](../carbon/RECEIPT-SquareBlockStrongEdge.md)

## Plan at start

Locate the missing proof. Extract Carbon's data. Find their limiting row. Write the Lean checks in small parts. Read the emitted data back through a second geometry calculation.

## Exact result

**ARGUED — formal computation pending.** For Carbon's fixed 3×3 witnesses, the largest coupling is $\beta_* = 23563772/56507365$, about $0.41700355343$. The row bound permits equality there. The event bound is still strict.

| Coupling $\beta$ | Exact upper bound for $\alpha(Q_{3\times3};\beta)$ after the hand comparison |
|---|---|
| $417/1000$ | $1248683009/1250000000 < 1$ |
| $23563772/56507365$ | $52920290871133/52975654687500 < 1$ |

I ran the 3×3 section of Carbon's exporter verbatim with `python3 -I -B`. Its floating-point search selects the forests and proposes integer weights. The exporter uses $S=1{,}000{,}000$. Proposition 5.3(b) prints $100{,}000$. The larger scale reproduces the published fraction. I kept every weight, forest, and event choice. I reordered the nine edges in each forest for the root check. [Carbon's exporter](../carbon/export_lean_and_hand_tables.py) · [Geometry and solver](../carbon/verify_part3_strong_edge.py)

**PROVED — sharpness given the finite checks.** Let $D=\sum_d n(c,d)W_d$ on a free row. Let $T=\sum_{j,c} n(c,j)W_{F_j,c}$. At $\beta=p/q$ with $q>0$, the row and event tests read
$$
W_c\ge S,\qquad Dp\le 4(W_c-S)q,\qquad \frac{pT}{4qS\,|B|}<1.
$$
At forest 15, free link 46 joins $(2,0,0,0)$ to $(2,1,0,0)$. Its weight is $6{,}890{,}943$ and $D=56{,}507{,}365$. Hence this row requires $56{,}507{,}365p\le 23{,}563{,}772q$. The checks at equality cover every other row. The event total $T=574{,}933{,}184$ requires $\beta<3750000/8983331$, strictly above $\beta_*$. For fixed weights, both $\beta D$ and the event bound increase weakly with $\beta$. The admissible interval for these data is $[0,\beta_*]$. This maximum fixes the 122 witnesses and all 232 choices.

## What the Lean file checks

1. It constructs the nine sites of $Q=\{0,1,2\}^2\times\{0\}^2$. Each site has eight incident links. The block table covers them all. Each block link touches $Q$, and the 60 codes are strictly increasing.
2. For each block link it constructs the six incident plaquettes through their other three sides. It checks both lists of neighbours against those 18 entries, with multiplicity. Each of the 232 event codes lies outside the block. Each touches a block link through a plaquette. The file checks their strict order, their block neighbours, and every index used.
3. Each forest edge joins one fresh square site to an exterior or previously reached site. All nine sites must be reached. Each vector has 60 entries and has zeros exactly on the forest. For each coupling the file checks all 6,222 free rows, with the diagonal omitted.
4. Each exterior event selects a witness in range. The file sums its incident weights and checks the total over all 232 events. It checks both displayed fractions by cross multiplication. The theorem `square3x3_maximal` extracts the limiting row for arbitrary natural $p,q$ from any certificate on these data. [Standalone Lean source](../lean/strongedge/Square3x3Edge.lean)

**ARGUED — exact source-data check.** A second Python program parsed the Lean literals. It enumerated coordinate plaquettes in a box and counted unordered pairs of sides. It also identified all exterior vertices with one root and tested for cycles. The 122 forests, 6,222 free rows, 29 event subtotals, and both fractions passed. There are 32 rows tied at the endpoint. The independent enumeration also matched all 148 incident plaquettes on the $5^4$ torus.

## Hand analysis

**PROVED — interpretation of the finite tests.** Adding a fresh vertex by one edge cannot create a cycle or join two exterior roots. The root test therefore gives an admissible forest. The site codes use base eight with offset two. The extra shifts in the adjacency tests stay within digits zero through six. The actual incident plaquettes use planar coordinates $-1,\ldots,3$ and transverse coordinates $-1,0,1$. These sites stay distinct modulo periods of at least five. Each torus face through a block link lifts to one of its six faces. Thus the finite multiplicities apply on those tori.

**CITED — analytic comparison.** Put $x=\beta/4$ and $C_{cd}=x n(c,d)$ off the diagonal on the free links. The rows give $CW\le W-S\mathbf1$ and $\rho(C)\le 1-S/\max W<1$. The nonnegative inverse and symmetry give $(I-C)^{-1}\mathbf1\le W/S$. Summing the responses gives $\alpha\le\beta T/(4S|B|)$, with $|B|=60$. Gauge fixing, the chord bound, the spectral-radius version of GF, symmetry averaging, and Theorem R remain hand analysis. Row 1848's Langevin constant $957/149345$ belongs to the 2×2 block at $2/5$. Its thermal seed uses the untwisted law on the spatial cube $(2a)^3$. Its lattice mass-gap corollary requires untwisted cubes with $L\ge64a(\beta)$. [Block criterion, §§2–3](gap-blockcrit-opus.md) · [Carbon, Lemma 5.0](gap-crux-carbon.md) · [Check 1848](gap-crux-carbon-check-opus.md)

## Kernel handoff

**GUESSED — memory fit.** Each row proof checks one forest at one coupling. A free row reads at most 14 neighbour weights. Geometry uses short index pages. Each event sum proof adds eight events. These choices remove the dense plaquette scans in the 2×2 encoding. Peak memory has not been measured.

The intended trusted base is the Lean 4.36.0 kernel with `Init`. The source uses definitional equality and `decide +kernel`. Python and its solver supply data only. From the lane folder, run

```sh
/usr/bin/time -l lean -j1 -M 4000 lean/strongedge/Square3x3Edge.lean
```

The source SHA-256 is `cf0ed8fb0303ff286b1a5ae8ae112b52cdb0fe48d076d1d3b23b16fee3c61983`. The file prints the axioms of `square3x3_417`, `square3x3_endpoint`, and `square3x3_maximal`. The lead must record exit status zero, peak memory below 4 GB, and axioms confined to `propext`, `Classical.choice`, and `Quot.sound`. Lean execution and the actual axiom lists are pending. This is research text. It grants no status.

RESULT: Carbon's fixed 3×3 certificate reaches β = 23563772/56507365. Exact Python checks give α ≤ 1248683009/1250000000 at 417/1000 and α ≤ 52920290871133/52975654687500 at the endpoint. The Lean kernel, axiom output, and peak memory await the lead's run.
