import Witness

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed

namespace Excitation
noncomputable section

variable {σ : TupleFunctional} {A : DecompositionData}

/-- The vector specified by Z is not a multiple of the vacuum. -/
def Excites (σ : TupleFunctional) (Z : PositiveSpan) : Prop :=
  ∀ (hp : IsPosSemidef (reflectionForm σ)), HasReconstruction σ hp →
    ¬ ∃ c : ℂ, posClass σ hp Z = c • vacuum σ hp

theorem motion {Z : PositiveSpan} (hs : HasUniqueVacuum σ) (h : Excites σ Z) (k : ℕ) :
    0 < obs σ Z k ∧ obs σ Z (k+1) < obs σ Z k := by
  obtain ⟨hp,hr,simple⟩ := hs
  let T := timeShift σ hp
  let Ω := vacuum σ hp
  let x := posClass σ hp Z
  let v := move T x
  have d : Dynamics T Ω := dynamics hr
  have hc : ∀ y, Continuous fun t => T t y := hr.2.1.2.2.1
  have hv : v ≠ 0 := by
    intro he
    have hx : x = T (1+1) x := sub_eq_zero.mp he
    have le : ‖x‖ ≤ ‖T 1 x‖ := by
      calc
        ‖x‖ = ‖T 1 (T 1 x)‖ := congrArg norm (hx.trans (d.add _ _ _))
        _ ≤ _ := d.contraction _ _
    exact h hp hr (simple x (fixed_of_equal d (le_antisymm (d.contraction _ _) le)))
  have hm : ∃ t, T t v ≠ v := by
    by_contra! he
    have ho : ⟪Ω,v⟫_ℂ = 0 := by
      change ⟪Ω,x - T (1+1) x⟫_ℂ = 0
      rw [inner_sub_right, ← d.symm, d.fixed, sub_self]
    obtain ⟨c,hc'⟩ := simple v he
    change v = c • Ω at hc'
    rw [hc',inner_smul_right,inner_self_eq_norm_sq_to_K,d.unit] at ho
    simp at ho
    exact hv (by rw [hc',ho,zero_smul])
  rw [readout hr,readout hr,orbit,orbit,advance d]
  exact ⟨sq_pos_of_pos (norm_pos_iff.mpr (survives d hc hv k)),
    pow_lt_pow_left₀ (drop d hc hm k) (norm_nonneg _) (by decide)⟩

theorem mean_motion (ha : A.IsCanonical σ) {Z : PositiveSpan}
    (hs : ∀ ξ, HasUniqueVacuum (A.comp ξ)) (hex : ∀ ξ, Excites (A.comp ξ) Z) (k : ℕ) :
    0 < obs σ Z k ∧ obs σ Z (k+1) < obs σ Z k := by
  have := ha.compact
  have := ha.isProb
  have pos {f : A.space → ℝ} (hf : Integrable f A.law) (hp : ∀ ξ, 0 < f ξ) :
      0 < ∫ ξ, f ξ ∂A.law := by
    have hn : 0 ≤ f := fun ξ => (hp ξ).le
    refine lt_of_le_of_ne (integral_nonneg hn) ?_
    intro he
    obtain ⟨ξ,hξ⟩ := ((integral_eq_zero_iff_of_nonneg hn hf).mp he.symm).exists
    exact (hp ξ).ne' hξ
  have hi (i) : Integrable (fun ξ => obs (A.comp ξ) Z i) A.law :=
    (average ha Z i).1.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  rw [← (average ha Z k).2,← (average ha Z (k+1)).2]
  refine ⟨pos (hi k) (fun ξ => (motion (hs ξ) (hex ξ) k).1),?_⟩
  rw [← sub_pos, ← integral_sub (hi k) (hi (k+1))]
  exact pos ((hi k).sub (hi (k+1))) fun ξ => sub_pos.mpr (motion (hs ξ) (hex ξ) k).2

theorem ceiling (ha : A.IsCanonical σ) {Z : PositiveSpan}
    (hs : ∀ ξ, HasUniqueVacuum (A.comp ξ)) (hex : ∀ ξ, Excites (A.comp ξ) Z) :
    0 < Real.log (obs σ Z 0 / obs σ Z 1) / 2 ∧
    ∀ m : ℝ, (∀ ξ, HasMassGap (A.comp ξ) m) → m ≤ Real.log (obs σ Z 0 / obs σ Z 1) / 2 := by
  have := ha.compact
  have := ha.isProb
  have a := mean_motion ha hs hex 0
  have b := (mean_motion ha hs hex 1).1
  refine ⟨half_pos (Real.log_pos ((one_lt_div b).mpr a.2)),fun m hm => log_bound a.1 b ?_⟩
  have hi (i) : Integrable (fun ξ => obs (A.comp ξ) Z i) A.law :=
    (average ha Z i).1.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  rw [← (average ha Z 1).2,← (average ha Z 0).2, ← integral_const_mul]
  exact integral_mono (hi 1) ((hi 0).const_mul _) fun ξ => by
    simpa only [pow_one] using exp_readout (hm ξ) Z 1

#print axioms motion
#print axioms mean_motion
#print axioms ceiling
end
end Excitation
