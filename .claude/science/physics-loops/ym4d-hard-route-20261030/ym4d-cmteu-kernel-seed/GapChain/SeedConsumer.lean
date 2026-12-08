import GapChain.Offset
import GapChain.CubicSeed
import GapChain.SeedStatement
import GapChain.SeedContraction

/-!
# The consumer of the SU(2) seed (row 2344): Reduction R-E of row 2214 in the kernel

`SeedSA L M g₀ r` (file `SeedStatement.lean`) says that the entrance
`16 log Z((r L^k)⁴) − log Z((2 r L^k)⁴) ≤ 1/100` holds at infinitely many cutoffs `k`.
This file proves that the seed gives the conclusion of
`Offset.su2_fixed_observable_gap_of_infinite_passing` at the side `ℓ = 2^15 r`.

The chain at one cutoff, with `D = r L^k` and `β = betaAt L M k g₀ > 0`:
* `cubicDefect_of_Phi2`: `Phi2 β D ≤ 1/100 → cubicDefect β 512 (64 D) ≤ 511·3/20`
  (row 2080 (1) and P1 of row 2214; proved in `SeedContraction.lean`);
* `purity_of_cubicDefect`: `cubicDefect β 512 n ≤ 511·3/20 → 457/625 ≤ purity` on every
  cube of side `512 n`, at `u = side / 512 = n` (P5, P6 of row 2214);
* `passing_of_entrance`: the two together (membership in `PurIo.passingCutoffs`).

The transfer operator, the Peter–Weyl trace and the continuum witnesses are those of Ethan
Sussman and Levent Alpoge, with Claude and Codex as authors of their text. The hand
reduction is row 2214 (Claude Opus 5.5); the contraction is row 2080 (Codex gpt-6.2-astra),
checked in row 2206.
-/

set_option autoImplicit false
set_option Elab.async false
noncomputable section

open Filter Set YangMills YangMills.Construction
open TransferOperators SpinHarmonics SeparatedTuples LimitTheorem
open GapChain.Stage3
open GapChain.Wilson (Dir Sides)

namespace GapChain.KernelSeed

open Stage4 (sectorMoment)
open Wilson.Assembly (torusData)

/-- `Phi2` is the cubic defect `phi` of the Wilson torus data. -/
theorem phi_eq_Phi2 {β : ℝ} (hβ : 0 < β) {D : ℕ} (hD : 3 ≤ D) :
    (torusData β hβ).phi D = Phi2 β D := by
  unfold TorusData.phi Phi2
  rw [CubicSeed.cubicWeight_eq hβ hD, CubicSeed.cubicWeight_eq hβ (by omega : 3 ≤ 2 * D)]

/-- `Phi2` is the record's cubic defect at ratio 2 (`CubicSeed.cubicDefect`). -/
theorem Phi2_eq_cubicDefect (β : ℝ) (D : ℕ) : Phi2 β D = CubicSeed.cubicDefect β 2 D := by
  unfold Phi2 CubicSeed.cubicDefect
  norm_num

/-- At positive coupling and side at least three the defect is nonnegative, so the
threshold `1/100` is a two-sided condition. -/
theorem Phi2_nonneg {β : ℝ} (hβ : 0 < β) {D : ℕ} (hD : 3 ≤ D) : 0 ≤ Phi2 β D := by
  rw [← phi_eq_Phi2 hβ hD]
  exact (torusData β hβ).phi_nonneg hD

/-- Row 2080 (1) with P1 of row 2214: six doublings carry the entrance at side `D` to the
`Q = 512` cubic defect at side `64 D`. -/
theorem cubicDefect_of_Phi2 {β : ℝ} (hβ : 0 < β) {D : ℕ} (hD : 3 ≤ D)
    (h : Phi2 β D ≤ 1 / 100) : CubicSeed.cubicDefect β 512 (64 * D) ≤ 511 * 3 / 20 := by
  rw [← CubicSeed.phiQ_eq hβ (by norm_num : 1 ≤ 512) (by omega : 3 ≤ 64 * D)]
  exact (torusData β hβ).phiQ512_of_phi hD (by rwa [phi_eq_Phi2 hβ hD])

theorem exp_three_tenths : Real.exp (3 / 20) ^ 2 ≤ 625 / 457 := by
  have ht := Real.add_one_le_exp (-(3 / 40 : ℝ))
  rw [Real.exp_neg] at ht
  have hu := mul_le_mul_of_nonneg_left ht (Real.exp_pos (3 / 40)).le
  rw [mul_inv_cancel₀ (Real.exp_pos (3 / 40)).ne'] at hu
  have h1 : Real.exp (3 / 40) ≤ 40 / 37 := by linarith
  have e : Real.exp (3 / 20) = Real.exp (3 / 40) ^ 2 := by
    rw [sq, ← Real.exp_add]
    norm_num
  have h2 : Real.exp (3 / 40) ^ 4 ≤ (40 / 37 : ℝ) ^ 4 :=
    pow_le_pow_left₀ (Real.exp_pos _).le h1 4
  rw [e, ← pow_mul]
  exact h2.trans (by norm_num)

/-- P5 and P6 of row 2214: the `Q = 512` cubic defect at side `n` pays the purity test on
every cube of side `512 n`, at the time `side / 512 = n`. -/
theorem purity_of_cubicDefect (Γ : CubicPeriodSublattice) {β : ℝ} (hβ : 0 < β) {n : ℕ}
    (hn : 3 ≤ n) (hside : Γ.side = 512 * n)
    (h : CubicSeed.cubicDefect β 512 n ≤ 511 * 3 / 20) :
    457 / 625 ≤ purity Γ β (Γ.side / 512) := by
  have hd : 4 ∣ Γ.side := ⟨128 * n, by rw [hside]; ring⟩
  have hs : 3 ≤ Γ.side := by omega
  have hu : Γ.side / 512 = n := by
    rw [hside]
    exact Nat.mul_div_cancel_left n (by norm_num)
  rw [hu]
  have hphi := (torusData β hβ).thermal_le_phiQ (q := 512) (by norm_num) hn
  rw [CubicSeed.phiQ_eq hβ (by norm_num) hn, ← hside] at hphi
  have hθ0 := ((torusData β hβ).spectrum (cube Γ.side)).thermal_nonneg n
  have hlog : Real.log (1 + ((torusData β hβ).spectrum (cube Γ.side)).thermal n) ≤ 3 / 20 := by
    push_cast at hphi
    linarith
  have hexp : 1 + ((torusData β hβ).spectrum (cube Γ.side)).thermal n ≤ Real.exp (3 / 20) := by
    have := Real.exp_le_exp.mpr hlog
    rwa [Real.exp_log (by linarith)] at this
  have htail := CubicSeed.neutralTail_of_wilsonThermal Γ hβ hd hs hn le_rfl
  have hM := (Stage4.neutralTail_iff_sectorWeight Γ hβ n (by omega) _).1 htail
  change sectorMoment Γ β zeroFlux zeroFlux n - 1 ≤ _ at hM
  obtain ⟨F⟩ := Stage4.cubeFluxSpectrum Γ hβ hd
  have one_le (t : ℕ) (ht : 2 ≤ t) : 1 ≤ sectorMoment Γ β zeroFlux zeroFlux t := by
    have short := F.moment zeroFlux zeroFlux t ht
    have h := short.summable.le_tsum 0 (fun i _ => pow_nonneg (F.nonneg zeroFlux zeroFlux i) t)
    rwa [F.vacuum, one_pow, short.tsum_eq] at h
  have h1 := one_le n (by omega)
  have h2 := one_le (2 * n) (by omega)
  rw [Purity.purity_eq_sectorMoments Γ hβ n (by omega),
    le_div_iff₀ (by positivity : (0 : ℝ) < sectorMoment Γ β zeroFlux zeroFlux n ^ 2)]
  have hsq : sectorMoment Γ β zeroFlux zeroFlux n ^ 2 ≤ Real.exp (3 / 20) ^ 2 :=
    pow_le_pow_left₀ (by linarith) (by linarith) 2
  have := exp_three_tenths
  linarith

/-- One cutoff of Reduction R-E: the entrance at side `r L^k` gives the purity test of
`PurIo.passingCutoffs` at side `2^15 r`. -/
theorem passing_of_entrance {L M : ℕ} {g₀ : ℝ} {r k : ℕ} (hβ : 0 < betaAt L M k g₀)
    (hD : 3 ≤ r * L ^ k) (hk : k ∈ entranceSet L M g₀ r) :
    k ∈ PurIo.passingCutoffs L M g₀ (2 ^ 15 * r) := by
  have hk' : Phi2 (betaAt L M k g₀) (r * L ^ k) ≤ 1 / 100 := hk
  simp only [PurIo.passingCutoffs, Set.mem_ofPred_eq]
  intro Γ hΓ
  have hside : Γ.side = 512 * (64 * (r * L ^ k)) := by
    rw [hΓ]
    ring
  exact purity_of_cubicDefect Γ hβ (by omega) hside (cubicDefect_of_Phi2 hβ hD hk')

/-- Reduction R-E of row 2214. For every `(L, M, g₀)` of the fixed-observable limit and
every integer `r ≥ 1`: the seed `SeedSA L M g₀ r` gives SU(2) witnesses on cutoffs in the
entrance set, a mass gap at `gapRate (2^15 r)` and a unique vacuum. -/
theorem su2_fixed_observable_gap_of_seed :
    FixedObservableLimit (fun L M g₀ =>
      ∀ r : ℕ, 1 ≤ r → SeedSA L M g₀ r →
        ∃ K v ν S X₂ X₄, (∀ j, (K j : ℕ) ∈ entranceSet L M g₀ r) ∧
          FixedObservableWitnesses L M g₀ K v ν S X₂ X₄ ∧
          HasMassGap (centredOf S) (gapRate (2 ^ 15 * r)) ∧ HasUniqueVacuum (centredOf S)) := by
  obtain ⟨L₀, h⟩ := Offset.su2_fixed_observable_gap_of_infinite_passing
  refine ⟨max L₀ 3, fun L hodd hL => ?_⟩
  obtain ⟨M, δ, hside, hδ, hroots, hP⟩ := h L hodd ((le_max_left ..).trans hL)
  have hL3 : 3 ≤ L := (le_max_right ..).trans hL
  refine ⟨M, δ, hside, hδ, hroots, fun g₀ hg r hr hseed => ?_⟩
  obtain ⟨k₀, hk₀⟩ := eventually_atTop.mp hroots
  -- Drop the finitely many cutoffs below `max k₀ 1`: there the coupling is not known to be
  -- the positive root, and at `k = 0` the side `r L^k` can be below three.
  have hA : (entranceSet L M g₀ r \ {k | k < max k₀ 1}).Infinite :=
    hseed.sdiff (Set.finite_lt_nat _)
  have hsub : entranceSet L M g₀ r \ {k | k < max k₀ 1} ⊆
      PurIo.passingCutoffs L M g₀ (2 ^ 15 * r) := by
    rintro k ⟨hk, hkN⟩
    have hkN' : max k₀ 1 ≤ k := not_lt.mp hkN
    have hg0 : 0 < renormalizedBareCoupling L M k g₀ :=
      (hk₀ k ((le_max_left ..).trans hkN') g₀ hg).1.1
    have hβ : 0 < betaAt L M k g₀ := inv_pos.mpr (sq_pos_of_pos hg0)
    have hk1 : k ≠ 0 := by
      have : 1 ≤ k := (le_max_right ..).trans hkN'
      omega
    have hD : 3 ≤ r * L ^ k :=
      hL3.trans ((le_self_pow₀ (by omega : 1 ≤ L) hk1).trans (Nat.le_mul_of_pos_left _ hr))
    exact passing_of_entrance hβ hD hk
  obtain ⟨K, v, ν, S, X₂, X₄, hmem, hw, hgap, hvac⟩ :=
    hP g₀ hg (2 ^ 15 * r) _ (Nat.mul_pos (by norm_num) hr) ⟨32 * r, by ring⟩ hA hsub
  exact ⟨K, v, ν, S, X₂, X₄, fun j => (hmem j).1, hw, hgap, hvac⟩

end GapChain.KernelSeed

#print axioms GapChain.KernelSeed.phi_eq_Phi2
#print axioms GapChain.KernelSeed.Phi2_eq_cubicDefect
#print axioms GapChain.KernelSeed.Phi2_nonneg
#print axioms GapChain.KernelSeed.cubicDefect_of_Phi2
#print axioms GapChain.KernelSeed.exp_three_tenths
#print axioms GapChain.KernelSeed.purity_of_cubicDefect
#print axioms GapChain.KernelSeed.passing_of_entrance
#print axioms GapChain.KernelSeed.su2_fixed_observable_gap_of_seed
