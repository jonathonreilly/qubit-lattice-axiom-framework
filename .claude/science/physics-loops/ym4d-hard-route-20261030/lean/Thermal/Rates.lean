import Thermal.Mixed
import Thermal.Decay
import ShortSteps.Threshold

/-! A physical rate from a single ordinary Wilson test at any time
length. The volume used for this test can grow in physical units. -/

namespace GapChain.Thermal
open Filter MeasureTheory Stage3 Stage3b ShortSteps Wilson.Assembly
open scoped BigOperators Topology InnerProductSpace ComplexConjugate
open YangMills YangMills.Construction TransferOperators SeparatedTuples
open ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction LimitTheorem
open InfiniteLattice
noncomputable section

theorem pass_of_rate {β : ℝ} (hβ : 0 < β) {n : ℕ} (hn : 3 ≤ n)
    {r : ℝ} (hr : 0 < r) (hs : 5041 * (torusData β hβ).seed n ≤ Real.exp (-r*n)) :
    ordinary β n := by
  apply (pressure_le (by norm_num : (0:ℝ) < 23/22)).mp
  have hf := Real.one_sub_inv_le_log_of_pos (by norm_num : (0:ℝ) < 23/22)
  have he : Real.exp (-r*n) ≤ 1 :=
    Real.exp_le_one_iff.mpr (mul_nonpos_of_nonpos_of_nonneg (by linarith) (Nat.cast_nonneg _))
  linarith [(pressure_bounds hβ hn).2]

theorem rate_slab {L : ℕ} (hL : Conventions.IsAdmissibleBlockingFactor L) (k : ℕ+)
    {β : ℝ} (hβ : 0 < β) {ν : Measure (GaugeField (PeriodicLattice.meshSize L ((k:ℕ) : ℤ)))}
    (hν : IsInfiniteVolumeLimit L k β ν) {n : ℕ} (hn : 800 ≤ n)
    {m : ℝ} (hm : 0 < m)
    (hs : 5041 * (torusData β hβ).seed n ≤
      Real.exp (-(m * PeriodicLattice.meshSize L ((k:ℕ) : ℤ))*n)) (Z : PositiveSpan) :
    ∃ C : ℝ, ∀ t : ℕ, let u := (2 * (t : ℝ) + 1) * PeriodicLattice.meshSize L ((k:ℕ) : ℤ)
      latticeU ν Z u ≤ C * Real.exp (-m * u) := by
  have hL' : 1 < L := by have := hL.2; omega
  let T := (rectangularTorusData hβ).choose
  let a := PeriodicLattice.meshSize L ((k:ℕ) : ℤ)
  let r := m * a
  have ha : 0 < a := zpow_pos (by exact_mod_cast (show 0 < L by omega)) _
  have hr : 0 < r := mul_pos hm ha
  have h₀ : 3 ≤ n := by omega
  let b := max n (2^52)
  let N := 131072*b
  have hb : n ≤ b := le_max_left _ _
  have hN : 3 ≤ N := by dsimp [N]; omega
  have ht : T.seed N < 1/(2:ℝ)^18 := both_seeds hβ hn hb (le_max_right _ _)
    (Or.inl (pass_of_rate hβ h₀ hr hs))
  have hz : 0 < gain / (N:ℝ) :=
    div_pos gain_pos (by exact_mod_cast (show 0 < N by omega))
  have hweak (Γ : CubicPeriodSublattice) (hΓ : 2*N ≤ Γ.side) :
      ((gain / N : ℝ) : EReal) ≤ (spectrum hβ Γ).gap :=
    (seedRate_lower T ht).trans (T.corollaryS3' hN (ht.trans (by norm_num)) hΓ)
  have hstrong (Γ : CubicPeriodSublattice) (hΓ : 2*N ≤ Γ.side) : Slots hβ Γ r :=
    slots_of_seed hβ h₀ hr hs Γ (by dsimp [N] at hΓ; omega)
  have hslab := mixed_slab hL k hβ hν T r (mixed_pair k ν hL hβ hν r hr hz hweak hstrong)
  have hV := volumeSide_tendsto hL' k
  have hinv := (tendsto_const_div_atTop_nhds_zero_nat (1 : ℝ)).comp hV
  have hhalf := (halfSide_thermal_tendsto T hN ht).comp hV
  obtain ⟨φ,hφ,hlim⟩ := volumeU_tendsto hL hβ hν
  obtain ⟨C,hC⟩ := hslab Z
  refine ⟨C,fun t => ?_⟩
  let d := 2 * (t:ℝ) + 1
  obtain ⟨D,hD⟩ := hC t
  have herr := ((Real.continuous_sqrt.tendsto _).comp (hinv.add hhalf)).const_mul D
  have he := le_of_tendsto_of_tendsto (hlim Z (d*a))
    ((herr.const_add (C * Real.exp (-r*d))).comp hφ.tendsto_atTop) (hφ.tendsto_atTop hD)
  simpa only [zero_add,Real.sqrt_zero,zero_div,mul_zero,add_zero,r,neg_mul,mul_right_comm,
    mul_assoc,mul_comm a d] using he

variable {L M : ℕ} {g₀ : ℝ} {K : ℕ → ℕ+} {ν : CutoffStates L K} {S : CumulantFamily}

def RateTest (β : ℝ) (hβ : 0 < β) (a m : ℝ) : Prop :=
  ∃ n : ℕ, 800 ≤ n ∧ 5041 * (torusData β hβ).seed n ≤ Real.exp (-(m*a)*n)

theorem rate_gap (hL : Conventions.IsAdmissibleBlockingFactor L)
    (h : Inputs L M g₀ K ν S) {m : ℝ} (hm : 0 < m)
    (hp : ∃ᶠ j in atTop, RateTest _ (h.beta_pos j)
      (PeriodicLattice.meshSize L (((K j : ℕ)) : ℤ)) m) :
    HasMassGap (centredOf S) m := by
  apply Stage2.massGap_of_expClusters hL h hm
  intro Z
  refine hp.mono ?_
  rintro j ⟨n,hn,hs⟩
  exact rate_slab hL (K j) (h.beta_pos j) (h.isLimit j) hn hm hs Z

#print axioms pass_of_rate
#print axioms rate_slab
#print axioms rate_gap
end
end GapChain.Thermal
