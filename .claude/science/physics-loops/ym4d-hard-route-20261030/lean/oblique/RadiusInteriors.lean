import RadiusReflectFaces

/-! Assign half the constant from each crossing face
to either side. Away from the cuts a face belongs to just
one side and reads only internal links there. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace LinkMirror
open Overlap.Two

variable {B : ℕ}

theorem adjacent {x : Site N} {i j : Fin 4} (ne : i ≠ j)
    (a : active B x i) (b : active B x j) : active B (x + Pi.single i 1) j := by
  by_cases e : i = 2
  · subst i
    have h := a.2 rfl
    have t : (x 2 + 1).val ≤ (x 2).val + 1 := by
      rw [show x 2 + 1 = ↑((x 2).val + 1:ℕ) by simp,ZMod.val_natCast]
      exact Nat.mod_le _ _
    simp only [active,Pi.add_apply,Pi.single_eq_same]
    exact ⟨t.trans_lt h,fun r => (ne r.symm).elim⟩
  simpa [active,Ne.symm e] using b

theorem internal {p : Face N} (a : (p.val.1 2).val < B) (h : ¬crosses B p) :
    reads B (fun U => YangMills.Wilson.energy G U p) := by
  obtain ⟨⟨x,i,j⟩,k⟩ := p
  change i < j at k
  change (x 2).val < B at a
  have t : (i = 2 ∨ j = 2) → (x 2).val+1 < B := by
    intro u
    have r : (x 2).val+1 ≠ B := fun e => h ⟨u,Or.inl e⟩
    omega
  have b : active B x i := ⟨a,fun e => t (.inl e)⟩
  have d : active B x j := ⟨a,fun e => t (.inr e)⟩
  intro U V e
  simp only [YangMills.Wilson.energy,e x i b,e x j d,e _ _ (adjacent k.ne b d),
    e _ _ (adjacent k.ne' d b)]

open scoped Classical in
def share (B : ℕ) (p : Face N) (U : Field G N) : ℝ :=
  if crosses B p then 1/2
  else if (p.val.1 2).val < B then YangMills.Wilson.energy G U p else 0

def half (B : ℕ) (U : Field G N) := ∑ p, share B p U

theorem part_cont (B : ℕ) : Continuous (half (N:=N) B) := by
  apply continuous_finsetSum
  intro p _
  unfold share
  split_ifs
  · exact continuous_const
  · exact face_cont G ct p
  exact continuous_const

theorem part_reads (B : ℕ) : reads B (half (N:=N) B) := by
  intro U V e
  apply sum_congr rfl
  intro p _
  unfold share
  split_ifs with k a
  · rfl
  · exact internal a k U V e
  rfl

#print axioms adjacent
#print axioms internal
#print axioms part_cont
#print axioms part_reads
end LinkMirror
end ObliqueWilson.Time.Staple.Radius
