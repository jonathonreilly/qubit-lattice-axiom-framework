lead: anthropic/claude-fable-5-2/high mac-mini-worker
lease_until: 2026-12-01T04:19Z

# gap-wpar-fable: lemma (W-par-LF) of row 1924, with an explicit y_a

Queue row 1949. Pinned commit 583ea9018. Started 2026-11-30T16:19Z (from `date -u`).
Not checked by another model. Research-stage working state, no status.

Credit. The release, its last-scale actions, floors and expansion are Ethan Sussman's and
Levent Alpoge's (with Claude and Codex as authors of their text). The block renormalization
group structure is Tadeusz Balaban's. Each use below names the source.

## 0. Plan (written before the work)

Target (brief): explicit y_a, 0 < delta_1 <= delta_2, theta > 3/4, C, d_0 and classes B(y),
y >= y_a, of reflection-positive effective actions with head coupling y, such that

- (i) the release's last-scale actions lie in B(y);
- (ii) every member has head large-field ratio rho_d <= C y^(-theta) for d >= d_0, and a sup
  bound on the rest;
- (iii) for every y >= y_a, one exact-marginal block step maps B(y) into B(y') for some
  y' in [y - delta_2, y - delta_1].

Three allowed outcomes: a proof with explicit y_a; a proof that it fails for every class of
the stated form; the strongest true statement toward it.

Steps.

1. Read the statement and its consumers: row 1924 (`library/gap-middle-arch-fable.md`),
   row 1751 (`library/gap-cont-ct4-fable.md` L56-L95), row 1942 section 2.3, row 1947.
2. Read the kill tests: Corollary LF (TWIN), rows 1793 and 1796 (block-map families),
   Theorems WELL and CHIMNEY-WELL.
3. Repo search for prior attacks on (W-par), (W-par-LF), (CORE).
4. Choose the attack, then do it, one step per section below.

## 1. Reading log and repo search (written 2026-11-30, step 1)

Read in full: `GOAL.md`; FINISH.md header, rules and row 1949; `library/gap-middle-arch-fable.md`
(row 1924); `library/gap-cont-ct4-fable.md` (row 1751); `library/gap-band-ledger-opus.md` with its
updates; `library/ladders/SU2.md`, `FLOOR.md`; `library/gap-weak-step2-fable.md` (row 1859).
Read in part: row 1942 section 2 (`library/gap-k3-tool-fable.md` L39-L82); row 1947 sections 7.3 to
7.5 (`library/gap-select-fable.md` L443-L476); FINISH rows 1860 to 1926 (RESULT texts of the
weak-side rows).

Repo search for the object. `grep -c "W-par"`: FINISH.md 4 rows (1924, 1942, 1947, 1949);
`library/open-core.md` 0; 20 library files. What is on file about a weak step (CITED, not redone):

| Item | Row (check) | State |
|---|---|---|
| (W-par) stated; count of steps; pigeonhole for the physical side | 1751 (1752) | design, ARGUED |
| Release floor y_F existential, above 2^2800; the release's step form needs 2^2881 | 1464 (1467), 1847 | CITED |
| No signed coefficient on a full C^2 band; one bare step at 2^(2^41); no repeat for straight paths, whole-face kernels, nonlinear means; star block floor 1/2 with a tunable decrement | 1766, 1770, 1793, 1796, 1799 (1769, 1791, 1795, 1798, 1803) | negative, checked |
| Cell-averaged polar block is an exact marginal (Lemma A); tree domination (Lemmas T, T2, N); (W-C); three open estimates (E1), (E2), (E3) | 1859 (1866) | A, T, N HOLD |
| (E1) conditional, gamma >= 1/250 at delta_0 = 1e-5; (E2) parts at beta >= 2^21 to 2^35; (E3) false for the carried readout | 1862, 1863, 1874, 1861 (1866) | partial |
| Ternary step, conditional floor 313600; bare Gaussian link outside its window; CURV-L dead (kappa > 44, price >= 326700) | 1860, 1868, 1880, 1883, 1901, 1922 (1926) | stopped at "the interacting return" |
| (W-par-LF): the clause theta > 3/4 from Corollary LF; kill tests | 1924 (1925) | OPEN, no route |

No row proves (W-par) or (W-par-LF) in any form, and no row refutes it. Every weak road on file stops
at the same place: the return of the class under the interacting (non-Gaussian) parent law.

