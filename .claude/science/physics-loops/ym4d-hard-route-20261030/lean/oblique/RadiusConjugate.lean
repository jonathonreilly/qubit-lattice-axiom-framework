import RadiusMatrix

/-! Equal trace gives conjugacy or the inverse relation.
The inverse case needs no choice of an eigenbasis. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Matrix
namespace ObliqueWilson.Time.Staple.Radius.Spatial.Spin
open Response Overlap.Two

theorem plus (t : SU) :
    t.val + (t⁻¹).val = ((2*τ t : ℝ) : ℂ) • (1 : Matrix (Fin 2) (Fin 2) ℂ) := by
  change t.val + t.valᴴ = _
  unfold τ G
  rw [reTrace,shape t]
  ext i j
  fin_cases i <;> fin_cases j <;> apply Complex.ext <;> simp [block] <;> ring

theorem diff (s t : SU) :
    s.val - t.val = block (s.val 0 0 - t.val 0 0) (s.val 0 1 - t.val 0 1) := by
  rw [shape s,shape t]
  ext i j
  fin_cases i <;> fin_cases j <;> simp [block]
  ring

theorem intertwine (s t : SU) (h : τ s = τ t) :
    s.val * (s.val-(t⁻¹).val) = (s.val-(t⁻¹).val) * t.val := by
  have e : s.val + (s⁻¹).val = t.val + (t⁻¹).val := by rw [plus,plus,h]
  have m := congrArg (fun A => s.val * A) e
  have a : s.val * (s⁻¹).val = 1 := congrArg Subtype.val (mul_inv_cancel s)
  have b : (t⁻¹).val * t.val = 1 := congrArg Subtype.val (inv_mul_cancel t)
  simp only [mul_add,a] at m
  rw [mul_sub,sub_mul,b]
  linear_combination (norm:=abel) m

theorem equal (s t : SU) (h : τ s = τ t) :
    t = s⁻¹ ∨ ∃ g : SU, t = g⁻¹ * s * g := by
  by_cases m : s.val - (t⁻¹).val = 0
  · have e : s = t⁻¹ := Subtype.ext (sub_eq_zero.mp m)
    simp [e]
  right
  rw [diff] at m
  obtain ⟨g,r,_,k⟩ := normalize _ _ m
  rw [← diff] at k
  have e : g*t = s*g := by
    apply Subtype.ext
    change g.val*t.val = s.val*g.val
    rw [k,smul_mul_assoc,mul_smul_comm,intertwine s t h]
  exact ⟨g,by rw [mul_assoc,← e,inv_mul_cancel_left]⟩

#print axioms plus
#print axioms diff
#print axioms intertwine
#print axioms equal
end ObliqueWilson.Time.Staple.Radius.Spatial.Spin
