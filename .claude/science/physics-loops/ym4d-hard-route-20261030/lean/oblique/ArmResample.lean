import ArmGram

/-! Erase sites in pairs under transverse reflection. The retained
region always contains D. The two Haar averages compose by
intersection, including when the erased sets overlap. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

variable (D : Region N)

def keep (S : Finset (Site N)) : Region N :=
  Patch.mask (fun x => D.has x ∨ x ∉ S ∧ Fold.mirror x ∉ S) (by
    intro x
    simp only [Region.has,D.d.stable,mirror_mirror,and_comm])

omit [NeZero N] in
theorem kept_at (S : Finset (Site N)) (x : Site N) :
    (keep D S).has x ↔ D.has x ∨ x ∉ S ∧ Fold.mirror x ∉ S :=
  Patch.in_mask _ _ _

omit [NeZero N] in
theorem retains (S : Finset (Site N)) : D.sub (keep D S) :=
  fun x h => (kept_at D S x).mpr (Or.inl h)

omit [NeZero N] in
theorem intersection (S T : Finset (Site N)) (x : Site N) :
    (keep D (S ∪ T)).has x ↔ (keep D S).has x ∧ (keep D T).has x := by
  rw [kept_at,kept_at,kept_at]
  simp only [mem_union]
  tauto

theorem haar_fixed (A : Region N) (f : Obs G N) (h : A.reads f) : A.avg f = f := by
  ext U
  change (∫ V, f (A.join U V) ∂base G N) = _
  have e (V) : f (A.join U V) = f U := h U V
  simp only [e,integral_const,probReal_univ,one_smul]

theorem haar_inter (A B C : Region N)
    (h : ∀ x, C.has x ↔ A.has x ∧ B.has x) (f : Obs G N) :
    A.avg (B.avg f) = C.avg f := by
  have a : C.sub A := fun x e => ((h x).mp e).1
  have b : C.sub B := fun x e => ((h x).mp e).2
  have r : C.reads (A.avg (B.avg f)) := by
    intro U V
    change (∫ W, B.avg f (A.join (C.join U V) W) ∂base G N) =
      ∫ W, B.avg f (A.join U W) ∂base G N
    apply integral_congr_ae
    filter_upwards with W
    apply Band.same_kept B.d (B.reads_avg f)
    intro x hx
    by_cases k : A.has x
    · have m := (h x).mpr ⟨k,hx⟩
      exact (if_pos k).trans ((if_pos m).trans (if_pos k).symm)
    exact (if_neg k).trans (if_neg k).symm
  rw [← haar_fixed C _ r,C.tower A a,C.tower B b]

theorem haar_step (S : Finset (Site N)) (x : Site N) (f : Obs G N) :
    (keep D {x}).avg ((keep D S).avg f) = (keep D (insert x S)).avg f := by
  rw [← singleton_union]
  exact haar_inter _ _ _ (intersection D {x} S) f

#print axioms intersection
#print axioms haar_inter
#print axioms haar_step
end Arm
end ObliqueWilson.Time.Shear.Ward
