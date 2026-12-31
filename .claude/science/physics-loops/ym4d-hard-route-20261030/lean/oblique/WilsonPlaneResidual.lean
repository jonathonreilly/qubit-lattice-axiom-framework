import WilsonPlaneQuadratic
import WilsonPlaneLocalize

/-! Approximate the prediction on both walls by its orthogonal
projection on the spatial patch of the near wall. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Tangent
open Fold Wave Information Information.Junction Information.Patch Overlap.Two
open Response
attribute [local instance] Response.countable Response.prob

variable {N : ℕ} [NeZero N]
variable (β : ℝ) (L : Slab N) (s : ℕ) (l : L.a = 5) (op : L.opposed)

def residue : Module.End ℝ (Obs G N) :=
  (1 - (patch N s).given ct β).comp ((both L).given ct β)

theorem residue_apply (f : Obs G N) :
    residue β L s f = (both L).given ct β f -
      (patch N s).given ct β ((both L).given ct β f) := rfl

theorem residue_unit : residue β L s 1 = 0 := by
  rw [residue_apply,Temporal.fixed_one,Temporal.fixed_one,sub_self]

theorem residual_bound (f : Obs G N) {ε : ℝ} (h : ∀ U, |f U| ≤ ε) :
    energyOf β (residue β L s f) ≤ (2*ε)^2 := by
  let g := residue β L s f
  have a := given_abs ct β (both L) f h
  have b := given_abs ct β (patch N s) _ a
  have e (U) : |g U| ≤ 2*ε := by
    rw [two_mul]
    exact (abs_sub _ _).trans (add_le_add (a U) (b U))
  have t := integral_mono (mul_int (law G N β) g g) (integrable_const ((2*ε)^2))
    (fun U => by
      have r := pow_le_pow_left₀ (abs_nonneg _) (e U) 2
      rw [sq_abs,sq (g U)] at r
      exact r)
  simp only [integral_const,probReal_univ,one_smul] at t
  exact t

include l op in
theorem transfer (r : Fin 4 → G.Carrier) (f : Obs G N) (hf : (patch N s).reads f)
    (b : ∀ U, |f U| ≤ 3) :
    energyOf β (residue β L s (halfRatio ct β r (Time.point 5) L true * f)) ≤
      9 * Patch.loss ct β r L s := by
  have hx : (both L).has (Time.point 5) :=
    (at_both L _).mpr (Or.inl ((point_time L l).trans l.symm))
  have a := (patch N s).reads_mono _ (contained s L l) hf
  rw [residue_apply,Junction.pull ct β _ _ f a,
    predict_half ct β r _ L hx op (su_symm 2 (by decide)) (su_cyclic 2 (by decide)) true,
    Junction.pull ct β _ _ f hf,← sub_mul]
  exact (Junction.multiply ct β _ f b).trans
    (mul_le_mul_of_nonneg_right (by norm_num : (3:ℝ)^2 ≤ 9) (integral_nonneg fun _ => mul_self_nonneg _))

#print axioms residual_bound
#print axioms transfer
end ObliqueWilson.Time.Tangent
