import RadiusSparse

/-! A simultaneous lower bound without any factor depending
on the number of sites. Each rotation has its own active part.
Each active part may have an arbitrary exterior offset. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Spatial
open Response.Screen
variable (p : Face N) (i : Move)

variable {a j : ℕ} {v : Obs G N} {D : Finset (Face N)} {F : Face N → Obs G N}

structure Modes (j : ℕ) (v : Obs G N) (D : Finset (Face N)) (F : Face N → Obs G N) : Prop where
  sep : Response.spaced D
  plane : ∀ p ∈ D, (p.val.1 2).val = j
  offset : ∀ p ∈ D, Response.outside p (v-F p)
  angle : ∀ p ∈ D, ∃ i : Move, mode β p i (F p)
  sparse : ∀ p ∈ D, ∀ q ∈ D, p ≠ q → Response.outside q (F p) ∨ Response.outside p (F q)

theorem simultaneous (h : Modes β j v D F) (r : (Sweep.wallsAt N a j).reads v) :
    ∃ w : Trial N, w.pinned a j ∧
      (gapStep β)^2 / 24 * (∑ p ∈ D, Q β (F p)) ≤ 2*w.gain β v - w.cost β := by
  have d (p) (hp : p ∈ D) :
      ∃ k : Move, gapStep β ^ 2 * Q β (F p) ≤ Q β (Screen.jump β p k v) ∧
        diagonal β p k (Screen.jump β p k v) ≤ 24 * Q β (Screen.jump β p k v) := by
    obtain ⟨k,u⟩ := h.angle p hp
    exact best β p k u (h.offset p hp)
  choose! m t using d
  let w : Trial N := ⟨D,h.sep,m,fun p => piece β p (m p) v⟩
  refine ⟨w,⟨h.plane,?_⟩,?_⟩
  · intro p _ U V
    have e : v (rot β p (m p) ((Sweep.wallsAt N a j).join U V)) =
        v (rot β p (m p) U) := by
      apply Band.same_kept _ r
      intro x k
      funext l
      exact congrArg (fun y : Fin 4 → Overlap.Two.SU =>
        moves (Response.choose β) p (m p).1.castSucc (m p).2 (m p).2 x l * y l)
        (if_pos k)
    change (1/24:ℝ) * (v ((Sweep.wallsAt N a j).join U V) -
      v (rot β p (m p) ((Sweep.wallsAt N a j).join U V))) = _
    rw [e,show v ((Sweep.wallsAt N a j).join U V) = v U from r U V]
    rfl
  have eq (p) (hp : p ∈ D) :
      ∑ q ∈ D, w.entry β p q = diagonal β p (m p) (piece β p (m p) v) := by
    rw [sum_eq_single_of_mem p hp]
    · simp [Trial.entry,w]
    intro q hq ne
    rw [Trial.entry,if_neg (Ne.symm ne)]
    change bil β (Screen.jump β q (m q) (piece β p (m p) v))
      (Screen.jump β p (m p) (piece β q (m q) v)) = 0
    rcases h.sparse p hp q hq (Ne.symm ne) with y|y
    · rw [Spatial.vanish β p _ q _ (h.offset p hp) y,Columns.sym,map_zero]
    rw [Spatial.vanish β q _ p _ (h.offset q hq) y,map_zero]
  rw [Trial.gain,Trial.cost,mul_sum,mul_sum,← sum_sub_distrib]
  apply sum_le_sum
  intro p hp
  rw [eq p hp]
  refine le_trans ?_ (pay β p (m p) (t p hp).2)
  linarith only [(t p hp).1]

theorem loss (hn : 2 ≤ N) (h : Modes β j v D F) (r : (Sweep.wallsAt N a j).reads v) :
    (gapStep β)^2 / 24 * (∑ p ∈ D, Q β (F p)) ≤ Sweep.innovation β j v := by
  obtain ⟨w,u,d⟩ := simultaneous β h r
  exact d.trans (w.lower β hn u.1 v)

#print axioms simultaneous
#print axioms loss
end Spatial
end ObliqueWilson.Time.Staple.Radius
