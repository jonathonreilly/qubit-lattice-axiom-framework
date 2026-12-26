# Referee report on the frozen file `attack-as-read.md`

(Referee 19, a fresh subagent that had not seen the author's reasoning, asked to read the whole of attack.md as a hostile expert. Report as received, 23 December 2026.)

## VERDICT

| Claim | Verdict |
|---|---|
| Theorem A | proved as written |
| Theorems 1, 2, 3 and the Corollary | proved as written |
| Theorem 4 (with Theorem B behind it) | proved as written in Section 16; the summary in Section 0 claims more |
| Theorem 5 | proved as written in Section 16; the summary in Section 0 claims more |
| Theorem 6 (Appendix C, including C.8) | proved as written |
| Theorem 7 | proved as written |
| Propositions B.3, B.5 | proved as written |

I went through every proof in Section 16 twice, the second time re-deriving the estimates again from the statements.

## THE FIRST STEP THAT DOES NOT HOLD

I found none in any proof. The first sentence of the file that no proof covers is in the summary, line 29 (point 1 of the next section).

**Most delicate step: Lemma A.4 together with Proposition A.5 (iii), (v), (vi).** Theorem A rests on it, and through Theorem A so do Theorems 2 and 3. Proposition B.3 repeats the argument.
- The gain exists only because Q is of size log N, while the bound on R(Q,Q̄) grows only like log N rather than (log N)².
- It holds for three reasons:
  - DB = 0 and D⁴B = 0 at the origin, so on the right only the pairings (12)(34) and (14)(23) survive.
  - The four partitions refining {12}{34} are the only part of D⁴𝖶 not controlled by ‖T‖². They sum to |Σ_i(X(u_iJ_1)X(ū_iJ_2)+H_2(u_iJ_1,ū_iJ_2))|² ≥ 0, which has the helpful sign because the j_e are real.
  - The other eleven partitions are bounded by (6β²+4β^{3/2}+β)‖T‖², and ‖T‖² and the sum of minima are both ≤ C(1+log N).

**Next most delicate:**
- **The first-order shift in Theorem 3.** Propositions 5.1 and 6.1 bound the same 𝖹 with the same α_Y and λ_Y(N). Lemmas 3.5 and 3.6 make α_Y independent of the twist, the circle length and the transverse size. The boxes tested in 7.2 are exactly those covered (n_0, n_1 ∈ {a,2a}, Y ∈ 𝒴).
- **Step (5) of Proposition B.4.** It holds because ρ(c'*σ)/ρ(σ) has expectation 1, and K is chosen before s.

## FURTHER ERRORS OR GAPS, in order of severity

None of these touches a proof.

1. **Lines 29 and 31: "for every volume" is not proved.** The same claim is in lines 1298 and 1304 ("for every volume", "whatever the volume").
   - Theorems 4 and 5 need longitudinal sides in 2sN with an integer s ≥ s(β_M), and then give (log 4)/s.
   - For a side 2p with p a prime above s(β_M), only (log 4)/p follows, which tends to 0. For odd sides, or sides below 2s(β_M), nothing follows.
   - I see no easy extension, because the chessboard estimate needs equal cells.
   - Repair: write "uniformly in the volume, for longitudinal sides that are multiples of a fixed length 2s(β_M)". Line 829 already says this.

2. **Line 251: "F(L) ~ 2 log(1/g²(L)) + c for SU(2)" has the wrong coefficient.**
   - The flat set has codimension 9n⁴ with one twist and 9n⁴−3 without. The region near the central flat connections adds a logarithm.
   - So F = (3/2) log(1/g²) + log log(1/g²) + O(1).
   - My Monte Carlo on the one-site torus gives dF/dlog β = 1.62, 1.572(8), 1.550(17) at β = 10², 10⁴, 10⁸. The formula predicts 3/2 + 1/log β = 1.72, 1.61, 1.554.

3. **Line 173: "free Maxwell neutral trace about 0.022 at aspect one, about 0.5 at time n/2" counts only the lowest level.** The full trace is 0.0265 at t = n and 1.68 at t = n/2.

## MINOR POINTS

1. Line 29: "every state not invariant under the transverse gauge rotations" should read "every state orthogonal to all invariant states". A small charged admixture to the vacuum is not invariant but costs almost nothing.
2. Line 35: the finite volume loop bound needs k ≥ 1, T ≤ N_μ/2 and R ≤ N_ν/2, as in Theorem 6 (b).
3. Line 36: "with the same constants, for SU(N)" is true only for σ. By C.8 the prefactors change: 3 for 2, 2δ for 3, and (3δ²)^{T/L} for 8^{T/L}.
4. Line 83: the bound dΦ/dβ ≤ CΦ log(e/Φ) cannot hold uniformly in β. At fixed D, Φ_D passes e (line 173 itself gives ≥ 16.6), and there the right side is ≤ 0. It should be asked only for Φ_D ≤ 1.

## WHAT I CHECKED

**By hand**
- All of Section 16, including constants, order of quantifiers, trace class and positivity, and the range of each correlation inequality.
- Section 0 against Section 16, and the logs where they can be checked without the author's other files.
- The main term of Theorem 3 at small β_M. With r = I_2(β_M)/I_1(β_M), direct expansion gives the shift −𝖽r⁴|Y|nNϖ. Formula (3.2) gives α_Y = 2𝖽r⁴, so −½α_Y|Y|nNϖ agrees, including the factor ½.

**By my own programs** (about 4 minutes of computing in total)

| Test | Result | Control |
|---|---|---|
| Replay of all numerical inductions (1.2, Theorem 1, 2.2, 2.3, 3.1, 3.2, 6.5, 7.3, C.2–C.7), d = 3, 4 | 540,574 checks, 0 violations | eight single constants lowered by 1–30 %: each produces violations |
| Identity in Step 1 of Lemma A.4 by quadrature, 11 cases, pinned spins, two weights | differences ≤ 1.8e-10 | wrong J index: mismatch 2.7 and 21 |
| Lemma A.2, exact, cycles of 3–8 sites | 3,344 cases, 0 violations | constant 0.15 instead of 12: 303 violations |
| Lemma 3.5, exact, 24-element subgroup of SU(2), b = 1 | dependence on the existing twist 2.1e-2, 4.9e-3, 1.1e-3 for 2, 3, 4 sites (fewer twists at 4) | ordered regime b = 6: 0.49 |
| Lemmas 1.2, C.1, C.5, C.6 (a), exact Z_2, Z_3, Z_4, d = 3, slices 2×2 | 47,438 checks, 0 violations; C.1 (c) is attained | exponent in C.5 (b) doubled: 2,055 of 2,072 fail |
| Proposition C.4 and Theorem 6 (b) end to end, exact Z_2, d = 3, from boxes that pass the test | 60 coupling triples, 2,352 checks, 0 violations; 837 boxes skipped for precision | exponent of C.4 times 1.5: 115 of 959 fail |

- A first run of the Z_2 test showed one apparent violation. It was cancellation error at 1e-16 and disappeared when the odd part was computed by projection.
- Several bounds have large slack in these small systems, so the tests support the proofs but do not replace them.
- Numbers in the logs that I reproduced:
  - the curvatures and flow times of lines 1294–1295 (10.64, 11.13, 11.12, 11.09 β_M; growth 26.2 %);
  - the Migdal–Kadanoff drop of about 0.251;
  - the 7β^{1/2} of line 1305.

## WHAT I DID NOT CHECK

- The rows and files of "the record", the Lean files, and the tests of the author and earlier referees.
- Literature cited only in comments, including the priority and novelty statements ([OA], Liu, Borgs–Seiler, Forsström–Viklund, van Enter–Shlosman and others).
- The constant 30 mentioned in C.9, which the author has not written out.
- The heuristic parts of Sections 6 and 9–13 that depend on definitions in the record.
- I am a language model, like the earlier referees, so shared blind spots are possible. A human expert should read Lemma A.4 and Proposition A.5 first.

I changed no file of the author. My programs are in `(SSD)/Mac Storage/Work/Codex/ym4d/opus-free-c/work/referee19/scratch/`: `constants.py`, `fourth.c`, `fourth_ctrl.c`, `bondcov.py`, `zn3.c`, `overlap35.c`, `area_z2.c`, `logs_check.py`, `flow16.c`, `twist1.c`, `mk.py`.
