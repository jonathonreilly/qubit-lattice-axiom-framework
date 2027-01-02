# Referee report on section 2b of `work/attack-before-referee2.md`

I derived every proof again and checked signs, counts and constants with my own code (`flatvac.py`, `t1` to `t8` in this directory; at most 175 MB). The theorems are sound. The summary and the RESULT line claim more than they prove.

## Verdicts

| item | verdict |
|---|---|
| Lemma 6 | correct |
| Theorem 6 (a) | correct after a small repair: "on every closed slice" → "on T³" (a pseudoscalar has no constant mode on a non-orientable slice) |
| (b) | correct; one hypothesis should be stated (finding 7) |
| (c) | correct; E_0(+,+,+) = 1.9374/r, E_0(+,−,−) = −1.2042/r, confirmed by an independent mode sum (`t8`) |
| (d) | correct after a repair (finding 5) |
| (e) | correct if nothing massless is charged under G; otherwise false (finding 1) |
| Theorem 7 (i), (ii), (iii), (iv) | all correct, constants included |

**RESULT line:** not justified as worded. The U(1) clause is proved; three other clauses are not (findings 1, 2, 4).

**First step that does not follow:** Theorem 6(d), "for free Weyl fields … the vacuum is exactly threefold", stated for any finite gauge group (finding 5). **First failure with weight:** "What this changes", item 3: bounded K plus "a massless limit is free" "would give the gap" (finding 1).

## Findings, by importance

**1. "Leaves only interacting massless worlds" is false on all orientable flat slices, and unproved in general.**
*Place:* RESULT; section 0, items 3 and 6; 2b, "What this changes", item 3; last row of the table; section 6; Log ("every free massless world has several"). Section 10 itself says that the list (a)–(e) is not a classification.
*Counterexample:* three photons with S_4 gauged, U(1)³⋊S_4, S_4 the Weyl group of SU(4) acting on its coroot lattice. With R_γ the rotation part of γ and F a fundamental domain,

    E_0(ρ) = −(1/2π²) Σ_{γ≠1} χ(ρ(γ)) (tr R_γ − 1) ∫_F |γx−x|^{−4} d³x .

On S_4, −1 ≤ χ ≤ 3, and χ = 3 only at 1. Translations have weight +2, half-turns −2. So on 𝓣 and 𝓦 the minimum is reached exactly when translations go to 1 and half-turn elements to double transpositions. This is one class of ρ on each slice, and its flat fields are connected. Hence there is *one* vacuum on every torus, on 𝓣 and on 𝓦, at every shape. The other three orientable flat slices also show one vacuum (numerically, three shapes each, `t2`). By Lemma 6 this free photon world has readings with bounded K on all of them.
*Repair:* add the slice (Klein bottle)×S¹, glued by (x_1,x_2,x_3) → (x_1+r,−x_2,x_3). A glide has tr R − 1 = 0, so E_0(ρ) is smallest at ρ = 1 for every gauged finite group D. There Tor H² = Z_2^N gives at least two D-orbits of flat bundles. So every U(1)^N⋊D has at least two vacua, at every shape, if the reflection acts on the photons as ±1 and does not exchange them. Without this, write "leaves worlds that are not on the list (a)–(e)".

**2. The half-turn slice does not see every photon.**
*Place:* RESULT ("a photon has at least four vacua … excludes it"); section 0A; (14), "false for every photon with massive charges" (also at the end of section 0); Remark 2; section 6.
*Reason:* this contradicts item 4 ("A trap"). A photon with gauged charge conjugation has one vacuum on 𝓣, bounded K, and Z_z/Z_0 independent of r (0.46 at e² = 2π, T = r; `t4`). It satisfies all three forms of (14). For SU(2) this is a natural case: a photon with unbroken group Pin(2), the normaliser of the torus. The "next step" of the RESULT line would not exclude it.
*Repair:* add "whose charge conjugation is not gauged", or use the *quarter-turn slice* (x_1,x_2,x_3) → (−x_2,x_1,x_3+r), H_1 = Z⊕Z_2. Its odd screws have tr R − 1 = 0, so ρ(g) = ±1 have equal energies, and one photon has at least two vacua, with or without gauged C, at every shape. Step 1 of Theorem 7 carries over (parity checked, `t7`), with log 2 in place of log 4. The price: for SU(2) the twist z(a) = z(b) = 1 has no flat connection there.

**3. (14) is not "weaker than the gap".**
*Place:* sections 0 (item 3 and the end), 2b (heading of the target), 8 (item 5).
*Reason:* a deconfined Z_2 phase has a gap on R⁴ and exponentially split vacua on 𝓣. It violates (14), as the last paragraph of 2b says itself. So the gap implies neither (14) nor bounded K on closed slices.
*Repair:* "weaker than a gap together with one vacuum on every closed flat slice".

**4. "… because for SU(2) only K ≤ C_εr^{3+ε} is known where o(r) is needed."**
*Place:* RESULT; also the last item of section 10.
*Reason:* on 𝓣_r even this bound is only ARGUED (2b and section 10 say so). And o(r) would not give the gap: Goldstone bosons (2 log ρr² in the note's own list), massless QED (section 10) and the photon of finding 2 all have K = o(r). Section 10 omits the step from o(r) to bounded K.

**5. Theorem 6(d) needs four repairs.**
- "Exactly threefold" holds for the gauge group {1,(−1)^F} only. For one doublet of Weyl fields (N_W = 2) with gauge group Dic_3 ⊂ SU(2) (order 12), the three-fold torus with n = m has one vacuum: holonomy angles (120°,120°,180°), energy −0.4305/r against −0.3447/r for the three sign sectors (`t3`).
- "Exactly" also needs that σ(v_3) = −1 lies below σ(v_3) = +1. True, but not in the proof: the difference is (2V/π²)Σ_{k odd}Σ_uσ(u)(u²+k²h²)^{−2} > 0, by Poisson's formula in the plane.
- For larger gauge groups only the shear argument remains, and the crossing need not lie at a lattice shape. For the binary icosahedral group it lies at s = 0.44767 and 0.45866. So K_0 must be locally bounded in the shape; "(Here K_0 may depend on the shape of the slice)" is too weak.
- "This is the case in every bosonic lattice theory …" is not proved. Make it a hypothesis or label it ARGUED. Item 2 ("does not exist") and section 9, item 6, inherit this.

**6. "This form is the gap itself" (2b, item 3, bracket) is false.**
At fixed r and A → ∞ a gapped theory also has δ(r) ≥ Σ_{k_3}e^{−rE(k_3)} ∝ A. So a bound uniform in A fails in every theory with a particle. Drop the sentence.

**7. Smaller points.**
- (b), "without L and H": the half-turn must act on the emergent photon without C. Reflection positivity in directions 1 and 2 gives this, but that is part of H.
- Section 8, item 2: W particles do not split the four vacua. The holonomies ±1 are central and W has even charge; only magnetic charges split them.
- Remark 1: Theorem 7 does not close the gap in Proposition 4, which is about tori.
- Corollary 2, "must use all five": for L this is proved with S_∞ on tori only. Finding 1 supplies a free example for the orientable slices.
- Lemma 6: section 1 already assumes a simple vacuum; let Ω be *a* ground state. The converse needs δ(t) < ∞ for all t > 0.
- Section 0, item 2: "K grows like 2Mr" is a lower bound, and ARGUED.

## What I checked in the proofs

- *Lemma 6:* e^{−K} ≤ p_t, Birkhoff–Hopf, Theorem 1(b),(c): applied correctly.
- *6(b):* flat torsion bundles, isometry, p ≥ log|T|; torsion of all ten flat 3-manifolds (`t1`). Freed–Moore–Segal say what is claimed.
- *6(d):* the positivity argument holds for larger G too; centralisers only change constants.
- *Theorem 7, step 1:* ∂(D×S¹) = 2(a×S¹), odd crossing number, |γx−x|_1 ≥ n. Own code for n = 3, 4, 5 and twists along a, b and both: parity always odd with the twist, no odd loop shorter than n (`t5`).
- *Step 2:* four cubes per plaquette; (13). Ginibre's inequality applies to cos(m·θ), m integer, on any cubical complex (θ = α−β, θ′ = α+β makes every term a square). Amos' bound tested numerically.
- *Steps 3 to 5:* X = 7.18 at n = 3, β = 100; the constants 16/7, 83, 14, 42β hold (`t6`). Step 5 silently uses Z_z > 0, which is true. At β = 100, (iv) is empty for n < 12.

Not checked: S3 and other statements of the record; positivity of the free Weyl field (cited); the simulation.

## A RESULT line that would be justified

"PARTIAL (on the flat slice glued after a half-turn the vacuum of a photon whose charge conjugation is not gauged is at least fourfold, so a bound on K at all sizes, for any complete commuting readings, excludes it, while on flat tori it says nothing; in lattice U(1) at β ≥ 100, K_n ≥ 2n(β/16−4) − O(log n) and p ≥ log 4 − o(1); such a bound on closed flat slices, locally uniform in the shape, also excludes Goldstone bosons, massless fermions whose parity lies in a finite gauge group, and O(2) photons; interacting fixed points and free photons with larger gauged discrete groups are left) — not proved for SU(2), and not sufficient for the gap; next step: …"
