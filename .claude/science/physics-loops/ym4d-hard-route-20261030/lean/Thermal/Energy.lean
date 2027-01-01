import Thermal.VacuumForm

/-! The price of varying a multiplier in one transfer step. -/

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {R : Box}

def jump (β : ℝ) (u f : C(Slice R, ℝ)) :=
  ∫ z, transferKernel β R z * (u z.1 * u z.2) * (f z.1 - f z.2)^2
    ∂(sliceHaar R).prod (sliceHaar R)

theorem jump_eq {β : ℝ} (hb : 0 ≤ β) (u f : C(Slice R, ℝ)) :
    jump β u f = 2 * (form β (f^2*u) u - form β (f*u) (f*u)) := by
  let A (g h : C(Slice R, ℝ)) (z : Slice R × Slice R) :=
    transferKernel β R z * (g z.1 * h z.2)
  have hi (g h) : Integrable (A g h) ((sliceHaar R).prod (sliceHaar R)) :=
    Continuous.integrable_of_hasCompactSupport (by unfold A; fun_prop) (HasCompactSupport.of_compactSpace _)
  have he : jump β u f = form β (f^2*u) u + form β u (f^2*u) - 2 * form β (f*u) (f*u) := by
    unfold jump form
    rw [← integral_add (hi _ _) (hi _ _),← integral_const_mul,
      ← integral_sub (by exact (hi (f^2*u) u).add (hi u (f^2*u))) (by exact (hi (f*u) (f*u)).const_mul 2)]
    apply integral_congr_ae
    filter_upwards with z
    simp only [A,ContinuousMap.mul_apply,ContinuousMap.pow_apply]
    ring
  rw [he,form_symm hb u]
  ring

theorem jump_lower {β q : ℝ} (hb : 0 ≤ β) {u : C(Slice R, ℝ)} (h : OddBound β q u)
    (f : C(Slice R, ℝ)) {b : Bits} (hs : ∀ x, f (seam R b * x) = -f x) :
    2 * (1-q) * ‖transfer β R‖ * ‖trial (f*u)‖^2 ≤ jump β u f := by
  rw [jump_eq hb]
  linarith only [h.lower f,h.upper f b hs]

theorem scalar_budget {β a c x D : ℝ} (hb : 0 ≤ β) (ha : 0 ≤ a) (hx : x ≤ a * D) :
    β * x * Real.exp (-β*D) ≤ a * (c * Real.exp (-β*D) + Real.exp (-c)) := by
  have he := Real.add_one_le_exp (β*D-c)
  have h : (β*D-c) * Real.exp (-β*D) ≤ Real.exp (-c) := by
    have hu := mul_le_mul_of_nonneg_right (by linarith : β*D-c ≤ Real.exp (β*D-c))
      (Real.exp_pos (-β*D)).le
    rwa [← Real.exp_add,show β*D-c + -β*D = -c by ring] at hu
  linarith only [mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left hx hb)
    (Real.exp_pos (-β*D)).le,mul_le_mul_of_nonneg_left h ha]

#print axioms jump_eq
#print axioms jump_lower
#print axioms scalar_budget
end
end GapChain.Thermal
