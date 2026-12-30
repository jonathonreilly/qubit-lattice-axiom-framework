import WilsonTimeDichotomy
import WilsonControl

/-!
A control for inferences from the shape of a time correlation.
This is a kernel with two paths on a circle. It is not derived
from any Wilson law or asserted to arise from any field theory.
-/
noncomputable section
open MeasureTheory Real Finset StressCharge
namespace ObliqueWilson.Time.Critical
open ObliqueWilson.Time.Dyadic

def profile (t : ℝ) := 1 / (3*t^8)
def circle (H t : ℝ) := profile t + profile (2*H-t)

theorem symmetry (H t : ℝ) : circle H (2*H-t) = circle H t := by
  simp [circle,add_comm]

theorem stress (t : ℝ) : (Control.data.u t).pair 0 0 = profile t := by
  simp [Control.data,Control.column,FaceRay.Shell.pair,FaceRay.Shell.Z,profile]
  ring

theorem live : 0 < Z Control.data 0 := by
  rw [Z,stress,profile]
  have := R_pos (0+8)
  positivity

theorem supported : Dyadic.supported Control.data StressControl.model := by
  have h : ∀ᵐ x ∂Control.μ, x ∈ Set.Ioi (0:ℝ) :=
    (withDensity_absolutelyContinuous _ _).ae_le (ae_restrict_mem measurableSet_Ioi)
  filter_upwards [h] with x hx
  have a : 0 < x := hx
  have b : 0 < Control.energy x := a.trans_le (le_max_left _ _)
  exact ⟨Set.mem_Ici.mpr b.le,b⟩

variable {ι : Type*} (I : Finset ι) (w t : ι → ℝ)

theorem hankel (ht : ∀ i ∈ I, 0 < t i) :
    0 ≤ ∑ i ∈ I, ∑ j ∈ I, w i * w j * profile (t i + t j) := by
  let f (i j : ι) (z : ℝ) := w i * w j * exp (-(t i+t j)*Control.energy z)
  have h (i) (hi : i ∈ I) (j) (hj : j ∈ I) : Integrable (f i j) Control.μ :=
    (Control.law.finite _ (add_pos (ht i hi) (ht j hj))).const_mul _
  have e : (∑ i ∈ I, ∑ j ∈ I, w i * w j * profile (t i + t j)) =
      ∫ z, ∑ i ∈ I, ∑ j ∈ I, f i j z ∂Control.μ := by
    rw [integral_finsetSum _ (fun i hi => integrable_finsetSum _ (h i hi))]
    apply sum_congr rfl
    intro i hi
    rw [integral_finsetSum _ (h i hi)]
    apply sum_congr rfl
    intro j hj
    simp only [f,integral_const_mul,Control.mass _ (add_pos (ht i hi) (ht j hj)),profile]
  rw [e]
  apply integral_nonneg
  intro z
  have a := sq_nonneg (∑ i ∈ I, w i * exp (-t i * Control.energy z))
  apply a.trans_eq
  rw [sq,sum_mul]
  apply sum_congr rfl
  intro i _
  rw [mul_sum]
  apply sum_congr rfl
  intro j _
  simp only [f,neg_add,add_mul,exp_add]
  ring

theorem periodic (H : ℝ) (ht : ∀ i ∈ I, 0 < t i ∧ t i < H) :
    0 ≤ ∑ i ∈ I, ∑ j ∈ I, w i * w j * circle H (t i + t j) := by
  have a := hankel I w t (fun i hi => (ht i hi).1)
  have b := hankel I w (fun i => H-t i) (fun i hi => sub_pos.mpr (ht i hi).2)
  apply (add_nonneg a b).trans_eq
  rw [← sum_add_distrib]
  apply sum_congr rfl
  intro i _
  rw [← sum_add_distrib]
  apply sum_congr rfl
  intro j _
  rw [circle,mul_add,show H-t i+(H-t j) = 2*H-(t i+t j) by ring]

#print axioms stress
#print axioms supported
#print axioms hankel
#print axioms periodic
end ObliqueWilson.Time.Critical
