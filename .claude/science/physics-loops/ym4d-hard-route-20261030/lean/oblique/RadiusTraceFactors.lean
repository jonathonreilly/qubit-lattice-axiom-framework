import RadiusTraceLetters

/-! A spatial trace has degree four in the selected variables. The cost is uniform in the chosen links. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Seam
open LinkMirror Overlap.Two

variable {B : ℕ} {D F : Fn N} {ι : Type} [Fintype ι] (X : ι → Fn N)
  (u : ∀ i, Upper B (X i))

def cost4 : ℝ := 4^28

theorem cost4_pos : 1 ≤ cost4 := one_le_pow₀ (by norm_num)

def traceFace (p : Face N) (U : Field G N) :=
  1 - YangMills.Wilson.energy G U p

def covers (p : Face N) : Prop :=
  let x := p.val.1
  let a := p.val.2.1
  let b := p.val.2.2
  let seen := fun y i => ∀ j, ∃ l, X l = fun U => coord (U y i) j
  seen x a ∧ seen (x+Tube.axisAt N a) b ∧ seen (x+Tube.axisAt N b) a ∧ seen x b

omit [NeZero N] in
theorem trace_bound (p : Face N) (U : Field G N) : |traceFace p U| ≤ 1 := by
  rw [traceFace,YangMills.Wilson.energy,sub_sub_cancel]
  exact su_bound 2 (by decide) _

include u
theorem trace_price (p : Face N) (h : covers X p) : Price B X 4 cost4 (traceFace p) := by
  obtain ⟨⟨x,a,b⟩,l⟩ := p
  obtain ⟨w,v,y,z⟩ := h
  let g (x : Site N) (i : Fin 4) (U : Field G N) : SU := U x i
  have u₁ := as_letter (g:=g x a) u w
  have u₂ := as_letter (g:=g (x+Tube.axisAt N a) b) u v
  have u₃ := (as_letter (g:=g (x+Tube.axisAt N b) a) u y).inverse
  have u₄ := (as_letter (g:=g x b) u z).inverse
  have q := (Letter.product u (Letter.product u (Letter.product u u₁ u₂) u₃) u₄) 1 1
  simp only [one_mul,mul_one] at q
  have k : (4:ℝ)^4 * (4^4 * (4^4 * (4^4 * 4^4) * 4^4) * 4^4) = cost4 := by
    norm_num [cost4]
  rw [k] at q
  unfold traceFace
  simp only [YangMills.Wilson.energy,sub_sub_cancel]
  exact q

#print axioms cost4_pos
#print axioms trace_bound
#print axioms trace_price
end Seam
end ObliqueWilson.Time.Staple.Radius
