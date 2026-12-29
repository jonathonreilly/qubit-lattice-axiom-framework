import FixedCost

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Phase
noncomputable section

/-- Homogeneous version of the fixed normalization. The last input
is a second moment, or an upper bound for it. -/
def quarticForm (B δ Q v w : ℝ) :=
  (1-(2/(B+2)+δ))*Q^2 - 2*B*Q*v + B^2*w

variable {S : CumulantFamily} {A : DecompositionData} {B δ : ℝ}

theorem moment_two (ha : A.IsCanonical (centredOf S)) (Z : PositiveSpan) :
    moments (centredOf S) (stencil Z 0) 0 2 [] =
      ∫ x, obs (A.comp x) Z 0 ^ 2 ∂A.law := by
  rw [moment_eq ha]
  simp [obs,train]

theorem loss_dilation (h : Rich S) (ha : A.IsCanonical (centredOf S))
    (Z : PositiveSpan) (t : ℝ) :
    loss (centredOf S) ((t:ℂ) • Z) =
      1 - 2 * (t^2 * obs (centredOf S) Z 1) +
        (t^2)^2 * moments (centredOf S) (stencil Z 0) 0 2 [] := by
  have he (k : ℕ) (x : A.space) :
      obs (A.comp x) ((t:ℂ) • Z) k = t^2 * obs (A.comp x) Z k := by
    obtain ⟨_,hr,_⟩ := Excitation.unique h A ha x
    simp only [readout hr,orbit,map_smul,norm_smul,mul_pow,Complex.norm_real,
      Real.norm_eq_abs,sq_abs]
  rw [loss,moment_two ha,moment_two ha,← (average ha _ 1).2,← (average ha Z 1).2]
  simp_rw [he,mul_pow]
  rw [integral_const_mul,integral_const_mul]

theorem form_at (h : Rich S) (ha : A.IsCanonical (centredOf S)) (hb : 0 < B)
    (Z : PositiveSpan) (hf : ∀ t : ℝ, firstCost (centredOf S) ((t:ℂ) • Z) = B →
      2/(B+2)+δ ≤ loss (centredOf S) ((t:ℂ) • Z)) :
    0 ≤ quarticForm B δ (firstCost (centredOf S) Z) (obs (centredOf S) Z 1)
      (moments (centredOf S) (stencil Z 0) 0 2 []) := by
  let Q := firstCost (centredOf S) Z
  have hq : 0 ≤ Q := first_nonneg h ha Z
  rcases hq.eq_or_lt with hz | hp
  · change 0 ≤ quarticForm B δ Q _ _
    rw [← hz,quarticForm,moment_two ha]
    simpa using mul_nonneg (sq_nonneg B)
      (show 0 ≤ ∫ x, obs (A.comp x) Z 0 ^ 2 ∂A.law from integral_nonneg fun x => sq_nonneg _)
  let t := Real.sqrt (B/Q)
  have ht : t^2 * Q = B := by
    rw [show t^2 = _ from Real.sq_sqrt (div_pos hb hp).le,div_mul_cancel₀ _ hp.ne']
  have he := hf _ ((first_dilation h ha Z t).trans ht)
  rw [loss_dilation h ha] at he
  have hk : quarticForm B δ Q (obs (centredOf S) Z 1) (moments (centredOf S) (stencil Z 0) 0 2 []) =
      Q^2 * (1 - 2 * (t^2 * obs (centredOf S) Z 1) +
        (t^2)^2 * moments (centredOf S) (stencil Z 0) 0 2 [] - (2/(B+2)+δ)) := by
    rw [quarticForm,← ht]
    ring
  exact (mul_nonneg (sq_nonneg Q) (sub_nonneg.mpr he)).trans_eq hk.symm

theorem form_iff (h : Rich S) (ha : A.IsCanonical (centredOf S)) (hb : 0 < B) :
    (∀ Z, 0 ≤ quarticForm B δ (firstCost (centredOf S) Z) (obs (centredOf S) Z 1)
      (moments (centredOf S) (stencil Z 0) 0 2 [])) ↔ AtCost (centredOf S) B δ := by
  constructor
  · intro hf Z hz
    have he := hf Z
    rw [hz,quarticForm] at he
    apply le_of_mul_le_mul_left _ (show 0 < B^2 by positivity)
    unfold loss
    linarith only [he]
  exact fun hf Z => form_at h ha hb Z (fun t => hf ((t:ℂ) • Z))

#print axioms form_at
#print axioms moment_two
#print axioms loss_dilation
#print axioms form_iff
end
end Phase
