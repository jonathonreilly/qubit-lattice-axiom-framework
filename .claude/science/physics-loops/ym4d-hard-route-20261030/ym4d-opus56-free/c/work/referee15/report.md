# Referee report on Lemmas C.1 - C.3 and Proposition C.4 (narrow)

(Referee 15: fresh subagent, read `referee15/text.md`, that is Section 1.1-1.3 with Theorem 1 and C.1-C.4 of version 8 with the new inductive proof of C.4. The mention of the Lean files had been taken out. Final message of the referee, saved without changes of content.)

**Verdict:** The proof is correct as written, in d = 4 and in d = 3. I found no step that does not follow. This covers Section 1, Lemmas C.1, C.2 and C.3, and Proposition C.4.

## Fatal errors
None.

## Gaps
None.

## Minor points (none affects the proof; line numbers of text.md)
1. **Theorem 1, l.18.** "Volume-uniform gap" is imprecise. The proof (l.45) gives λ_1/λ_0 <= (50ε)^{1/n_i} only for slices with sides 2^{k+1}n_j. Section C does not use the gap statement.
2. **Setting l.7-11 against C.1 l.49.** The Setting fixes a three-parameter family (β_L, β_M, β_T). C.1 says the twist plane is no restriction "since the couplings are arbitrary". Renaming the plane (0,2) to (0,1) leaves that family. This is harmless, because no proof uses more than β_{μν} >= 0, but the Setting should say so.
3. **Statement of C.4.** The hypotheses (ε(n) <= 1/100, 50ε(n) <= q <= 1/2, q > 0) stand only at l.15 and l.87. If ε(n) = 0, then q = 50ε(n) is not allowed and σ_{01} is infinite. That case is trivial (let q → 0).
4. **C.4 (i), case m = k.** Here B' = [k,k-1;p',p'], so its first exponent is the larger one. The induction hypothesis is needed for ordered pairs, i.e. in the exchanged form, although the text has just said "let m >= k". It is legitimate, because the twist, ε(n) and C.3 are symmetric under 0↔1. One sentence is missing.
5. **C.3 (a), (b) and C.4 (ii).** The hypothesis u <= 1/100 of C.2 is never verified aloud. It holds:
   - x_{k-1} <= 0.02q_{k-1} <= 1/100, with equality possible only for k = 1, q = 1/2.
   - x_m <= 0.001 for m >= k.
   - y_{m-1} <= 1/100, and y_p <= 0.001/4 for p >= m.
6. **Closing remark, l.128.** It is not literally true that all smaller transverse sides come from (i). The start boxes [1,1;2,2] and [1,1;3,3] come from C.3 (a) and (c), and C.3 (c) itself doubles transverse sides (for d_1). The e^{-c'√A} statement is heuristic. None of this is used.
7. **Wording.** "This is more than the claim" (l.120) should be "stronger than". The symbols x_m, y_p, v_p hide their dependence on k and m.
8. **Constants.** None is wrong.
   - The tight place is the start at p = 3: 0.54·0.0041·4 = 0.008856 against 0.01.
   - Step (ii) really gives about 0.0024Q, not 0.0075Q, because y_{k+m-1} is never the extremal y_m with m = k.

## What I re-derived by hand
- **Lemma 1.2.** Its largest argument anywhere is 8.2ε <= 0.082. Elsewhere: y'_{p-1} <= 0.005 in C.3 (c); 6·10^{-5}, 0.001 and 0.0041 at the three start boxes.
- **C.3 (a).** N = [k,m;m,m] with 𝓓 = {1,...,d-1}. For m = k-1 the numbers are exactly those in ε(2^{k-1}n) with i >= 1.
- **C.3 (b).** d_2[k,m;m-1,m] and d_3[k,m;m,m-1] are the i = 2, 3 entries of x_{m-1}, and m-1 >= k-1.
- **C.3 (c).** It uses (b) for (k,m+1), where m+1 >= k. The lowest index used is p-1 = m, which is the allowed end of the range.
- **C.4 (i).** E_1B' = [k,m;p',p']. It needs p' >= m (from C.3 (c)) and p' <= k+m (induction range), and both hold. The bound 4^{p'-m}q_{m-1} <= 4 holds for all m >= 2.
- **C.4 (ii).** C.1 (d) is applied to [k,m;p'-1,p'] and then [k,m;p'+1,p'-1]. The index p'-1 = k+m-1 >= m is an equality for k = 1, again the allowed end. Also q_{k+m-1} = Q exactly.
- **d = 3.** C.3 (a) uses f = 2 and (b) uses f = 1. C.3 (c) gives v_{p+1} <= 2v_p + 0.001q_p. Step (ii) gives (3·2.7·10^{-4} + 0.001)Q.

## Machine checks
- **Constants.** All pass in exact rational arithmetic.
- **Replay.** I replayed the proof with explicit box indices and every hypothesis asserted, for all ordered pairs with k+m <= 12 and all p, in d = 3 and 4. It passes. Ten deliberately wrong variants are all rejected, including p <= k+m+2, 0.0039 for 0.0041, a shifted index in C.1 (d), and dropping the exchanged case.

## Attempts to refute C.4
- **Numbers compatible with the lemmas.** From ε(n) = q/50 I applied 1.2, 1.3 and C.1 in every possible way (box exponents up to 7 in d = 4, up to 9 in d = 3; seven values of q from 1/2 to 10^{-8}).
  - The best resulting bound on o(B) is at most 0.845 of the claim in d = 4 and 0.104 in d = 3, both at p = 3, k = m = 1. No such counterexample exists in this range.
  - For p = k+m+2 in d = 4 the lemmas give only 3.4 times the claim, so the stated range of p is sharp for this method.
- **Operator identities.** Z and Z^{tw} agree with the trace formulas in every direction I could build, [T_0,C_1] = 0, and T >= 0. Tested by brute force for Z_2, Z_4 and Q_8 with sides 1 to 4 (non-abelian Q_8 only sides 1 and 2, d = 4 for Q_8 only on one- and two-site tori).
- **Interacting Z_2, d = 3, exact.** 78,520 inequality checks and no violation. C.4 was tested for k+m <= 3 and all p; the largest o/claim is 0.020. One coupling was also tested at [2,2;2].
- **Interacting d = 4.** No violation in either test: 50,777 checks for a product of interacting 3D theories, including C.4 for k+m <= 3 (largest o/claim 0.040); 18,813 checks of the lemmas for Z_2 coupled in all planes, on small boxes.
- **SU(2) with β_M = 0, exactly solvable.** 180 theories, k, m <= 5, all p. The largest o/claim is 0.040 in d = 4 and 0.020 in d = 3.
- **Non-abelian one-site slices** (Q_8, binary tetrahedral and octahedral groups). 9,099 checks of 1.2 and C.1, no violation.

Early versions of my Z_2 program printed "violations". They were rounding and underflow in my code; the same seeds are clean after the fix. The models sit far below the claimed bounds, so they test the structure and indexing. The constants rest on the exact arithmetic, the replay and the lemma-only bound.

## Not checked
- No proof-assistant verification. For k+m > 12 I rely on the hand derivation.
- No numerical test of interacting SU(2) itself, only finite subgroups and the solvable case.
- C.4 was not tested numerically in a d = 4 theory coupled in all planes.
- Whether ε(n) <= 1/100 ever holds at a coupling of interest; the text assumes it.
- The heuristic part of l.128, novelty, literature, and consequences for Wilson loops.

Files of the referee: `work/referee15/scratch` (main ones `constants.py`, `replay.py`, `mutate.py`, `fixpoint.py`, `z2chain.c`, `su2_2d.py`, `brute.c`).
