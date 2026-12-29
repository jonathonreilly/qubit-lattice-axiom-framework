import Localize
import Quartic

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Phase
noncomputable section

theorem pulse_le {σ : TupleFunctional} {p : IsPosSemidef (reflectionForm σ)}
    (hr : HasReconstruction σ p) (Z : PositiveSpan) (k : ℕ) :
    ‖pulse σ p Z k‖ ≤ 2 * ‖posClass σ p Z‖ := by
  have d := dynamics hr
  apply (d.contraction _ _).trans
  let v := posClass σ p Z
  change ‖v - timeShift σ p (1+1) v‖ ≤ 2 * ‖v‖
  rw [two_mul]
  exact (norm_sub_le _ _).trans (add_le_add le_rfl (d.contraction _ _))

theorem square_error {u x y B : ℝ} (hu : u ≤ 1) (hx : 0 ≤ x) (hy : 0 ≤ y) (hb : y ≤ B)
    (he : |x - y| ≤ 2*u) : |x^2 - y^2| ≤ 2*u * (2*B + 2) := by
  rw [sq_sub_sq,abs_mul,abs_of_nonneg (add_nonneg hx hy),mul_comm (x+y)]
  have h : 0 ≤ 2*u := (abs_nonneg _).trans he
  exact mul_le_mul he (by linarith only [hu,hb,(abs_le.mp he).2]) (add_nonneg hx hy) h

variable {S : CumulantFamily} {A : DecompositionData}

theorem approximate_obs (h : Rich S) (ha : A.IsCanonical (centredOf S)) (Z : PositiveSpan)
    {g : A.space → ℝ} (hg : Continuous g) {ε : ℝ} (he : 0 < ε) :
    ∃ W, ∀ ξ k, |obs (A.comp ξ) W k - (g ξ)^2 * obs (A.comp ξ) Z k| ≤ ε := by
  have := ha.compact
  let F : C(A.space,ℝ) := ⟨fun ξ => |g ξ| * sizeAt (A.comp ξ) Z 0,
    hg.abs.mul (average ha Z 0).1.sqrt⟩
  let L := 2 * (2*‖F‖ + 2)
  have hl : 0 < L := by unfold L; positivity
  let u := min 1 (ε / L)
  have hu : 0 < u := lt_min zero_lt_one (div_pos he hl)
  obtain ⟨W,hw⟩ := localize h ha hg Z u hu
  refine ⟨W,fun ξ k => ?_⟩
  have hs := Excitation.unique h A ha ξ
  obtain ⟨p,hr,hf⟩ := hs
  let σ := A.comp ξ
  let c := (g ξ : ℂ)
  have hb : ‖c • pulse σ p Z k‖ ≤ ‖F‖ := by
    rw [norm_smul,Complex.norm_real,Real.norm_eq_abs,← size_eq hr]
    apply (mul_le_mul_of_nonneg_left (earlier ⟨p,hr,hf⟩ Z (Nat.zero_le k)) (abs_nonneg _)).trans
    exact (le_abs_self (F ξ)).trans (F.norm_coe_le_norm ξ)
  have herr : |‖pulse σ p W k‖ - ‖c • pulse σ p Z k‖| ≤ 2*u := by
    apply (abs_norm_sub_norm_le _ _).trans
    have hh := pulse_le hr (W + (-c) • Z) k
    simp only [pulse,map_add,map_smul] at hh
    simp only [neg_smul,← sub_eq_add_neg] at hh
    exact hh.trans (mul_le_mul_of_nonneg_left (hw ξ p).le (by norm_num))
  have hh := square_error (min_le_left 1 (ε / L)) (norm_nonneg _) (norm_nonneg _) hb herr
  rw [norm_smul,mul_pow,Complex.norm_real,Real.norm_eq_abs,sq_abs] at hh
  rw [readout hr,readout hr]
  apply hh.trans
  rw [mul_comm 2 u,mul_assoc]
  exact (le_div_iff₀ hl).mp (min_le_right 1 (ε/L))

theorem approximate_defect (h : Rich S) (ha : A.IsCanonical (centredOf S))
    (Z : PositiveSpan) (r : ℝ) {g : A.space → ℝ} (hg : Continuous g) {ε : ℝ} (he : 0 < ε) :
    ∃ W, ∀ ξ, |defect (A.comp ξ) r W 0 - (g ξ)^2 * defect (A.comp ξ) r Z 0| ≤ ε := by
  have hp : 0 < 1 + |r| := by positivity
  obtain ⟨W,hw⟩ := approximate_obs h ha Z hg (div_pos he hp)
  refine ⟨W,fun ξ => ?_⟩
  unfold defect
  rw [mul_sub,mul_left_comm ((g ξ)^2) r,sub_sub_sub_comm,← mul_sub]
  apply (abs_sub _ _).trans
  rw [abs_mul]
  exact (add_le_add (hw ξ 1) (mul_le_mul_of_nonneg_left (hw ξ 0) (abs_nonneg _))).trans_eq
    (by rw [← one_add_mul,mul_div_cancel₀ _ hp.ne'])

#print axioms pulse_le
#print axioms square_error
#print axioms approximate_obs
#print axioms approximate_defect
end
end Phase
