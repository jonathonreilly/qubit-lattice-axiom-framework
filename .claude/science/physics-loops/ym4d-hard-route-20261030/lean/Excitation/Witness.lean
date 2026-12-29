import Phases

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed

namespace Excitation
noncomputable section

variable {σ : TupleFunctional} {hp : IsPosSemidef (reflectionForm σ)}
    {L M : ℕ} {g₀ : ℝ} {K v : ℕ → ℕ+} {ν : CutoffStates L K}
    {S : CumulantFamily} {X₂ : TestSpaces.SepTupleOfCard 2} {X₄ : TestSpaces.SepTupleOfCard 4}

/-- The logarithm can be zero if this vector is fixed. -/
def Signal (C : ℕ → PositiveSpan → ℕ → ℝ) (σ : TupleFunctional) : Prop :=
  ∃ (Z : PositiveSpan) (a : ℕ → ℝ), (∀ k, 0 < a k) ∧
    (∀ k, Tendsto (fun j => C j Z k) atTop (𝓝 (a k))) ∧
    (∀ m, HasMassGap σ m → m ≤ Real.log (a 0 / a 1) / 2) ∧
    ((∀ k, a (k+1) < a k) ∨ ((∀ k, a k = a 0) ∧ ¬ HasUniqueVacuum σ))

theorem log_bound {a b m : ℝ} (ha : 0 < a) (hb : 0 < b)
    (h : b ≤ Real.exp (-m)^2 * a) : m ≤ Real.log (a / b) / 2 := by
  have h' := Real.log_le_log hb h
  rw [Real.log_mul (by positivity) ha.ne', Real.log_pow, Real.log_exp] at h'
  rw [Real.log_div ha.ne' hb.ne']
  push_cast at h'
  linarith

theorem signal (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄)
    (hs : Rich S) {hp : IsPosSemidef (reflectionForm (centredOf S))}
    (hr : HasReconstruction (centredOf S) hp) :
    Signal (values L M g₀ K v) (centredOf S) := by
  let Ω := vacuum (centredOf S) hp
  let T := timeShift (centredOf S) hp
  have d : Dynamics T Ω := dynamics hr
  have hc : ∀ x, Continuous fun t => T t x := hr.2.1.2.2.1
  have hd : DenseRange (posClass (centredOf S) hp) :=
    ReflectionPositivity.ReconstructionComplements.dense_range_posClass
      hilbertSpace_basic_facts.2.2.2.2.2.1
  obtain ⟨Z,hZ⟩ := visible d hd (hs.2.1 hp)
  let x := TorusRedraw.Transfer.center Ω (posClass (centredOf S) hp Z)
  have ho : ⟪Ω,x⟫_ℂ = 0 := by
    dsimp only [x,TorusRedraw.Transfer.center]
    rw [inner_sub_right,inner_smul_right,inner_self_eq_norm_sq_to_K,d.unit]
    simp
  have hp' (k : ℕ) : 0 < orbit T x k :=
    sq_pos_of_pos (norm_pos_iff.mpr (survives d hc hZ k))
  refine ⟨Z,orbit T x,hp',values_limit hw hr Z,?_,?_⟩
  · rintro m ⟨_,_,gap⟩
    apply log_bound (hp' 0) (hp' 1)
    rw [orbit, orbit, Nat.cast_zero, Nat.cast_one, d.zero, ← mul_pow]
    apply pow_le_pow_left₀ (norm_nonneg _)
    simpa only [NNReal.coe_one,mul_one] using gap x ho 1
  · by_cases moveX : ∃ t, T t x ≠ x
    · left
      intro k
      rw [orbit, advance d, orbit]
      exact pow_lt_pow_left₀ (drop d hc moveX k) (norm_nonneg _) (by decide)
    · push Not at moveX
      right
      refine ⟨fun k => by rw [orbit,orbit,moveX,moveX], ?_⟩
      rintro ⟨_,_,simple⟩
      obtain ⟨c,hc'⟩ := simple x moveX
      change x = c • Ω at hc'
      rw [hc',inner_smul_right,inner_self_eq_norm_sq_to_K,d.unit] at ho
      simp at ho
      exact hZ (show x = 0 by rw [hc', ho, zero_smul])

#print axioms log_bound
#print axioms signal
end
end Excitation
