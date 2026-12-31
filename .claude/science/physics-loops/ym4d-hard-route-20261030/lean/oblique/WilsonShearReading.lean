import WilsonShearCone

/-! A bound on a curl reading in terms of an earlier spatial average.
Only the first moment is used in converting the time signal. -/
noncomputable section
open MeasureTheory Real Finset StressCharge
namespace ObliqueWilson.Time.Shear.Smear
variable {α : Type*} [MeasurableSpace α] {p : FaceRay.Data α}

variable (K : Momentum p) {A : Axis}

theorem curl_bound (r : ℝ) (hr : 0 < r) : (p.u (4*r)).H ≤ 4 * M K r := by
  have a := FaceRay.support (a:=0) p (show 0 < 3*r by positivity) (show 0 < 4*r by positivity)
  rw [exp_zero,one_mul,sub_zero,one_mul] at a
  have h := (p.u (4*r)).bounds
  have b := h.2.2.2
  rw [p.derivative _ (by positivity)] at b
  linarith only [a,b,h.1,(sandwich K hr).1]

theorem read_bound (curl : ∀ r : ℝ, 0 < r → A.signal r = (p.u r).H) (j : ℕ) :
    reading A (j+2) ≤ 4 * 4^8 * (R j ^ 8 * M K (R j)) := by
  have a : R (j+2) = 4*R j := by unfold R; rw [pow_add]; ring
  rw [reading,curl _ (R_pos _),a]
  refine (mul_le_mul_of_nonneg_left (curl_bound K _ (R_pos j))
    (by positivity : 0 ≤ (4 * R j)^8)).trans ?_
  exact le_of_eq (by ring)

#print axioms curl_bound
#print axioms read_bound
end ObliqueWilson.Time.Shear.Smear
