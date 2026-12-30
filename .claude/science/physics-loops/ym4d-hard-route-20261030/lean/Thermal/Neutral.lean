import ShortSteps.Rescale

/-! Transfer an arbitrary exponential rate directly from the ordinary
periodic weight to neutral slots. No lower bound at this rate is required
on the other diagonal sectors. -/

namespace GapChain.Thermal
open Filter MeasureTheory Stage3 Stage3b ShortSteps Wilson.Assembly
open scoped BigOperators Topology InnerProductSpace ComplexConjugate
open YangMills YangMills.Construction TransferOperators SeparatedTuples
open ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction LimitTheorem
open InfiniteLattice
noncomputable section

def Slots {β : ℝ} (hβ : 0 < β) (Γ : CubicPeriodSublattice) (r : ℝ) : Prop :=
  ∀ A : DiagonalTraces β (cube Γ.side), ∀ j : ℕ, j ≠ 0 →
    A.value (zeroFlux,j) / (spectrum hβ Γ).top ≤ Real.exp (-r)

theorem slot_power {β : ℝ} (hβ : 0 < β) (Γ : CubicPeriodSublattice) (hΓ : 3 ≤ Γ.side)
    (A : DiagonalTraces β (cube Γ.side)) {j : ℕ} (hj : j ≠ 0) {a : ℕ} (ha : 3 ≤ a) :
    (A.value (zeroFlux,j) / (spectrum hβ Γ).top)^a ≤
      ((torusData β hβ).spectrum (cube Γ.side)).thermal a := by
  let R := cube Γ.side
  have hv : R.Valid := ⟨hΓ,hΓ,hΓ⟩
  let W := (torusData β hβ).spectrum R
  let B := spectrum hβ Γ
  have ht : W.top ≤ B.top := by
    unfold B Stage3b.spectrum
    rw [(rectangularTorusData hβ).choose_spec.1.top Γ]
    exact periodic_top Γ hβ hΓ
  have hu : W.top ≤ A.value (zeroFlux,0) := by
    obtain ⟨C,hC,_,hw⟩ := A.boxSpectrum
    rw [← hC]
    apply compare_top
    intro t h
    rw [hw t h, torusData_weight _ _ _ hv h, ← periodic_boxSides]
    exact partition_div_eight_le_kappa _ _ fun m =>
      sectorWeight_nonneg (show 2 ≤ t by omega) hβ.le m m
  have hsum := A.trace zeroFlux a ha
  have hpair : A.value (zeroFlux,0)^a + A.value (zeroFlux,j)^a ≤ W.weight a := by
    have hle := hsum.summable.sum_le_tsum ({0,j} : Finset ℕ)
      (fun i _ => pow_nonneg (A.nonneg _) _)
    rw [Finset.sum_pair hj.symm, hsum.tsum_eq] at hle
    rw [torusData_weight _ _ _ hv ha]
    exact hle.trans (neutral_le hβ _ ha)
  change _ ≤ W.top ^ a * (1 + W.thermal a) at hpair
  rw [div_pow, div_le_iff₀ (pow_pos B.top_pos a)]
  refine le_trans ?_ (mul_le_mul_of_nonneg_left (pow_le_pow_left₀ W.top_pos.le ht a)
    (W.thermal_nonneg a))
  linarith only [hpair,pow_le_pow_left₀ W.top_pos.le hu a]

theorem slots_of_seed {β : ℝ} (hβ : 0 < β) {n : ℕ} (hn : 3 ≤ n)
    {r : ℝ} (hr : 0 < r) (hs : 5041 * (torusData β hβ).seed n ≤ Real.exp (-r*n))
    (Γ : CubicPeriodSublattice) (hΓ : 2*n ≤ Γ.side) : Slots hβ Γ r := by
  let T := torusData β hβ
  have hsmall : T.seed n < 1/5041 := by
    have hlt : Real.exp (-r*n) < 1 := Real.exp_lt_one_iff.mpr
      (mul_neg_of_neg_of_pos (by linarith) (by exact_mod_cast (show 0 < n by omega)))
    change 5041 * T.seed n ≤ _ at hs
    linarith
  let k := Nat.log 2 (Γ.side / (2*n))
  have hn' : 0 < 2*n := by omega
  have hx : Γ.side / (2*n) ≠ 0 := (Nat.div_pos hΓ hn').ne'
  have hlo := (Nat.le_div_iff_mul_le hn').1 (Nat.pow_log_le_self 2 hx)
  have hhi := (Nat.div_lt_iff_lt_mul hn').1
    (Nat.lt_pow_succ_log_self (by decide : 1 < 2) (Γ.side / (2*n)))
  change 2^k * (2*n) ≤ Γ.side at hlo
  change Γ.side < 2^(k+1) * (2*n) at hhi
  rw [pow_succ] at hhi
  have ha : 3 ≤ 2^k*n := hn.trans (Nat.le_mul_of_pos_left _ (by positivity))
  have hmid := T.intermediate_thermal hn hsmall k Γ.side (by linarith) (by linarith)
  intro A j hj
  apply (pow_le_pow_iff_left₀
    (div_nonneg (A.nonneg _) (spectrum hβ Γ).top_pos.le) (Real.exp_pos _).le
    (show 2^k*n ≠ 0 by omega)).mp
  refine (slot_power hβ Γ (by omega) A hj ha).trans (hmid.trans ?_)
  have hp : 0 ≤ 5041 * T.seed n := mul_nonneg (by norm_num) (seed_nonneg _ _)
  have he : Real.exp (-r)^(2^k*n) = Real.exp (-r*n)^(2^k) := by
    rw [← Real.exp_nat_mul, ← Real.exp_nat_mul]
    push_cast
    congr 1
    ring
  rw [he]
  exact le_trans (by linarith [pow_nonneg hp (2^k)] :
    (5041*T.seed n)^(2^k)/71 ≤ (5041*T.seed n)^(2^k))
    (pow_le_pow_left₀ hp hs _)

#print axioms slot_power
#print axioms slots_of_seed
end
end GapChain.Thermal
