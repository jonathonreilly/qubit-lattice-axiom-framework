import Wilson
import Penalty

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Phase
noncomputable section

/-- The same continuum test at every candidate mass. -/
def loss (σ : TupleFunctional) (Z : PositiveSpan) :=
  1 - 2 * obs σ Z 1 + moments σ (stencil Z 0) 0 2 []

variable {S : CumulantFamily} {A : DecompositionData} {m b : ℝ}

theorem measured (h : Rich S) (ha : A.IsCanonical (centredOf S)) (ξ : A.space)
    (Z : PositiveSpan) : 0 ≤ obs (A.comp ξ) Z 1 ∧ obs (A.comp ξ) Z 1 ≤ obs (A.comp ξ) Z 0 := by
  obtain ⟨_,hr,_⟩ := Excitation.unique h A ha ξ
  rw [readout hr,readout hr]
  exact ⟨sq_nonneg _,decreasing (dynamics hr) _ (Nat.zero_le 1)⟩

theorem loss_eq (ha : A.IsCanonical (centredOf S)) (Z : PositiveSpan) :
    let f := fun x => penalty (obs (A.comp x) Z 0) (obs (A.comp x) Z 1)
    Integrable f A.law ∧ ∫ x, f x ∂A.law = loss (centredOf S) Z := by
  have := ha.compact
  have := ha.isProb
  have hi : Integrable (fun x => obs (A.comp x) Z 0 ^ 2) A.law :=
    ((average ha Z 0).1.pow 2).integrable_of_hasCompactSupport
    (μ := A.law) (HasCompactSupport.of_compactSpace _)
  have hj := ((average ha Z 1).1.integrable_of_hasCompactSupport
    (μ := A.law) (HasCompactSupport.of_compactSpace _)).const_mul (2:ℝ)
  have hk : Integrable (fun x => 1 - 2 * obs (A.comp x) Z 1) A.law :=
    (integrable_const (μ := A.law) (1:ℝ)).sub hj
  refine ⟨hk.add hi,?_⟩
  dsimp only [penalty]
  rw [loss,integral_add hk hi,integral_sub (integrable_const _) hj,integral_const_mul,
    (average ha Z 1).2,moment_eq ha]
  simp [train,obs]

theorem loss_lower (h : Rich S) (ha : A.IsCanonical (centredOf S)) (hm : 0 < m)
    (Z : PositiveSpan) :
    (1 - (Real.exp (-m)^2)^2) * A.law.real (gapEvent A m) ≤ loss (centredOf S) Z := by
  have := ha.isProb
  have hk := (gap_closed h ha hm).measurableSet
  obtain ⟨hi,he⟩ := loss_eq ha Z
  rw [← he,mul_comm,← smul_eq_mul,← integral_indicator_const _ hk]
  apply integral_mono ((integrable_const _).indicator hk) hi
  intro x
  by_cases hx : x ∈ gapEvent A m
  · rw [Set.indicator_of_mem hx]
    exact penalty_lower (sub_nonpos.mp ((step_iff (Excitation.unique h A ha x) hm).mp hx Z))
  rw [Set.indicator_of_notMem hx]
  exact penalty_nonnegative (measured h ha x Z).2

theorem loss_upper (h : Rich S) (ha : A.IsCanonical (centredOf S)) (hm : 0 < m)
    (Z : PositiveSpan) {ε : ℝ} (he : 0 < ε) (he' : ε ≤ 1) :
    ∃ W, loss (centredOf S) W ≤ 2 * residual (centredOf S) m Z +
      2 * (1 - Real.exp (-m)^2) + 5*ε := by
  have := ha.isProb
  let g (x : A.space) := normalizeAt (obs (A.comp x) Z 0)
  have hg : Continuous g := continuous_const.div (((average ha Z 0).1.max continuous_const).sqrt)
    (fun x => (Real.sqrt_pos.mpr (lt_of_lt_of_le (by norm_num) (le_max_right _ _))).ne')
  obtain ⟨W,hW⟩ := approximate_obs h ha Z hg he
  refine ⟨W,?_⟩
  let r := Real.exp (-m)^2
  have hl : r ≤ 1 := by
    have hx := (Real.exp_lt_one_iff.mpr (neg_neg_of_pos hm)).le
    simpa only [r,one_pow] using pow_le_pow_left₀ (Real.exp_pos _).le hx 2
  let L := 2 + 2*(1-r) + 5*ε
  have hi := gain_integrable ha m Z
  obtain ⟨hj,ht⟩ := loss_eq ha W
  rw [← ht]
  apply le_trans (b := ∫ x, L - 2*gain (defect (A.comp x) r Z 0) ∂A.law)
  · apply integral_mono hj ((integrable_const _).sub (hi.const_mul _))
    intro x
    obtain ⟨hv,hu⟩ := measured h ha x Z
    have hw := measured h ha x W
    exact penalty_upper hv hu (sq_nonneg _) hl (hw.1.trans hw.2) he' (hW x 0) (hW x 1)
  rw [integral_sub (integrable_const _) (hi.const_mul _),integral_const_mul,
    ← residual_gain ha m Z,show (∫ _ : A.space, L ∂A.law) = L by simp]
  unfold L r
  linarith

#print axioms measured
#print axioms loss_eq
#print axioms loss_lower
#print axioms loss_upper
end
end Phase
