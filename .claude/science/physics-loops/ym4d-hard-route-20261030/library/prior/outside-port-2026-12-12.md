lead: anthropic/claude-fable-5-2/high mac-mini-worker
lease_until: 2026-12-12T14:22Z

# Port check of outside work on the four-dimensional box-doubling criterion (row 2443, `cmtex-outside-port`)

Provenance: anthropic/claude-fable-5-2, effort high as launched, Mac mini worker, checkout pinned at commit 16b30a315, started 2026-12-12T02:22Z (from `date -u`). Not an audit. This is a reading and comparison row. It proves no estimate on the seed and attacks none of the restatements listed in gate G2.

Labels used below: PROVED (a complete proof is written here), CHECKED (by whom), ARGUED, GUESSED, CITED (file and line, or page). A statement that I report from an outside source is CITED at that source and is not verified here unless the line says so.

## 0. Plan and state (updated in place)

Brief: `ym4d-cmtex-outside-port/prompt.txt` (read in full). Sources S1 to S5 are fetched read-only into `/tmp/r2443/<item>/`; nothing downloaded is built, run or committed.

Steps, one per response, each appended here when done:

1. Repo search: what the team's record already holds on S1 to S5 (rows 1218, 1295, 1311, 1687, 2442) and the team's own forms (rows 697, 2080, 2325, 2431, 2437). Status: not started.
2. Fetch S1 to S5 and record versions. Status: done (Section 1).
3. S1 (Preprints 202611.1282 and the 4Y-M Lean repository): table. Status: not started.
4. S2 (One Bound at One Scale, Zenodo): table. Status: not started.
5. S3 (Sessford, entroptics-mass-gap): table. Status: not started.
6. S4 (Rayn-McLean note): table. Status: done (Section 2).
7. S5 (Zeng, Section 10 only): table. Status: not started.
8. Q2 strength verdicts with proofs and examples. Status: not started.
9. Q3 usable results and port plans. Status: not started.
10. Q4 credit and dates. Status: not started.
11. Q5 stop list. Status: not started.
12. RESULT line. Status: not started.

## 1. Downloads and versions (step 2, done 2026-12-12T02:25Z)

All items were fetched read-only into `/tmp/r2443/<item>/`, each in its own new folder. Nothing was built, run or imported. Dates below are as the hosting service reports them (Zenodo `created`, Crossref `posted`, git commit or tag dates). A git commit date is set by the author's machine; a Zenodo `created` time and a Crossref `posted` date are set by the service.

| Item | What was fetched | Version recorded |
|---|---|---|
| S1 paper | `preprints.org/manuscript/202611.1282/v4` returned a bot-check page (2,806 bytes, a `bm-verify` refresh). I stopped there (literature rule). The version-4 abstract, title, authors and dates were read from the Crossref record of doi 10.20944/preprints202611.1282.v4. The body of version 4 was not read on preprints.org; see Section 3 for what the Lean repository's own files state. | Crossref: v1 posted 2026-11-12 ("The Yang-Mills Mass Gap from One Bound at One Scale"), v2 posted 2026-11-20 ("Lattice Yang-Mills at Weak Coupling"), v3 posted 2026-11-26 ("The SU(2) Yang-Mills Mass Gap Delta > 0 from a Single Finite-Volume Bound"), v4 posted 2026-12-08 ("Proof of the Yang-Mills Mass Gap from a Finite-Volume Bound"). No v5 record (404) on 2026-12-12. |
| S1 Lean | `github.com/anaxia-research/4Y-M`, full clone | HEAD 8cbd1a565f86f4d5f52b4b38c86d199abf7a4db7, commit date 2026-12-11T18:36:38+05:30, 1,033 commits, first commit 2026-10-18. Tags v1.0.0 to v5.3.0 (last tag 2026-11-14). |
| S2 paper | Zenodo record 24196600, file `creelie/4Y-M-v5.2.0.zip` | version 5.2.0, Zenodo created 2026-11-13T12:49Z, md5 127de1549cdd20c3dc31e0f5bbd6aaef (equal to the record's checksum), SHA-256 c394920f6d49...; holds `papers/4Y-MPaper.pdf` and the Lean project at commit cc68297. |
| S2 Lean and Julia | Zenodo record 24210329, file `creelie/4Y-M-v5.3.0.zip` | version 5.3.0, Zenodo created 2026-11-14T00:46Z, md5 c723104d12d19b16b104ee0b16517444 (equal to the record's checksum), SHA-256 b318f23938a0...; commit 5e25066; no paper inside. |
| S2 history | Zenodo concept record 23444338, all 96 versions listed through the public API | first version 2026-10-18; 4.30.0 to 4.37.0 "One Cube" titles (2026-11-02 to 2026-11-06); 4.43.0 to 4.47.1 "Yang-Mills Theory and the Mass Gap" (2026-11-09 to 2026-11-10); 5.0.0 = record 24147967, created 2026-11-11T23:29Z (the version that rows 1295 and 1311 checked); 5.1.0 2026-11-12T22:22Z; 5.2.0 2026-11-13T12:49Z; 5.2.1; 5.3.0 2026-11-14T00:46Z (last Zenodo version). |
| S3 | `github.com/Agience/entroptics-mass-gap`, full clone | HEAD e1f389cc82e136d1551c79c40ebf44ea33ba706d (2026-12-02T03:40Z), 68 commits. Tags: v0.3.0 at fd1a8a2 (commit date 2026-11-08T19:26:38-05:00 = 2026-11-09T00:26Z), v0.3.1 (2026-11-09), v0.3.2 (2026-11-10), v0.4.0 (2026-11-11T01:33-05:00), v0.4.1 (2026-11-12), v0.4.2 (2026-11-15), v0.4.3 at 0db903f (tag 2026-11-16T21:00-05:00 = 2026-11-17T02:00Z). |
| S4 | `github.com/HaveMindHive/su2-gap-criterion-note`, full clone | HEAD 0e8bbe66b3ac118d16de339f9a3ca82ed390de7c (2026-12-07, "Moved to HaveMindHive/perception-inversion/su2-gap-criterion-note"); first commit 1407c492 2026-11-22T16:48-06:00, "Note v1.3 and supporting material (Zenodo 10.5281/zenodo.24450219)". Zenodo record 24450219 created 2026-11-22T22:48Z, version v1.3 (metadata read; files not re-downloaded, the GitHub copy has the same byte sizes 24,518 and 219,282). |
| S5 | `hub.valency.io/works/W_z9wmayxe_v1`, one HTML page, 5,547,981 bytes | SHA-256 e59f93edc3c9a45a4678...; fetched 2026-12-12T02:24Z. |

Access limits: the preprints.org body of S1 version 4 (bot check). Everything else was readable.

## 2. S4: T. Rayn-McLean, "Measuring and mapping the 4D lattice SU(2) mass-gap criterion", v1.3, 2026-11-22 (step 6, done)

Read in full: the note (`YM_lattice-SU2-gap-criterion-note_v1.3_11-22-2026.md`, 109 lines; "note Ln" below). Read in part: `supporting/trackLA_layer-a_v1.0_11-21-2026.md` Sections 1 to 3 and 6 ("LA Ln"), the declaration lines of the Lean files under `supporting/lean-gap-target/`, and the statement lines of `supporting/trackSC_strong-coupling-anchor_v1.0_11-21-2026.md` ("SC Ln"). Not read: the other working notes (trackAC, trackCV, trackMS, trackHO, trackWP2, PROOF_infinite-volume-gap, FIX_trackSC). No file was built or run.

Coupling. Note L24: action beta_W * sum over unoriented plaquettes of (1 - (1/2) Re tr U_p), group SU(2). This is the team's weight term by term, so beta_W = the team's beta. Checked by reading the definition at note L24 and LA L25. The source's Delta4(n) = 16 log Z(n^4) - log Z((2n)^4) (note L27) is the team's Phi_2(n).

| Result | Scope | Status at the source | Comparison with the team's forms | Place |
|---|---|---|---|---|
| Decomposition Delta4 = 8 p_1 + 4 p_2 + 2 p_3 + p_4, each p_i >= 0 | Any function lZ of four sides; non-negativity given a positive transfer operator in each direction | Lean 4.33.1, Mathlib pinned as in the SA repository; `BoxDoubling.delta4_decomp`. The file reports standard axioms only; `#print axioms` lines appear at the end of BoxRecursionSummable.lean for three theorems. | Same statement as the first half of the team's fold decomposition, row 2325 (A). The two-sided bound by theta_j is not stated in this form; LA L29 has the half s <= e^(p_i) - 1. | note L28; LA L30 |
| Recursion: Delta4(n) <= 2^-10 gives Delta4(2n) <= 512 Delta4(n)^2, and every excited ratio lambda_j/lambda_1 <= exp(-(log 2)/n) on (2^k n)^3 for all k | Abstract: any lZ with, in each axis, a countable non-negative eigenvalue family with summable powers, a top eigenvalue, and lZ = log of the power sums for all sides >= 1. Wilson SU(2) enters only through that hypothesis, which the note assumes (Luscher 1977, Osterwalder-Seiler 1978) and says Sessford proves. | Lean: `BoxRecursion.delta4_recursion`, `delta4_iter`, `BoxRecursionSummable.summable_volume_criterion_exp` (hypothesis structure `SummableTransfer`). | Weaker constants than the team's propagation (row 2080: threshold 1/100, constant 70) and than Theorem OF (row 2431: 68 l^2 from one fold). Same statement in kind as row 697 Theorem S plus D. | note L29; BoxRecursion.lean L196-L198, L236, L302 |
| Passage from torus eigenvalue ratios to a gap >= (log 2)/n on the gauge-invariant OS space of every subsequential periodic infinite-volume limit along dyadic tori | Wilson SU(2), one fixed coupling, under the transfer hypothesis and its slab-insertion form; uniqueness of the limit not claimed; external charges not covered | Written proof (`PROOF_infinite-volume-gap`, not read here); last spectral step `gap_of_decay` in Lean. The note calls it an independent account of a known passage (OpenAI in 2D; Sessford Theorem 5.8 in 4D Lean). | A fixed-coupling infinite-volume statement. The team's consumers (rows 2245, 2344) work along the family's cutoffs; this passage is not what they lack. | note L30-L31 |
| Twist lower bound: Delta4(n) >= 8 log[8/(1 + sum over the 7 non-zero twists of r_t^2)] >= 4 (1 - r_1); so Delta4 <= eta forces 1 - r_t <= eta for every twist | Wilson SU(2), every beta, every even n; r_t = Z_t/Z for the seven centre twists in time-space planes of the doubled direction | Written proof (LA Section 3 (a): Parseval over the eight electric sectors) | Compare the team's twist lower bounds, rows 2336 and 2432 (Section 9, Q4). | note L34; LA L72-L76 |
| Upper side: p_1(n^4) <= -log pi_0(n) + 2 F_(e=0)(n), with pi_0 the purity inside the zero-flux sector and F_(e=0) = -log[(1/8) sum_t r_t] | as above | Written proof (LA Section 3 (b)) | The identity behind it, x_0 = (1/8) sum_t r_t, is the team's electric and neutral identity (rows 2214, 2336, 2417) read at one time. | note L35; LA L78-L80 |
| Neutral purity lemma: for every beta_W > 0.01273 there is a side n such that on each of the four boxes and in the doubled direction -log pi_0 <= 2^-17 and every r_t >= 1 - 2^-17; then Delta4(n) <= 45 * 2^-17 | Wilson SU(2), every coupling above the anchor. The note's statement has no bound on n; the working note asks n <= C exp(kappa beta_W) with kappa <= 2 x 3 pi^2/11 (LA L127), and the note says a gap in physical units needs kappa <= 3 pi^2/11 (note L37). | OPEN at the source (note L21, L36) | A restatement of the seed in sector form; see Q2 (Section 8). | note L36-L38; LA L125-L134 |
| Strong-coupling anchor: Delta4(16) <= 2^-10 for beta_W <= 0.0087, and for beta_W <= 0.01273 | Wilson SU(2), n = 16 | 0.0087: written polymer proof with the numerical end in Lean (`StrongCoupling.strong_coupling_certificate`, polymer bounds passed as hypotheses). 0.01273: written proof with an exact-rational computer certificate, not Lean. | Far below the team's strong endpoint 0.816009490. No yardstick change. | note L48; SC L7, L99-L106 |
| Audit of the SA Lean constants: the stated edge beta_W >= 2^1600 is not the binding floor (a degree-16000 weight enters `sqrt_bounds`) | SA YM4 Lean, files named at note L49; "read, not built" | The floor reading is the author's reading; the replacement edge 10^3 to 10^6 is marked [estimate] | The team's rows 1464, 1467 record y_F > 2^2800 and row 1847 a needed floor 2^8089 (by my memory pointer; row 1847 not re-read in this step). Same direction; no new usable bound. | note L49 |
| Measurements: Delta4(2), Delta4(4), the Delta4(8) integrand, twist ratios on 2^4 and 4^4 | SU(2), Monte Carlo, resolution about 0.5 at n = 4 | Measured; the note says the threshold cannot be certified numerically | A guide only (computation rule). | note L43-L45 |
| Mechanism map: seven routes, each ruled out or downgraded | See Q5 (Section 10) | Mixed: [proof], [derived], [measured], [estimate] | Stop-list material. | note L52-L65 |

Credit statements made by S4 (quoted briefly). Note L8: "were reached first by I. J. Sessford (Lean, 9 Nov 2026) and by Bhattacharjee et al. (13 Nov 2026), building on OpenAI's 2D criterion". Note L31: "the criterion, the threshold 2^-10 and the rate (log 2)/n are OpenAI's (2D, 'Sharp mass bounds', Prop. 2.2...)". Note L39: Sessford v0.3.0 has "seed D <= 1/1000, recursion D(2n) <= 250 D(n)^2 ... For SU(2) it also proves that D <= delta bounds the nontrivial-flux share by 4 delta and the trivial-sector defect by 2 delta, and conversely". S4 does not cite the team (the team's record is not public). I verify the S3 part of this account at the primary source in Section 4.

