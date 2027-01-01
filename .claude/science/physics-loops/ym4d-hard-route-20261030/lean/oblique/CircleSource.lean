import CircleTest

/-! Identification of the entries with one fixed point source in
the four-dimensional comparison. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear
namespace Circle
variable {N : ℕ} [NeZero N]

def point (t : ZMod N) : Comparison.Coeff N := fun z x y =>
  if z=0 then if x=t then if y=0 then 1 else 0 else 0 else 0

theorem matrix (x y : ZMod N) : cov (point x) (point y) = K x y := by
  simp [cov,line,form,point,mul_ite]
  simp [K,wrap]

theorem slice (f : ZMod N → ℝ) (x : ZMod N) :
    ∑ y, |K x y * line f f| ≤ 2 * line f f := by
  simp_rw [abs_mul,abs_of_nonneg (bound f).1,← sum_mul]
  exact mul_le_mul_of_nonneg_right (absolute x) (bound f).1

theorem source (L : Mesh) (n k : ℕ) :
    pairAt L n k = -cov (point (0 : ZMod (side L n))) (point k) := by
  rw [matrix,pairAt]

#print axioms matrix
#print axioms slice
#print axioms source
end Circle
end ObliqueWilson.Time.Shear.Probe.LocalTime
