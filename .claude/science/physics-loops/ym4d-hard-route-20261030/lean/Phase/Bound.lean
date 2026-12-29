import Threshold

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Phase
noncomputable section

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
    {Ω : E} {T : ℝ≥0 → E →L[ℂ] E}

theorem square_shift (x y : E) (s : ℝ) :
    ‖(s:ℂ) • x - y‖^2 = s^2 * ‖x‖^2 - 2 * s * (⟪x,y⟫_ℂ).re + ‖y‖^2 := by
  rw [norm_sub_sq (𝕜 := ℂ),norm_smul,mul_pow,Complex.norm_real,Real.norm_eq_abs,sq_abs,
    inner_smul_left,Complex.conj_ofReal,mul_assoc]
  simp

theorem loss_form (d : Dynamics T Ω) (x : E) (s : ℝ) :
    2*s * ‖move T x‖^2 ≤
      s^2 * (‖x‖^2 - ‖T 1 x‖^2) + (‖move T x‖^2 - ‖T 1 (move T x)‖^2) := by
  let y := move T x
  have he : (⟪x,y⟫_ℂ).re - (⟪T 1 x,T 1 y⟫_ℂ).re = ‖y‖^2 := by
    rw [← Complex.sub_re,← d.symm,← d.add,← inner_sub_left]
    exact inner_self_eq_norm_sq (𝕜 := ℂ) y
  have h := pow_le_pow_left₀ (norm_nonneg _) (d.contraction 1 ((s:ℂ) • x - y)) 2
  rw [map_sub,map_smul,square_shift,square_shift] at h
  change 2*s * ‖y‖^2 ≤ s^2 * _ + (‖y‖^2 - ‖T 1 y‖^2)
  linarith only [h,congrArg (fun t : ℝ => 2*s*t) he]

def firstCost (σ : TupleFunctional) (Z : PositiveSpan) :=
  (σ.spanExtension (pair Z 0 - pair Z 1)).re

theorem affine_bound {σ : TupleFunctional} (hs : HasUniqueVacuum σ)
    (Z : PositiveSpan) (s : ℝ) :
    4*s - 4*s^2 - 2*s^2 * firstCost σ Z ≤ penalty (obs σ Z 0) (obs σ Z 1) := by
  obtain ⟨p,hr,_⟩ := hs
  let T := timeShift σ p
  let x := posClass σ p Z
  have h := loss_form (dynamics hr) x s
  rw [penalty,firstCost,map_sub,Complex.sub_re,pairing hr,pairing hr,readout hr,readout hr]
  simp only [orbit,Nat.cast_zero,Nat.cast_one,(dynamics hr).zero]
  change 4*s - 4*s^2 - 2*s^2 * (‖x‖^2 - ‖T 1 x‖^2) ≤
    1 - 2 * ‖T 1 (move T x)‖^2 + (‖move T x‖^2)^2
  linarith only [h,sq_nonneg (‖move T x‖^2 - (1-2*s))]

variable {S : CumulantFamily} {A : DecompositionData}

theorem bounded_floor (h : Rich S) (ha : A.IsCanonical (centredOf S))
    (Z : PositiveSpan) {B : ℝ} (hb : 0 ≤ B) (hu : firstCost (centredOf S) Z ≤ B) :
    2 / (B+2) ≤ loss (centredOf S) Z := by
  have := ha.isProb
  let s := 1 / (B+2)
  have hi := integrable_re ha (pair Z 0 - pair Z 1)
  obtain ⟨hj,he⟩ := loss_eq ha Z
  have hh : (∫ x, 4*s - 4*s^2 - 2*s^2 * firstCost (A.comp x) Z ∂A.law) ≤
      loss (centredOf S) Z := by
    rw [← he]
    apply integral_mono ((integrable_const _).sub (hi.const_mul _)) hj
    exact fun x => affine_bound (Excitation.unique h A ha x) Z s
  unfold firstCost at hh hu
  rw [integral_sub (integrable_const _) (hi.const_mul _),integral_const_mul,
    average_re ha,show (∫ _ : A.space, 4*s - 4*s^2 ∂A.law) = 4*s - 4*s^2 by simp] at hh
  have heq : 2 / (B+2) = 4*s - 4*s^2 - 2*s^2 * B := by
    have hp : 0 < B+2 := by positivity
    unfold s
    field_simp
    ring
  rw [heq]
  exact (sub_le_sub_left (mul_le_mul_of_nonneg_left hu (by positivity)) _).trans hh

#print axioms square_shift
#print axioms loss_form
#print axioms affine_bound
#print axioms bounded_floor
end
end Phase
