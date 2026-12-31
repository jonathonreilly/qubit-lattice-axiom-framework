import WilsonSliceSpatialPair
import WilsonResponseVariance

/-!
An affine combination of plaquette energies as a trial observable.
The contact bound controls the coefficients, even after optimizing
the constant and allowing cancellations of either sign.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Curvature
open Fold Wave Response
attribute [local instance] Response.countable Response.prob

variable {N : ℕ} [NeZero N] (β : ℝ)

def offsetMark (a : ℕ) : Obs G N := ⟨mark G (-point a),mark_cont ct _⟩

def response (a b : ℕ) :=
  test (law G N β) (offsetMark a - offsetMark b)

def affine (t : Face N → ℝ) (z : ℝ) :=
  Response.source t - ContinuousMap.const _ z

def centered (p : Face N) : Obs G N :=
  Response.face p - ContinuousMap.const _ (∫ U, Response.face p U ∂law G N β)

variable (a b : ℕ)

theorem respond (g : Obs G N) : response β a b g = read β g a - read β g b := by
  rw [response,symmetry,map_sub]
  rfl

theorem ignore (z : ℝ) : response (N:=N) β a b (ContinuousMap.const _ z) = 0 := by
  have k (j : ℕ) : read β (ContinuousMap.const _ z : Obs G N) j =
      ∫ U, mark G 0 U * z ∂law G N β := by
    rw [← translate_int (-point j) ct β (fun U => mark G 0 U * z)]
    simp only [read,translate_mark,add_zero,ContinuousMap.const_apply]
  rw [respond,k,k,sub_self]

theorem linear (D : Finset (Face N)) (t : Face N → ℝ) (z : ℝ)
    (supp : ∀ p ∉ D, t p = 0) :
    response β a b (affine t z) = ∑ p ∈ D, t p * response β a b (centered β p) := by
  rw [affine,map_sub,ignore,sub_zero,Response.source,map_sum,← sum_subset (subset_univ D)]
  · simp only [map_smul,smul_eq_mul,centered,map_sub,ignore,sub_zero]
  intro p _ hp
  rw [supp p hp,zero_smul,map_zero]

theorem coefficients (hn : 2 ≤ N) (D : Finset (Face N)) (t : Face N → ℝ) (z : ℝ)
    (supp : ∀ p ∉ D, t p = 0) :
    evidence β (affine t z) a b ≤ penalty β * ∑ p ∈ D, response β a b (centered β p)^2 := by
  let μ := law G N β
  let g := affine t z
  let y := fun p : Face N => response β a b (centered β p)
  have r : (∑ p ∈ D, t p^2) ≤ penalty β * energyOf β g :=
    regression β hn t (ContinuousMap.const _ z) D (fun _ _ _ _ _ => rfl)
  have k : 0 ≤ ∑ p ∈ D, y p^2 := sum_nonneg fun _ _ => sq_nonneg _
  rw [evidence,← respond,linear β a b D t z supp]
  rcases ((Wave.square μ).pos g).eq_or_lt with e|e
  · rw [show energyOf β (affine t z) = 0 from e.symm,div_zero]
    exact mul_nonneg (by unfold penalty; positivity) k
  apply (div_le_iff₀ e).mpr
  refine (sum_mul_sq_le_sq_mul_sq D t y).trans ?_
  exact (mul_le_mul_of_nonneg_right r k).trans_eq (mul_right_comm _ _ _)

#print axioms respond
#print axioms linear
#print axioms coefficients
end ObliqueWilson.Time.Curvature
