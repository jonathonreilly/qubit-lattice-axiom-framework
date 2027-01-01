import RadiusPinGeometry

/-! Determine the orientations as well as the base for a term affected by both turns. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Pin
open Overlap.Two Tangent Spatial.Spin Information.Junction Columns

open Tube
omit [NeZero N]

theorem reach_witness {x y : Site N} {a b : Fin 4} {s t : Bool}
    (h : reaches y x a b s t) :
    ∃ r : Site N, (r = 0 ∨ r = offset b t) ∧ x + r + lead N a s = y ∧
      (r 1 = 0 ∨ r 1 = 1 ∨ r 1 = -1) := by
  rcases h with e|e
  · exact ⟨0,Or.inl rfl,by rw [add_zero,e],Or.inl rfl⟩
  exact ⟨_,Or.inr rfl,e,component b t⟩

theorem only_one (hn : 5 ≤ N) {x : Site N} {b : Fin 4} {s t u v : Bool}
    (l : reaches (axisAt N 1) x 2 b s t)
    (r : reaches (-axisAt N 1) x 0 b u v) :
    x = 0 ∧ b = 1 ∧ s = true ∧ t = true ∧ u = true ∧ v = false := by
  obtain ⟨m,p,w,g⟩ := reach_witness l
  obtain ⟨n,q,h,j⟩ := reach_witness r
  have a := congrFun w 1
  have d := congrFun h 1
  have y : lead N 2 s 1 = 0 := by cases s <;> simp [lead,axisAt]
  have z : lead N 0 u 1 = 0 := by cases u <;> simp [lead,axisAt]
  simp only [Pi.add_apply,y,z,Pi.neg_apply,axisAt,Pi.single_eq_same] at a d
  obtain ⟨e,f⟩ := extremes hn g j (by linear_combination a-d)
  obtain ⟨rfl,rfl,rfl⟩ := end_eq hn p (s:=true) e
  obtain ⟨_,rfl,rfl⟩ := end_eq hn q (s:=false) f
  have A : x + lead N 2 s = 0 := by
    change x + axisAt N 1 + lead N 2 s = axisAt N 1 at w
    rw [add_right_comm] at w
    exact add_right_cancel (w.trans (zero_add _).symm)
  have D : x + lead N 0 u = 0 := by
    rw [show (offset 1 false : Site N) = -axisAt N 1 by simp [offset,axisAt,Pi.single_neg]] at h
    rw [add_right_comm] at h
    exact add_right_cancel (h.trans (zero_add _).symm)
  have k : lead N 2 s = lead N 0 u := add_left_cancel (A.trans D.symm)
  have ze := z1 (N:=N) (by omega)
  cases s <;> cases u
  · have h := congrFun k 2
    simp [lead,axisAt,ze] at h
  · have h := congrFun k 2
    simp [lead,axisAt,ze] at h
  · have h := congrFun k 0
    simp [lead,axisAt,ze] at h
  simp [lead] at A
  exact ⟨A,rfl,rfl,rfl,rfl,rfl⟩

#print axioms reach_witness
#print axioms only_one
end Pin
end ObliqueWilson.Time.Staple.Radius
