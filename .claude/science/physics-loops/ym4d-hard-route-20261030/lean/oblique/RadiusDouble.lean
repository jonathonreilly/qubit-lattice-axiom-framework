import RadiusClass

/-! A rational bound on the normalized trace reachable by
successive doublings. It makes the word length proportional
to the reciprocal chord length at small angles. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Matrix
namespace ObliqueWilson.Time.Staple.Radius.Spatial.Spin
open Response Overlap.Two

def reach (x : ℝ) : ℕ → SU → Prop
  | 0,t => τ t = x
  | n+1,t => ∃ a b : SU, reach x n a ∧ reach x n b ∧ t = a*b

def level (z : ℝ) := max 0 ((1-z)/(1+z))

theorem level_lt {z : ℝ} (h : 0 < z) : level z < 1 := by
  rw [level,max_lt_iff]
  exact ⟨zero_lt_one,(div_lt_one (by positivity)).mpr (by linarith only [h])⟩

theorem drop {z : ℝ} (h : 0 < z) : 2*level z ^ 2 - 1 ≤ level (4*z) := by
  have m := le_max_left (0:ℝ) ((1-4*z)/(1+4*z))
  rcases le_total 1 z with e|e
  · have a : level z = 0 := max_eq_left (div_nonpos_of_nonpos_of_nonneg
      (by linarith only [e]) (by positivity))
    rw [a,level]
    linarith only [m]
  have a : level z = (1-z)/(1+z) := max_eq_right (div_nonneg
    (by linarith only [e]) (by positivity))
  rw [a,level]
  refine le_trans ?_ (le_max_right _ _)
  field_simp
  nlinarith only [show 0 ≤ z^2 * (2-z) by exact mul_nonneg (sq_nonneg _) (by linarith only [e])]

theorem doubling {x : ℝ} (lo : 0 ≤ x) (hi : x < 1) (n : ℕ) (t : SU)
    (e : τ t = level (4^n*((1-x)/(1+x)))) : reach x n t := by
  have p : 0 < (1-x)/(1+x) := div_pos (by linarith only [hi]) (by positivity)
  induction n generalizing t with
  | zero =>
    have k : (1-(1-x)/(1+x))/(1+(1-x)/(1+x)) = x := by
      field_simp
      ring
    rw [pow_zero,one_mul,level,k,max_eq_right lo] at e
    exact e
  | succ n ih =>
    let z := (4:ℝ)^n*((1-x)/(1+x))
    have m : 0 < z := by unfold z; positivity
    rw [pow_succ',mul_assoc] at e
    have r : 2*level z ^ 2 - 1 ≤ τ t := e.symm ▸ drop m
    obtain ⟨a,b,l,u,d⟩ := pair (le_max_left _ _) (level_lt m) t r
    exact ⟨a,b,ih a l,ih b u,d⟩

#print axioms level_lt
#print axioms drop
#print axioms doubling
end ObliqueWilson.Time.Staple.Radius.Spatial.Spin
