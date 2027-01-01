import RadiusConsecutiveSplit

/-! Away from its base plane each half reads only sites at coordinate zero in axis zero. This records the information needed about neighboring electric loops. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Noise
open Columns

omit [NeZero N]

def within (s : Bool) (x : Site N) :=
  x 2 = 0 ∨ x 2 = (if s then 1 else -1) ∧ x 0 = 0

variable {s : Bool} {b : Fin 4} {U W : Field G N}
    (h : ∀ x, within s x → U x = W x) (hb : b ≠ 2) (hc : b ≠ 0)
include h hb

theorem mag_agree (u v : Bool) : plaquette U 0 b u v = plaquette W 0 b u v := by
  have a (x : Site N) (e : x 2 = 0) := h x (.inl e)
  have z := a 0 rfl
  have y := a (offset 0 u) (by simp [offset])
  have t := a (offset b v) (by simp [offset,Ne.symm hb])
  have p := a (offset 0 u - Pi.single b 1) (by simp [offset,Ne.symm hb])
  have q := a (offset b v - Pi.single 0 1) (by simp [offset,Ne.symm hb])
  have w := a (0 - Pi.single b 1) (by simp [Ne.symm hb])
  have k := a (0 - Pi.single 0 1) (by simp)
  simp only [plaquette,Shear.edge,z,y,t,p,q,w,k]

include hc
theorem elec_agree (t : Bool) : plaquette U 2 b s t = plaquette W 2 b s t := by
  have z := h 0 (.inl rfl)
  have y := h (offset 2 s) (.inr (by simp [offset]))
  have p := h (offset 2 s - Pi.single b 1) (.inr (by simp [offset,Ne.symm hb,Ne.symm hc]))
  have k := h (0 - Pi.single b 1) (.inl (by simp [Ne.symm hb]))
  have r (x : Site N) (e : x 2 = 0) (d : x 0 = 0) : Shear.edge U x 2 s = Shear.edge W x 2 s := by
    unfold Shear.edge
    split_ifs with a
    · rw [h x (.inl e)]
    rw [h _ (.inr (by simp [e,d,a]))]
  rw [plaquette,plaquette,r _ rfl rfl,r _ (by simp [offset,Ne.symm hb])
    (by simp [offset,Ne.symm hc])]
  simp only [Shear.edge,z,y,p,k]

omit hb hc in
theorem petal_agree : petal N s U = petal N s W := by
  have a (i : Fin 4) (d : i ≠ 2) (e : i ≠ 0) :
      orientedAt U i s = orientedAt W i s := by
    simp only [orientedAt,leaf,mag_agree h d,elec_agree h d e]
  exact congrArg₂ (· + ·) (a 1 (by decide) (by decide)) (a 3 (by decide) (by decide))

#print axioms mag_agree
#print axioms elec_agree
#print axioms petal_agree
end Noise
end ObliqueWilson.Time.Staple.Radius
