# Lemma TERM reading test: Opus check of the Luna answers (FINISH row 1828)

Status: complete (2026-11-29). Reader-checker for row 1818 section 6.5 and row 1825. Claude Opus 5.5, one pass. No computation. Not an independent derivation of TERM; it is a check of a reading against the primary text.

## Plan

1. Read row 1818 sections 6.1-6.5 (gap-purity-direction-fable2.md) and row 1825 (gap-term-read-luna.md).
2. Fetch the named raw line ranges of the account at 2bc0658f91d2 and 31a47c543775 into a new empty temp directory outside the clone.
3. Read lean/gapchain/GapChain/Stage0.lean and Purity.lean.
4. Search library/sa-index/ for any other single exact last-scale formula on every tiled periodic box, with the large-field label sum.
5. For each of k1-k4: AGREE or DISAGREE, with line ranges, one short quote per source at most.
6. Verdict on TERM as a port at k1, and on a weaker version (all-small-field label plus a bound on other labels) and its cost.
7. End with one RESULT line.

Labels: CITED (primary text read here), ARGUED (my reasoning), GUESSED.

## Notes as I go

### Sources read

All account text is by Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text, on Balaban's method. I credit them for all of it.

Fetched from raw.githubusercontent.com into a new empty directory `/private/tmp/claude-501/term-read-opus.bV95m8` (outside the clone). Whole files were fetched; I read only bounded ranges.

| File | Revision | Lines | sha256 prefix |
|---|---|---|---|
| `YM4_1400.tex` ("Y") | 2bc0658f91d2 | 136637 | 4cb5cb5e0af8dbdd |
| `YM4_sketch_500.tex` ("S") | 31a47c543775 | 32992 | d7f77d4da3eb2303 |
| `theorem_0_complete_account_raw_I.tex` ("CA-I") | 31a47c543775 | 166711 | 222ef1bd4b668f88 |
| `..._raw_II.tex` ("CA-II"), `..._raw_III.tex` ("CA-III") | 31a47c543775 | 145624, 111583 | not recorded |

CA-II and CA-III were fetched for the "other place" search only (step 4).

Ranges read in full: Y 692-720, 958-968, 1354-1362, 1636-1650, 2396-2412, 5020-5040, 97930-97990, 98070-98095. S 3780-3790. CA-I 405-445, 1012-1015, 56415-56462, 56510-56525, 58187-58260, 60940-61212. CA-II 108696-108710, 140995-141030, 141276-141392. CA-III 63353-63375, 68135-68157. Lane Lean: `lean/gapchain/GapChain/Stage0.lean` (376 lines) and `Purity.lean` (159 lines), both in full. Row 1818 sections 6.1-6.5 (L130-L188) and row 1825 (all 35 lines).

Index search (step 4): `library/sa-index/` chunk files (outline S), `ca-4.12-4.19/`, and `ca-full/index.tsv` (1648 statement rows of CA-I..III). Phrases: exact common, common integral, history representation, normalized positive, label sum, all-small-field label; and titles with represent, terminal, last, torus, periodic, rectangle, centre, exact. Every hit whose title could state a last-scale exact formula was opened at the source (list in section B).

### A. Two facts the Luna reading did not use (CITED)

A1. **The account's tori are cubic, of side 2L^m only.** CA-I 410-412 defines the torus as R^4/(2L^m Z^4). Y 1640-1645 uses the cubic T_ell with sides in {2L^m} and a floor ell >= ell_star(g). S 3783-3786 speaks of "a finite torus" with one physical side ell. The purity boxes are (Z/n)^3 x (Z/t), n = l L^K, t = n/512, with 1024 | l (`Purity.lean` L24-L34). They are not cubic. Also their space side l is divisible by 1024, so l is not 2L^m (L odd; 2L^m has exactly one factor 2). So the purity boxes are outside the account's torus family in TWO ways: aspect ratio and the 2-adic size of the side.

A2. **P_0 is an average of eight twisted partition functions.** `Stage0.lean` L36-L44 multiplies the outgoing links of axis nu at residue 0 of one time slice by the centre element; L70-L72 averages over the eight subsets of spatial axes. So tr(C T^t) is the Wilson integral on the box with a centre twist on the stack of (time, nu) plaquettes at the time seam (ARGUED, standard transfer-matrix identity; the release encodes the same twist form in `twistedPartition`, L95-L102). The account builds its representation on untwisted periodic tori only (CA-I 405-421; Wilson measure at Y 1648-1650).

### B. Search for another exact last-scale formula (step 4)

Result: none found that covers the purity boxes. Details:

- **CA-I 60940-61094 (Definition 4.20, representation over labels) and CA-I 61095-61205 (Theorem 4.20).** This is the closest candidate. It writes rho_k dV_k as a sum over labels S of large-field operations T'_k(S) applied to chi exp A_k, for 0 <= k <= K. CA-I 61047: "Schematically, as an identity of measures". So the CA DOES state an exact label-sum representation at the last level K, which the Y outline (Y 97946-97955) only assumes. But: (i) it is on T_m only (A1); (ii) it is schematic; (iii) its terms are label-dependent integral operations with stored fluctuation fields eta_j (CA-I 61003-61012) and a position-dependent coupling (CA-I 60984-60994), not one density integrated over SU(2)^(links); (iv) it is one induction with clause (0) (CA-I 61207-61209), and clause (0) assumes items whose proofs are marked incomplete (CA-I 56425-56438, item (b)). Constants are uniform in K, m and position (CA-I 61203-61204), that is, over the cubic family only.
- **Torus-independence.** CA-I 58187-58260 proves torus-independence of localized terms under (H_j), and the companion of Y 962-968 agrees with every torus term only on lifts of non-wrapping domains. Wrapping terms are torus-specific. CA-II 141376-141386 bounds the difference of vacuum-energy densities of two tori T_m, T_m' by a fixed constant; it does not make them equal, and the bound does not decay with m.
- **General periods appear only for the bare Wilson measure.** CA-II 108696-108705 (chessboard estimate, arbitrary periods n_mu >= 3) and CA-II 140995-141025 (trace sub-additivity on rectangular T[n] with even n_mu) are statements about the fine Wilson integral, not about a renormalized representation.
- CA-III 63353-63375 compares normalised partition functions of two runs, under the hypothesis marked (*), on the cubic tori. CA-III 68135-68150 dilates between cubic tori T_r. Neither is an exact formula on general boxes.
- Index rows S 4128-4135, 23388-23407, 23603-23615, 32713-32714 (chunks 04, 21, 22, 30) all mark the history representation, the weighted label sum and the small-field floor as assumed or named open in the outline.

### C. Verdicts on k1-k4

**(k1) Luna: NO. Opus: AGREE (NO).** CITED. Y 97942-97944 warns that a label representation "need not be a single coarse Wilson integral" (one quote for Y). Y 97946-97957 only assumes the label measures tau_S and their normalizers. Y 98082-98089 gives the terminal density for the all-small-field label only; it carries the torus-labelled factor chi_n(T_ell). Y 2398-2406 says the history criteria are still to be verified for the construction, and that a polymer logarithm needs an exact common formula. My addition: the CA has an exact (schematic) label sum on T_m (section B), so the gap is not "no formula at all". The gap is: no formula on the purity boxes (A1), none on twisted boxes (A2), and no single torus-free datum, because wrapping terms and vacuum constants depend on the torus (CA-I 58187 ff.; Y 962-968; CA-II 141376-141386). TERM (T1) needs exactly these three things.

**(k2) Luna: UNCLEAR. Opus: AGREE that the text does not settle it; as a PORT the answer is NO.** CITED: the constants are uniform in cutoff, volume and source (Y 97985) and in K, m, position (CA-I 61203-61204), but "volume" ranges over the cubic tori T_m (A1). No statement covers aspect ratio 1/512 or sides with 1024 | l. ARGUED: the extension is likely true, since Balaban's constants are local and the time side at the last scale can be made larger than ell_star(g) by choosing l >= 512 ell_star(g) (Y 1645). But it is an extension, not a citation. Luna missed the 2-adic side point.

**(k3) Luna: UNCLEAR. Opus: AGREE (UNCLEAR).** CITED: the block map uses symmetric contour means and straight segments of length L (Y 696-711, Y 5025-5034); away from regular neighbourhoods a measurable extension is auxiliary, and the text does not assert its covariance (Y 711-717). I found no statement on centre translations or twisted tori in Y, S or CA (grep for centre twist, electric flux, twisted boundary: no relevant hit; Y 114386 and Y 128754 concern other uses of a central element). ARGUED, partly positive: on the analytic branch the map commutes with the centre cut. A straight coarse segment crosses the residue-0 layer once per coarse link in that axis; each loop Z_x is closed and contractible, so it crosses an even number of times; monotone shortest paths from y to x all cross the same number of times; the symmetric mean is equivariant under central multiplication. So the fine cut maps to one coarse cut. What is NOT given: the account's full step on a twisted torus (minimisers, large-field regions, Gaussian normalisers, wrapping terms). By A2 that is what (T3) needs, and the twisted and untwisted boxes differ exactly in their wrapping (flux) parts, which is what purity measures.

**(k4) Luna: YES. Opus: AGREE (YES), with the account's conditions.** CITED: S 3783-3786 and Y 1640-1642 set a_K = L^(-K) at a fixed physical side. CA-I 56419-56460 gives K as the first passage, g_k in (0, g) within (0, gamma_H] for k <= K, g_K in [g_-(g), g), and the K steps exactly g_0..g_K on T_m (CA-I 56513-56523: increments independent of K and of the torus by item (h)). The release takes the bare coupling as the least root of the reference response at fixed level (`Stage0.lean` L301-L305) and beta = its inverse square (L150-L151), evaluated at `Γ.side = ℓ * L^K` (`Purity.lean` L31-L34). Caveats: the CA statement assumes items (a)-(h) and the representation theorem (CA-I 56420-56442), and it is stated on T_m, not on the purity boxes. The identification of the release's least root with the CA's first passage is ARGUED (the same reference-coupling device), not checked line by line here.

### D. Does TERM fail as a port at (k1)? (ARGUED)

Yes. TERM is not a citation. Three separate parts are missing from the primary text: (a) the construction on the purity boxes (non-cubic, side not 2L^m); (b) the construction on the eight twisted boxes that make up tr(P_0 T^t); (c) one torus-free datum d_K for both t. Part (c) is the deep one. On the two boxes the RG produces different wrapping terms at every level j, and different vacuum constants. The account controls these only by bounds (non-wrapping identity, CA-I 58187 ff.; vacuum difference bounded, CA-II 141376-141386). Remark 1 of row 1818 (L156) shows that any per-site slack in the normalisation moves purity by the same factor. So an exact (T1) would need a new bookkeeping in which every torus-dependent piece is computed from d on the coarse box. That is a new theorem about the construction, not a port.

### E. Can a weaker version serve, and at what cost? (ARGUED unless marked)

Proposal: TERM-0 = the exact formula for the all-small-field label only, plus a bound on the other labels.

E1. **A bound of the account's type does not suffice.** The account bounds label sums by e^(C_1 N) (Y 97978-97986) and floors by e^(-(C + 6 log x) N) (Y 98070-98074). These are exponential in the number N of sites. Purity is a ratio test with margin log(625/457), about 0.313. A slack of e^(cN) is fatal unless c N is below that margin.

E2. **The all-small-field label does not dominate at the volumes that (EB) needs.** CITED: the large-field suppression per cube is e^(-p_0(g)) with p_0(g) = A_0 (log g^(-2))^(p_0) (CA-I 1012-1015), polylogarithmic in 1/g. The coarse box has N_c of order (l L^(k_H))^4 / 512 cells. GUESSED from asymptotic freedom (RECALLED, not derived here): purity near one needs the time side u, in last-scale units, larger than the correlation length, which is of order exp(1/(2 b_0 g^2)) at last-scale coupling g. Then N_c e^(-p_0(g)) is very large, so the all-small-field label carries an exponentially small fraction of Z. "Other labels are a small correction to Z" is then false.

E3. **What would serve.** A relative, extensive statement: log(sum_S tau_S / tau_empty) = (sum of torus-free local terms) + (wrapping part W(t)), with |W(2u) - 2 W(u)| small against 0.313. Then the local part cancels exactly between T(2u) and two copies of T(u), as N_K does in the TERM corollary. Combined with the same statement for the all-small-field density (non-wrapping identity already in CA-I 58187 ff.; a wrapping error that decays in the time side, which the proof of CA-II 141276 ff. suggests but does not state), this would give purity up to a factor e^(+-epsilon). (EB) would then need its margin reduced by epsilon. This is a weaker but sufficient TERM.

E4. **Cost.** (i) Port the torus-family lemmas (CA-I section 4.38 torus independence and step count; CA-II section 8.22 vacuum energy; hypothesis (H5) admissibility) to (Z/n)^3 x (Z/t) with 1024 | l, and to the eight twisted boxes. This is re-verification of existing proofs on a new family: large but routine in kind. (ii) A convergent expansion of the large-field label sum relative to the empty label, with exact extensivity. The account says it does NOT supply this: a large-field label sum need not be one uniformly small polymer gas (Y 97942-97944; S 23608-23615 per index, named open). This is new mathematics at the account's own open point, and it is likely as hard as the stability inputs OH2, OH3 and OH5 that the outline leaves open. So the weaker version moves the problem; it does not make TERM cheap.

### F. Net for the lead

- Row 1825's four answers stand. k2 should be recorded as "NO as a port, extension likely" rather than UNCLEAR, for the two reasons in A1.
- TERM dies as a port at (k1). It survives only as a new lemma with parts (a)-(c) of D, of which (c) is new mathematics.
- TERM-0 (all-small-field label plus a bound) does not serve with the account's bounds (E1, E2). It serves only with the extensive relative expansion of E3, which is an open point of the account itself.

RESULT: k1 AGREE (NO: exact label sum exists only on cubic 2L^m untwisted tori, schematic, torus-dependent wrapping/vacuum terms); k2 AGREE not settled, sharpened to NO-as-port (purity boxes are non-cubic and 1024|l is not 2L^m); k3 AGREE UNCLEAR (block map centre-covariant on the analytic branch, ARGUED; twisted-box step absent); k4 AGREE YES under the account's conditions; TERM fails as a port at k1; the all-small-field-label variant needs an exact-extensive large-field expansion that the account names open, so it is not cheaper.
