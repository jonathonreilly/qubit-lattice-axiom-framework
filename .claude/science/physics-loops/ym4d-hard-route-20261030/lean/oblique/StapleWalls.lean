import StapleConditional
import WilsonPlanePast
import WilsonShearGram

/-! A test of the closed slab sees a past insertion through
the two boundary planes. This identity has no smallness restriction. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple
open Fold Wave Information Response Columns Shear
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

theorem screen (L : Slab N) (hf : L.around.reads f)
    {g : Obs G N} (hg : L.closed.reads g) :
    bil β g f = bil β g ((both L).given ct β f) := by
  have a : Cylinder.forward L g := by
    intro U V h
    refine Band.same_kept L.depth hg fun i u => h i ?_
    change 3 ≤ L.depth.r i
    exact of_decide_eq_true u
  have k := Smeared.two_walls L β g a
  exact calc
    _ = bil β ((L.around.given ct β) g) f := by
      rw [Columns.sym,Columns.sym β _ f]
      exact (project_test _ _ _ _ _ _ hf).symm
    _ = bil β ((both L).given ct β g) f := by rw [k]
    _ = _ := Band.self_project L.depth ct β Split.wall g f

theorem through (L : Slab N) (hf : L.around.reads f)
    (A : Region N) (incl : A.sub L.closed) :
    Q β (A.given ct β f) ≤ Q β (A.given ct β ((both L).given ct β f)) := by
  let g := A.given ct β f
  have hg : A.reads g := project_kept _ _ _ _ _
  apply min_square (law G N β)
  exact calc
    bil β g (A.given ct β ((both L).given ct β f)) =
        bil β g ((both L).given ct β f) := project_test _ _ _ _ _ _ hg
    _ = bil β g f := (screen β L hf (A.reads_mono _ incl hg)).symm
    _ = bil β g g := (project_test _ _ _ _ f _ hg).symm

theorem walls_eq (L : Slab N) (hf : L.around.reads f) :
    Q β ((both L).given ct β f) = Q β (L.closed.given ct β f) := by
  have incl : (both L).sub L.closed := by
    intro x hx
    rw [at_both] at hx
    rw [L.in_closed]
    have := L.span
    omega
  have k : (both L).reads ((both L).given ct β f) := project_kept _ _ _ _ _
  apply le_antisymm
  · apply min_square (law G N β)
    exact (project_test _ _ _ _ _ _ ((both L).reads_mono _ incl k)).trans
      (project_test _ _ _ _ f _ k).symm
  have z := through β L hf L.closed (fun _ x => x)
  rwa [show L.closed.given ct β ((both L).given ct β f) = (both L).given ct β f from
    Wave.fixed _ _ _ ((both L).reads_mono _ incl k)] at z

variable {B d : ℕ} (per : N = 2*B) (lo : 4 ≤ d) (hi : d+4 ≤ B) (h : f ∈ oddSlab)

include h in
theorem behind : (slab per lo hi).around.reads f := by
  have k := Shear.source per lo hi h lo le_rfl
  rw [front,sub_self,slide_zero] at k
  let L := slab per lo hi
  let R : Region N := ⟨L.depth,fun i => decide (i=0)⟩
  refine R.reads_mono L.around ?_ k
  intro x hx
  simp only [R,Slab.around,Region.has,decide_eq_true_eq] at hx ⊢
  omega

include h in
theorem walls :
    Q β ((both (slab per lo hi)).given ct β f) = V β f (2*d) := by
  rw [walls_eq β _ (behind per lo hi h)]
  have a := Shear.diagonal β per lo hi h lo le_rfl
  rwa [predictAt,front,sub_self,slide_zero] at a

#print axioms screen
#print axioms through
#print axioms walls_eq
#print axioms walls
end ObliqueWilson.Time.Staple
