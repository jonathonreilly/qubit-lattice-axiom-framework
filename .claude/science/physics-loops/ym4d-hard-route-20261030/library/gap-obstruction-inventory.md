# Gap-lane obstruction inventory

Built 2026-12-01 by a Claude Opus 5.5 subagent, from lane files only (no lead memory). Read only; nothing here is a new proof or a new check. Status: done.

Purpose: list every obstruction (no-go, failed method class, refutation, counterexample, "dead" route, FAILS verdict used to drop a route) that steers the gap lane, so the lead can re-check each one under rule 12 (g) (FINISH L69).

## Sources read

- `library/gap-purity-crux-card.md` (all), `library/gap-band-ledger-opus.md` (all, L1-L260), `library/ladders/SU2.md` (all), `library/ladders/README.md` (all), `library/ladders/RANK.md` (head), `library/gap-band-mid-fable.md` sections 2.2-3 (L55-L130).
- FINISH.md rules L1-L90 (rule 12 at L69); RESULT and VERDICT text of rows 1400-2020 (keyword sentences for all; full RESULT for the rows cited below).
- Briefs `briefs/items/gap-m1r51-astra62.item`, `gap-gbn-astra62.item`, `gap-gbn12-astra62.item`, `gap-gbntool-astra62.item` (all). `briefs/agy` does not exist; `briefs/carbon`, `briefs/neon`, `briefs/grok` hold older prompts (not read).
- RESULT or verdict lines of `library/gap-constraint-audit-opus.md` (row 1907, table L409-L473), `gap-obstructions-check-opus.md` (row 2020, in progress, section A only), `gap-agy1130-check-astra62.md`, `gap-crux-carbon3-check-b-astra62.md`, `gap-gbntool-astra62.md`, `gap-gbn-fable.md`, `gap-kernel-solve-fable-check-astra62.md` L85-L93, `gap-weak-curv-fable.md` L154-L216, `gap-weak-design-fable.md` L146.
- `library/open-registry.md` and `library/open-core.md`: grepped. Their closed-route entries concern the older T0 / Package C parts, not the gap lane; none is listed here.

Not done: I did not re-derive any obstruction. Verdicts are those of the check rows named. Where a check row has no RESULT yet, I say so.

## Conventions

- F:L#### = line in FINISH.md. Row numbers are FINISH rows.
- Providers: Claude (Fable, Opus); OpenAI (gpt-6.2-astra, gpt-6-astra, gpt-6-luna); agy (Google: Carbon, Neon); Grok (xAI).
- Check verdict: HOLDS / WITH CORRECTION / FAILS / unchecked. "x-prov" = checked by a different provider from the author.
- Comp: whether a computation is load-bearing; the replay that exists.
- Priority rule (from the brief): HIGH = (unchecked, or same-provider check only, or load-bearing computation without exact/Lean replay) AND it steers a decision still in force. MEDIUM = x-prov checked, but the check narrowed it or it is cited more broadly than checked. LOW otherwise. "dormant" = unchecked but steers nothing now; it becomes HIGH when a brief uses it.
- SCOPE = place where the obstruction is cited more broadly than proved.

## 1. Gates and twin tests

| ID | Where | Claims to exclude | Author | Check | Comp | Steers | Pri |
|---|---|---|---|---|---|---|---|
| G1 | Crux card L38-L39 ("false for weak 4D compact U(1)"), L47 (gate item 2 "false or void for weak 4D compact U(1), and its proof reads the dimension"), L53 (twin test), L55 (pre-filter (Q3), labelled "unchecked"); README L18 (K7 rule); mid-fable L86-L105 ((B4)); audit row 1907 C1-C5 (`gap-constraint-audit-opus.md` L351-L397) | Any step or proof that the U(1), 5D SU(2), K7 or SU(5) twin also satisfies; (Q3): sign must differ for U(1) and 5D | Lead card (Claude Opus); K7 rule from row 1818 (Fable); twin numbers recalled from literature | None x-prov. Audit 1907 (Opus, same provider as card): U(1) at weak coupling CITED (Guth; Frohlich-Spencer; Villain action per row 1904), all order-one twins NUMERICAL | Yes (numerical literature values); no script, no Lean | Gate for every new input; RANK ladder on HOLD at (Q2),(Q3) (`RANK.md` L11); check 1977 C2 "fails Q3"; BG-SD-FLOW kill (row 1851); (B4),(R4) of row 1867; brief 1984 "the card's twin test applies" | HIGH |
| G2 | Row 1915 F:L1992, `gap-middle-fable.md` (Theorem TWIN) | Any argument that reads the weight only through group, dimension, RP, positive characters, one well and the small-field quadratic form cannot give a seed, a differentiable free energy, or locally uniform clustering "at every coupling" | Claude Fable 5.2 | 1917 F:L1994, gpt-6.2-astra: WITH CORRECTION (x-prov) | Yes: Lemma PEEL, exhaustive 2^24 patterns; exact scripts `fable-middle/peel_check_torus.py`, `peel_margin.c`; no Lean receipt found | README L27 ("may be used as a constraint"); K2-TWIN; Corollary LF; row 1924 kill tests | MEDIUM |
| G3 | Row 1927 F:L2004 (Proposition K2-TWIN, DOB-phi) | (VIR_K) with int K <= log(a/t0) for the TWIN family between a seeded J0 and J_t; given (TM-gen) | Claude Fable 5.2 | 1929 F:L2006, Astra: HOLD (x-prov) | No | Kill test for (VIR-band); row 1949 brief | LOW |
| G4 | Row 1944 F:L2021 (Theorem SPIN) | Staple proofs from (8),(9),(11) plus RP alone; 3D O(4) shares them and keeps a cubic defect >= (1/8) log(466/441) for beta >= 13 | Claude Fable 5.2 | 1946 F:L2023, Astra: WITH CORRECTION; remaining-interval floor only for large sizes ("every size is a GAP"); FSS infrared bound CITED | No | Kill test for staple routes (ledger L237) | MEDIUM |
| G5 | Row 1948 F:L2025 (fourth twin, TWIN variant) | Commutator/loop-transport separation as a sufficient property; variant fails cubic entry and has purity < 2/3 | gpt-6.2-astra | 1952 F:L2029, Opus: WITH CORRECTION; purity < 2/3 "PROVED GIVEN the sketched extension of row 1161's lemma" | No | Ledger L241 lesson "a proof must exclude a first-order transition ... using the exact Wilson weight" (ARGUED) | MEDIUM |
| G6 | Row 1696 F:L1778 | Lower bounds blind to scale and subgroup (fixed-lattice trichotomy) | Claude Fable 5.2 | 1700 F:L1782, Astra: WITH CORRECTION; necessity of a C_A slope FAILS | No | (Y4) wish, card campaign filter L51 | LOW |
| G7 | Row 1947 F:L2024 (LS, TWIST-VOID, ANISO, R, UNIQ) | Symmetry and twist-response arguments; "only three routes left" | Claude Fable 5.2 | 1950 F:L2027, Astra: WITH CORRECTION; "only three routes" FAILS as necessity | No | Ledger L239 (recorded correctly). SCOPE: row 1949 brief F:L2026 still frames the choice as "the three statements that row 1947 leaves" | LOW |
| G8 | Crux card L36 "No finite computation reaches it without a carry in K"; row 1672 F:L1754 reason 4 | Finite exact computation as a route to MNeutralAll | Claude Fable 5.2 (1672); lead (card) | 1675 F:L1757, Astra: FAILS as exclusive gate; reason 4 proves only that no finite list of cutoff checks suffices, not that a symbolic, inductive or coverage-lemma certificate is impossible | No | Card framing; tool rows | MEDIUM (SCOPE: card sentence broader than 1675's scope) |
| G9 | Crux card L40 ("Equivalent is not progress"); check 1677 ("strictly stronger input with no method is not progress"); rows 1968/1971 F:L2045/L2048 (marked-cut (14) strictly stronger; rows 1973, 1974 stopped); rows 1602-1607 F:L1685-L1690 (W-mix forms equal the seed) | Restatements and strictly stronger inputs as progress | Mixed | x-prov checks 1971 (Opus), 1605, 1607 (Opus). Note 1680 F:L1762: a claimed equivalence of (E1) with the seed FAILS, so each equivalence needs its own check | Lean `ym4d-direction-astra/MarkedCut.lean` (algebra only) | Stops of rows 1973, 1974 | LOW |

## 2. Strong side (band A)

| ID | Where | Claims to exclude | Author | Check | Comp | Steers | Pri |
|---|---|---|---|---|---|---|---|
| S1 | CA-FAIL: row 1072 F:L1155 (`gap-bridge-exercise-opus.md` L337); mid-fable L57-L64, L99 (B1); ledger 2.3; SU2.md L71, L75, L77 | Mixing uniform over all volumes and all pinned exteriors for beta > 4 G_3 = 1.0109 (pinned thin slab = 3D O(4)) | Claude Opus 5.5 | 1074 F:L1157, gpt-6-astra: needs corrections; FSS threshold < 2 by hand bound. 1075 F:L1158 Opus (same provider). 1908 F:L1986 (Astra) + 1914 F:L1991 (Opus): WITH CORRECTION; NOT a ceiling for the whole-block test; stays only on the rung that needs full link-specification mixing; printed isotropic rules cap at 1 | FSS CITED, not rebuilt; Carbon's enclosure of 4 G_3 (row 2016) is a GAP per check 2018 (`gap-crux-carbon3-check-b-astra62.md` L19, L106) | Owner stop of strong-edge work 2026-11-29T22:35Z ("local methods cap near 1.0", SU2.md L75); band A/B split; row 1897 dropped; targets beta_1 > 1011/1000 in current briefs | MEDIUM |
| S2 | Local-criteria cap: SU2.md L57 ("top out near 0.5-0.55"); row 1854 F:L1932 (pin-rule ceiling 0.52); row 1858 F:L1936 (Lemma FLOOR, Lemma U4); row 1889 F:L1967 (0.5466); mid-fable L72-L84, F2 L114 | Local and annealed block criteria above about 0.5-0.55 | 1854, 1889 gpt-6.2-astra; 1858 Claude Fable 5.2 | 1854: 1865 Opus HOLDS (Lean `lean/strongedge/BigBlockEdge.lean`, no axioms); 1889: 1910 Opus HOLDS, 0.5466 "only for its stated reset/path-floor rules"; 1858 Lemma FLOOR: unchecked | 0.52 Lean-checked; FLOOR hand only | Strong-edge stop; F2 verdict "row 1858 expects less than 0.1"; audit A2 "demote" | HIGH (Lemma FLOOR unchecked; cap proved for one pin rule only) |
| S3 | Proposition CEIL, ledger L82 (rows 836/841) | Worst-case vertex blocks at beta >= 0.775 | pre-1400 | 841 x-prov HOLDS | No | Block designs | LOW |
| S4 | Absolute series divergence rows 1886/1893 F:L1964/L1971; surface count t < 1/5 and radius 0.47 (mid-fable L76-L84; audit A5) | Absolute cluster series from beta 3/2 and 2 (proved); absolute surface sums above t = 1/5 (ARGUED; singularity value recalled) | 1886 Astra; count argument Fable row 1867 | 1893 Opus WITH CORRECTION (divergence); count: none | Exact enumeration in 1893; count none | F3 verdict "below about 0.8" | LOW (dormant for the count) |
| S5 | Row 1867 F:L1945, mid-fable section 3 L106-L130: verdicts F1-F12 | Twelve tool families for band B, each with a "first failing step": e.g. F6/F7 certified computation out of reach (Lemma DIM), F9 fixed point "wrong kind", F11 "no FKG or Griffiths structure" | Claude Fable 5.2 | None ("ARGUED from the rows cited"); audit 1907 A21 and A22 say "demote" (DIM unchecked; F9 NUMERICAL/RECALLED) | No | Choice of F10 (rows 1888, 1927); framing of the tool rows (row 2015 builds a certified-computation tool, which F6/F7 called out of reach) | HIGH |
| S6 | LOOPEQ obstructions row 1726 F:L1808; ledger L84 | Uniform strict contraction from b = sqrt((1+1/sqrt2)/3); rank-uniform contraction for b >= 1/4 | gpt-6.2-astra | 1747 F:L1829 Opus HOLDS; "exclude absolute contraction only" | Exact rationals | LOOPEQ base | LOW |
| S7 | Bochner and curvature above 17/9: row 1812 F:L1893; ledger L85 | Curvature/Bochner methods for (G-k) above 17/9 | agy Neon | 1819 F:L1900 Opus: method only; BLOCH-GAP linearized only | No | G-k rung | LOW |
| S8 | Theorem WELL row 1753 F:L1835; CHIMNEY-WELL row 1783 F:L1864; ledger L86; SU2.md L3, L8 | A beta-uniform frozen-exterior sup-form block gap | WELL Claude Fable 5.2; CHIMNEY agy Neon | 1757 F:L1839 Astra HOLDS; 1786 F:L1867 Opus (CHIMNEY holds; "O1-STEP open for alpha_0 > 3/20") | Lean: WELL `lean/well/WellCert.lean`, row 1763 F:L1845, #print axioms propext, Classical.choice, Quot.sound; CHIMNEY row 1789 F:L1870 | S2 class repair; SW rungs. Scope note: barriers small (1807: planar <= 1.9e-4 beta, chimney <= 0.097 beta); row 1753 "order-one steps are not killed". SU2.md L3 "a REAL SU(2) obstruction" means to sup-form block gaps only | LOW |
| S9 | KL-WALL row 1787 F:L1868; SU2.md L10 | Finite-range RP plus sum-rule duals bounding Y_out(0+) | agy Neon | 1811 F:L1892 Opus: KL-WALL holds after repair; "(G-k) is a PREREQUISITE" FAILS as proved | Exact rationals (python -I), no Lean | S2k KILLED | LOW |
| S10 | S1 rung dropped: row 1814 F:L1895 (direction); pieces 1784/1790 F:L1865/L1871 (detection no-go, method only), 1794/1800, 1805/1809 | Rung S1 of ladder SU2 as a proof target | 1814 gpt-6.2-astra (direction, ARGUED) | Pieces x-prov checked; the drop itself is a judgement after three rows, not an obstruction; no check of the drop | No | SU2.md L7 "S1 DROPPED" | MEDIUM |
| S11 | O1-STEP: SMALL-ALPHA, LB-RHO row 1783 F:L1864; SW-e row 1804 F:L1885 | O1-STEP for alpha_0 <= 3/20; AN-WSTEP for all constants; "every second well needs frustration" | agy Neon; gpt-6.2-astra | 1786 Opus; 1807 Opus WITH CORRECTION (kernel-bond mark not refuted) | Exact rational certificates replayed | SU2 S2, SW-e | LOW |

## 3. Weak side

| ID | Where | Claims to exclude | Author | Check | Comp | Steers | Pri |
|---|---|---|---|---|---|---|---|
| W1 | Row 1847 F:L2099; row 1842 F:L1922; ledger L111-L112, L207; SU2.md L33-L35 | Lowering the weak floor below 2^2800 (2^2881) inside the release's step form | 1847 Claude Fable 5.2; 1842 gpt-6.2-astra | 1847: Grok 4.7 (x-prov) HOLDS for the release step form at R <= 2^28; "actual separation" sentence FAILS. 1842: unchecked (audit A13 "demote") | 1847: Lean elaboration of scratch-edited files, no receipt | Weak work moved to own designs | MEDIUM (rely only on 1847's checked scope; 1842's second block is unchecked) |
| W2 | Row 1470 F:L1553; row 1468 ("certificates above the release floor (count)") | A K-II tool by step certificates | Claude Opus 5.5 | Unchecked; 1675 F:L1757 (Astra) says "'ruled out by cost' overstate rows 1418/1468-1469" | Arithmetic only | Weak-side tool choice | MEDIUM (SCOPE: excludes step-by-step lists, not a uniform symbolic certificate) |
| W3 | FL2 1766 F:L1848; FL3 1793 F:L1874; FL3b 1796 F:L1877; FL3c 1799 F:L1880; ledger L121-L125, L191; SU2.md L9 | Signed coefficient on a full C^2 band; dyadic straight marginal; whole-face kernels and nonlinear means; QC3 fits | gpt-6.2-astra | 1769, 1795, 1798, 1803 (Opus): HOLD; 1769 limits FL2 to the route "ordered coefficient plus uniform remainder"; 1795 "excludes only this map with this readout" | Hand; no Lean | "A new step must lie outside those families" | MEDIUM |
| W4 | Row 1861 F:L1939 | (E3) of row 1859 for the exactly carried readout | Claude Fable 5.2 | 1866 F:L1944 Astra HOLDS; the identification of E3* with uniform STEP-1 FAILS | No | Weak design | LOW |
| W5 | Row 1883 F:L1961 | Row 1860's single-window split (b^0 in [0.7523, 0.7967], above c +- 1/16) | gpt-6.2-astra | 1903 F:L1981 Opus WITH CORRECTION; only 5.8% of the 48-point grid replayed | Yes: interval integer run, not Lean; partial replay | Ternary design 1860 abandoned for CURV-L (row 1895); audit A16 "prove (medium)" | HIGH |
| W6 | Rows 1922 F:L1999, 1926 F:L2003; 1901/1913 F:L1979/L1990; ledger L229; row 1927 F:L2004 ("every weak design on file dead"); row 1920 F:L1997 ("no check queued") | CURV-L as designed: kappa > 44 gives price >= 326700 > 313600 | gpt-6.2-astra (1922); Lemma PC refutation Claude Fable (1901) | 1926 Opus HOLDS (x-prov); 1913 Astra (PC refutation holds) | Lean `ym4d-weak-kappa/RECEIPT-Kernel1922.md`: certificate axioms propext, Classical.choice, Quot.sound; totals no axioms; Wilson-cubic bridge by hand (checked) | Weak side treated as having no live design | MEDIUM (SCOPE, see note N1) |
| W7 | Row 1895 F:L1973 ("no weak-step design reaches beta of order 1 to 10"; "regular set rare below about 10"); audit A10, B4; owner refocus SU2.md L75 ("middle about 1 to 10^4") | Weak steps reaching beta 1 to 10 | Claude Fable 5.2 (direction) | Local exterior-uniform form proved by agy row 1918 F:L1995 Thm 3.1, checked 1919 F:L1996 Opus; broad form unchecked | 1918 Lean `agy-middle/MiddleBandAgy.lean` passes (no axioms) | Where weak effort stops; middle definition | MEDIUM (SCOPE: broad form cited) |
| W8 | Row 1855 F:L1933; SU2.md L45 | One-cell pins fixing the transverse Hessian of the full effective action | gpt-6.2-astra | Unchecked | No | Weak tool design (row 1860) | LOW (dormant) |
| W9 | Rows 1870, 1874, 1878 F:L1948, L1952, L1956 | Operator bound 32/sqrt(y); fixed complex tube; diagonal data for covariance | gpt-6.2-astra | 1877, 1881, 1887 Opus HOLD | Exact replays | Weak designs (audit A15 PROVED) | LOW |
| W10 | Local-certificate (H_y) classes: rows 1953 F:L2030, 1959 F:L2036, 1962 F:L2039, 1963 F:L2040, 1969 F:L2046; ledger L245-L257 | Every (W-par-LF)/(H_y) class with fixed-range head and o(y) remainder; (GD1)+TG+(AREA-TG); marginal matching; (P-GD)+(P-TG)+(P-AR)+matched marginals. Ledger L257: "a returning (H_y) must be global" | Astra (1953, 1959, 1963, 1969); Fable (1962) | 1958, 1960, 1966, 1972 Opus; 1965 Astra: all WITH CORRECTION. 1960 lists NOT excluded: head range growing with y, order-y tails, release-only entry, blocks outside (10), continuous families | 1953: 65 exact decisions; 1959: Lean on the Mac mini rc 0 | Weak return | MEDIUM (SCOPE: "must be global" is the lead's reading) |
| W11 | STEP-1 not an engine: row 1832 F:L1912 (pays <= 0.29 of 20.1 e-folds); row 1864 F:L1942 (weak boxes deconfined); row 1949 brief F:L2026 ("STEP-1 ... already [has] a proved kill test ... (rows 1860, 1927)") | Uniform STEP-1 as the engine of the band | 1832 Claude Fable 5.2; 1864 agy Carbon; 1949 brief: lead | 1832: none; 1864: 1875 Opus WITH CORRECTION (1/log y obstruction conditional on an ARGUED expansion); audit A23/B3: 20.1 e-folds NUMERICAL/RECALLED. I found no row that proves a kill test against STEP-1 in row 1860 (its checked items are design pieces, check 1869) | Two-loop form and e-fold numbers recalled | STEP-1 deprioritised; route choice in row 1949 | HIGH |
| W12 | TERM fails as a port: rows 1825 F:L1906, 1828 F:L1909; SU2.md L20 | An exact common last-scale formula on the purity boxes | gpt-6-luna (reading); Opus | Two-provider agreement on a reading | No | Replaced by TERM-cub (Lean) | LOW |
| W13 | BG-SD-FLOW: row 1835 F:L1915 (stiff kernel widths >= 0.1368, 0.2840, 0.5702); row 1851 F:L1929 ("DEAD for the straight pin at every s ... fails the twin filter"); SU2.md L39; audit 1907 ("UNDECIDED, not dead"); agy row 1918 Thm 3.2 | Straight-pin and stiff signed engine for the band | 1835 gpt-6.2-astra; 1851 Claude Opus 5.5 | 1835 unchecked; 1851 unchecked; 1919 Opus: agy Thm 3.2 does NOT refute it | 1835: numerical SDP widths, no exact certificate for the failure; 1851 relies on the U(1) twin (G1) | BAND rung engine dropped; SU2.md L39 still says "dead" | HIGH |

## 4. Middle architecture

| ID | Where | Claims to exclude | Author | Check | Comp | Steers | Pri |
|---|---|---|---|---|---|---|---|
| M1 | Row 1924 F:L2001 (FB, FB-1, LF, DEPTH, CLOSURE, FREE); ledger L231 | Criteria reading only one-face probes and bounded free-box laws; weak-step classes without a large-field clause | Claude Fable 5.2 | 1925 F:L2002 Astra: HOLD; R1, R2 FAIL as necessity theorems; "ONE complete shape survives" not exhaustive | Lemma FREE: exact check of 223,005 sets (script; no Lean noted) | K1/K2/K3 framing | LOW |
| M2 | Row 1921 F:L1998 | Finite lists of Wilson one-face probes deciding coexistence | gpt-6.2-astra | 1923 F:L2000 Opus HOLDS; 15/4 vs 81/16 excludes only TWIN-sized transitions | 38 exact checks | Middle certificate design | LOW |
| M3 | Rows 1951/1956 F:L2028/L2033; 1957/1964 F:L2034/L2041 | Entry of exact blocking into the literal row-1912 ball; entry as information about Wilson | gpt-6.2-astra | Opus HOLDS / WITH CORRECTION | Exact enumeration | K1 exit repair | LOW |
| M4 | Row 1941 F:L2018 | Staple slope bound as a selective input | gpt-6.2-astra | 1943 F:L2020 Opus: U(1) constant near 1.04 is a float guide; row 1944 proves U(1) slope <= 2 by hand | Float guide only for 1.04 | Staple route | LOW |
| M5 | agy rows 1978-1980 (collar percolation no-go; 1-link Kantorovich-Rubinstein obstruction beta >= 1/4; fat-link route B; flat-vacuum and spanning-tree obstructions) | Several local W_1 and surgery routes | agy Carbon | 1981 (`gap-agy1130-check-astra62.md` L153-L278) Astra: WITH CORRECTION; 1979 Th 2.2 global positive definiteness FAILS; `CruxLadderAgy.lean` "Fails as filed" | agy Lean partly failing | Nothing current | LOW |

## 5. Older crux and K-II rows (1400-1700)

| ID | Where | Claims to exclude | Author | Check | Comp | Steers | Pri |
|---|---|---|---|---|---|---|---|
| K1 | Rows 1544 F:L1627, 1549 F:L1632, 1552 F:L1635; row 1553 | Coarse rules for the Q2 step: entire actions, fixed temporal range, Gram-determinant polynomials, log-cosh | gpt-6.2-astra | 1548, 1551, 1555 Opus HOLD | Bessel recurrences by hand | (K-II) | LOW |
| K2 | Row 1511 F:L1594 | (W) at side 4, beta 23/10; any bound paying a growing prefactor against a lattice-resolution covariance rate | gpt-6.2-astra | 1514 F:L1597 Opus HOLDS; R2: covers bounds whose rate is a valid uniform rate at beta_K | No | Seed routes | LOW |
| K3 | Rows 1475 F:L1558, 1472/1478 F:L1555/L1561 | Class-wide pivot route; pointwise small-field Q2 below 1e4 | gpt-6.2-astra | 1484, 1478 Opus HOLD | No | K-II end class | LOW |
| K4 | Rows 1617-1619 F:L1700-L1702 (LEV-FAIL) | Level form of (VIR-down) | Astra, agy Neon, Fable | 1621, 1622 Opus; one route by three authors, not three checks | No | VIR line | LOW |
| K5 | Row 1641 F:L1724 ((E1) route STOPPED); row 1649 F:L1731 ((T-down) reduces to (K-II), "a judgement from the record, not a theorem") | (E1) and magnetic-deficit routes | Lead records on checks 1639/1640 (both Opus) and 1648 | Neon Theorem 2 (row 1638) checked by 1640: a no-go about inference, "not a failure of (E1) for Wilson" | No | VIR-down line stopped | MEDIUM (stops rest on judgement) |
| K6 | Row 1674 F:L1756 ((N1)-(N7)) | Group-blind, dimension-blind, factor-blind, bulk-lossy, one-level, shrinking-box and symmetry-only arguments | Claude Fable 5.2 | 1680 F:L1762 Astra: N2 "BELIEF only"; N6 FAILS as a class exclusion; N7 FAILS as labelled; others WITH CORRECTION | No | Card filters and direction rows 1706/1707 | MEDIUM |
| K7 | Rows 1703/1705 F:L1785/L1787 | Common-centre estimate (C) and bare-packet coverage (A) | gpt-6.2-astra | 1705 Opus HOLD | No | Orientation measurements | LOW |
| K8 | Row 1712 F:L1794; `RANK.md` L9-L13 | Building the rank bound RK1 as a separate input | Claude Fable 5.2 | 1735 F:L1817 Astra: the equivalence claim FAILS; Theorems 1-4 hold. Ladder on HOLD at (Q2),(Q3) of the unchecked pre-filter | No | RANK ladder held | MEDIUM (hold rests on G1) |
| K9 | Rows 1481/1482, 1487 F:L1570 | Tools of the Alpoge-Claude RH proof as a selective lemma | Fable; Astra | 1487 Opus: x-prov for 1482 only | No | Direction closed (RH strategy rows 1688-1697 later) | LOW |

## 6. Large N

| ID | Where | Claims to exclude | Author | Check | Comp | Steers | Pri |
|---|---|---|---|---|---|---|---|
| N1 | SU2.md L3; README L15; directions 1779 F:L1860, 1781 F:L1862; audit A19; individual obstructions rows 1764 F:L1846 (centre winding), 1761 (multi-cut), 1765 F:L1847 (2D (PS')), 1720-1750 | Large-N ladders LD, PS, THM-T, LANGEVIN as a path to N = 2 ("no bridge from large N to N = 2") | 1779 gpt-6.2-astra; 1781 agy Neon | 1785 F:L1866 Opus checked only the PROVED pieces; "no bridge" is ARGUED; 1771 Opus: winding refutes the all-function Langevin method, not the target; 1776: refutes the 2D transcription only | No | Four ladders parked | HIGH |

## 7. Live line: (M-1r), (BN'), TN, Theorem G-BN

| ID | Where | Claims to exclude | Author | Check | Comp | Steers | Pri |
|---|---|---|---|---|---|---|---|
| L1 | Check row 1983 F:L2060, `gap-direction-fable-check-astra62.md` L148 | LAYER's quenched certificate 3 - beta sigma(R) > 0 at every beta > 1 on large tori for every exterior (sigma(R) >= 3(1 - 5^-j)) | gpt-6.2-astra (new proof inside a check row) | Unchecked ("Not yet cross-checked") | No | Brief 1984 addendum F:L2061; brief 1992 F:L2069 "must not repeat"; check 1993's separation argument | HIGH |
| L2 | Row 1984 F:L2061 (ROT-ND, LIN, NCYC, Theorem A) | Quenched mass from mismatch alone; criteria reading the linear edge at beta >= 1 | Claude Fable 5.2 | 1991 F:L2068 Astra: ROT-ND every-holonomy form FAILS (keep angle conditions); LIN constant-rotation aside FAILS, GAP at equality endpoints; NCYC excludes only a temperature-uniform norm bound | No | SCOPE: brief 1992 F:L2069 cites "ROT-ND, no quenched mass from the mismatch alone; LIN, no criterion that reads the linear edge works at beta >= 1" without the narrowing | MEDIUM |
| L3 | Row 1985 F:L2062 | (a) static whole-slice product or mixture comparisons; (b) non-backtracking path sums with nonnegative per-step weights above 1/5 | gpt-6.2-astra | 1987 F:L2064 Opus HOLDS, 40 of 40 | No | Briefs 1990, 1992 (in scope) | LOW |
| L4 | Row 1990 F:L2067 | Rate certificates whose dynamical input is a finite list of exact conditional expectations | gpt-6.2-astra | 2020-A (`gap-obstructions-check-opus.md` L9-L123) Opus HOLDS; L94-L109 list what is NOT excluded | No | SCOPE: lead's read F:L2067 "leaves only arguments that use transition regularity together with a volume-uniform (multi-scale) mechanism"; 2020-A also leaves Doeblin floors, infinitely many tests, spatial locality, spatial RP, axis rotations, box consistency, the local specification and Dobrushin-Shlosman criteria | MEDIUM |
| L5 | Row 1994 F:L2071 | Sixteen-link budget on (1011/1000, 1.19); frozen sheet; sign-mixture family | gpt-6.2-astra | 1998 F:L2075 Opus HOLDS | No | Brief 2006 (in scope) | LOW |
| L6 | Row 1999 F:L2076 ((9), (14), separate-pair) | Bounded-support IBP fields; centred orbit estimate; separate-pair projection | gpt-6.2-astra | 2000 F:L2077 Opus HOLDS | No | Brief 2006 (in scope) | LOW |
| L7 | Row 2002 F:L2079 | Per-orbit recovery of the neutral source with one common error | gpt-6.2-astra | 2003 F:L2080 Opus: no FAILS; (5) algebraic, not volume-uniform; silent on vertical links of pattern a | No | Brief 2006 (in scope) | LOW |
| L8 | Row 1995 F:L2072 (Theorem OBS, Proposition F2) | Averaging over the middle slice in class C; all-functions gradient contractions | Claude Fable 5.2 | 2004 F:L2081 Astra: OBS holds after a flip-ratio fix; higher-moment extension GAP; F2 holds, ceiling order 1/beta, rules out all-ends TN only for beta >= 2 + 2 sqrt3; 2007 F:L2084: these are frame artefacts, no floor for the invariant hypothesis | Lean `ObsConstants.lean` (constants, no axioms) | Brief 2006 | MEDIUM |
| L9 | GUIDE caps on frame space: row 1992 GUIDE ("(BN') ... fails above 1.19", margin 1.7 at 1.02); row 1995 GUIDE ((7.1) "refuted" at 1.60; window 1.19-1.35) | (BN') above about 1.19; TN (7.1) above about 1.35 | Claude Fable 5.2 | None. 1993: "unbiasedness not shown" for the estimator | Monte Carlo; no exact or Lean replay; no proof weight | Brief of row 1995 F:L2072 ("alive only below about beta 1.19 ... cannot carry the band far"); brief `gap-gbn-astra62.item` ("fails above 1.19"); move from frame space to G-BN | HIGH |
| L10 | Row 2001 F:L2078 | Box(m, kappa) for sides 9-16 and "any route to (BN') through the heat-bath gap with L = 1/(12 gamma^2)" for pattern a | gpt-6.2-astra (GUIDE) | None | Monte Carlo | Brief `gap-m1r51-astra62.item` lists it under "Ruled out" | HIGH |
| L11 | Row 2006 F:L2083 | TN influence-matrix norm > 51/100 (forest completion) and > 1/2 (complete-plaquette staple tests) at 51/50; uniform entrywise majorants | gpt-6.2-astra | Unchecked; 2020-B pending (no section yet in `gap-obstructions-check-opus.md`) | Hand, plus a GUIDE two-replica test | Lead's read "frame-space line at 51/50 exhausted"; brief `gap-gbntool-astra62.item` lists "frame-space response bounds (rows 1992-2006)" as PROVED obstructions | HIGH |
| L12 | Row 2009 F:L2086 ((4), (13)) | Finite Schatten-norm bounds; pointwise score remainders reading only contractible end data | gpt-6.2-astra | 2013 F:L2090 Opus HOLDS | No | Briefs gbn12, gbntool (in scope) | LOW |
| L13 | Row 2014 F:L2091 ((8)-(12), (13)-(16)) | A common pointwise Gamma_2 bound for invariant tests (negative mean on large tori); Kotecky-Preiss with separate absolute six-cycle activities for beta >= 1011/1000 | gpt-6.2-astra | Unchecked ("obstructions used for direction only"); 2020-C pending | No | Brief `gap-gbntool-astra62.item` calls them "PROVED obstruction"; `gap-gbn-fable.md` L130 attacks "stop ... at a proved obstruction of row 2014". Against rule 12 (g): unchecked ones must be marked "unchecked; you may challenge it" | HIGH |
| L14 | Row 2015, `gap-gbntool-astra62.md` L84-L125, L197, L236 | Absolute tail certificates after grouping on bond supports (bounded packets of simple supports); the first pointwise score template (K_i = 0) | gpt-6.2-astra | Unchecked; no RESULT in FINISH yet | No | Not yet cited | LOW (dormant) |
| L15 | Row 1982 F:L2059 | Printed (M-1) (period artifact); its "obstruction for static annealed bounds" | gpt-6.2-astra | Confirmed by check 1983 | No | Repaired target (M-1r) | LOW |
| L16 | Row 2016 F:L2093 (`gap-crux-carbon3.md` L138-L172, Theorem 2.1) | Row 834's nonlinear diamagnetic inequality and quenched nonlinear (DIA) at fixed beta uniformly in volume | agy Carbon | 2018 (`gap-crux-carbon3-check-b-astra62.md` L25-L29, L107) Astra: FAILS as printed; Theorem 2.3 aside FAILS | Python certificates reproduce; normalization wrong | Must not be cited as an obstruction | LOW |

## 8. Notes on scope inflation (the main findings)

N1. **CURV-L "dead" (W6).** The kill line kappa = 43 is where CURV-L's conditional price equals row 1860's conditional price 313,600 (`gap-weak-curv-fable.md` L189; `gap-weak-design-fable.md` L146: "kappa = 43 | 313600: no gain over row 1860"). So kappa > 44 proves "no gain over row 1860", not "no weak step". Row 1883 (W5) then showed row 1860's single-window split FAILS. A CURV-L floor near 3.3e5 (still conditional on PC_V and the interacting return) would be far below y_F > 2^2800. Ledger L229 ("CURV-L as designed is dead") and row 1927 ("every weak design on file dead") read it as a closure.

N2. **CA-FAIL (S1).** SU2.md L75 ("local methods cap near 1.0") and mid-fable L62 ("Every criterion that takes a supremum over the exterior of an arbitrary finite set is false there") are broader than CA-FAIL. CA-FAIL needs a thin set whose exterior pins both slices; Remark FAT (mid-fable L64) and rows 1908/1914 show the whole-block test is not capped by it. The 1.0109 threshold is CITED (FSS), the 0.94 value numerical. The owner's stop of strong-edge work rests on the broader reading.

N3. **Twin gates (G1).** README L20-L25 (owner, 2026-11-29) made the numerical twins guides that "never accept or reject a step". The crux card still states gate item 2 (L47), the twin test (L53) and pre-filter (Q3) (L55) as filters. The RANK ladder is on HOLD at (Q2),(Q3); check 1977 C2 uses "fails Q3"; row 1851 killed BG-SD-FLOW with the U(1) twin.

N4. **Unchecked obstructions cited as PROVED in a live brief (L13, L11).** `gap-gbntool-astra62.item` lists row 2014 and rows 1992-2006 as "PROVED obstruction". Row 2014 says itself "not cross-checked - obstructions used for direction only". Rule 12 (g) asks briefs to mark these "unchecked; you may challenge it".

N5. **GUIDE results used to rule out (L9, L10).** Brief `gap-m1r51-astra62.item` lists row 2001's Monte Carlo under "Ruled out"; row 1995's brief and `gap-gbn-astra62.item` cap (BN') at about 1.19 from a GUIDE. The owner rule (README L20-L25) says a guide never stops a lane.

N6. **Lead summaries broader than checks (L4, W10, G7, L2).** Row 1990's read "leaves only transition regularity with a multi-scale mechanism" (check 2020-A lists more); ledger L257 "a returning (H_y) must be global" (check 1960 lists non-global escapes); row 1949's brief "three statements that row 1947 leaves" (check 1950: FAILS as necessity); brief 1992's ROT-ND and LIN wording (check 1991 narrowed both).

N7. **"Proved kill test" against STEP-1 (W11).** Row 1949's brief F:L2026 says STEP-1 "already [has] a proved kill test" from row 1860. I found no such proved kill test in row 1860 or its check 1869; the STEP-1 "not an engine" reading rests on ARGUED e-fold arithmetic with recalled two-loop values (rows 1832, 1864; audit A23, B3).

## 9. Counts

- Total IDs: 64 (G1-G9, S1-S11, W1-W13, M1-M5, K1-K9, N1, L1-L16). Counted by script over the table rows.
- HIGH: 12. MEDIUM: 18. LOW: 34, of which 3 are dormant unchecked items (S4 count part, W8, L14); they become HIGH when a brief cites them.

MEDIUM list: G2, G4, G5, G8, S1, S10, W1, W2, W3, W6, W7, W10, K5, K6, K8, L2, L4, L8.

## 10. HIGH items by author provider (re-check must use a different provider)

Claude-written (re-check on OpenAI or agy):
- G1: numerical twin gates in the crux card (lead card, Opus; K7 rule from Fable row 1818).
- S2: Lemma FLOOR (row 1858, Fable) and the 0.5-0.55 local cap it supports.
- S5: row 1867 family verdicts F1-F12 (Fable).
- W11: STEP-1 "not an engine" (row 1832, Fable) and the row 1949 brief's "proved kill test" claim (lead).
- L9: GUIDE caps on (BN') at 1.19 and (7.1) at 1.35 (rows 1992, 1995, Fable).
- W13 (part): BG-SD-FLOW "dead for the straight pin" via the U(1) twin (row 1851, Opus).

OpenAI-written (re-check on Claude or agy):
- W5: row 1883, row 1860's single-window split fails (Astra; interval run not in Lean, 5.8% replayed).
- W13 (part): row 1835 stiff-kernel SDP widths (Astra; numerical).
- L1: LAYER quenched certificate fails for beta > 1 (check row 1983, Astra).
- L10: row 2001 GUIDE, Box(m, kappa) and heat-bath route "dead" (Astra).
- L11: row 2006 TN influence-matrix obstructions (Astra; check 2020-B by Opus pending).
- L13: row 2014 Gamma_2 and KP obstructions (Astra; check 2020-C by Opus pending).

Mixed or agy-written:
- N1: large-N parking, "no bridge from large N to N = 2" (row 1779 Astra and row 1781 agy Neon; re-check on Claude).
- No HIGH item is agy-only.

RESULT: 64 obstructions inventoried (12 HIGH, 18 MEDIUM, 34 LOW); the HIGH items are unchecked or numerically based closures that still steer: twin gates in the crux card (G1), the 0.5-0.55 local cap and Lemma FLOOR (S2), row 1867's family verdicts (S5), STEP-1 not an engine (W11), the 1860 single-window failure (W5), BG-SD-FLOW (W13), LAYER (L1), GUIDE caps on frame space (L9, L10), rows 2006 and 2014 (L11, L13; Opus check 2020 B and C pending), and large-N parking (N1); the largest scope inflations are CURV-L "dead" (relative to a design that itself failed), CA-FAIL as a cap near 1.0, and unchecked row-2014 obstructions labelled PROVED in the live brief gap-gbntool-astra62.item.
