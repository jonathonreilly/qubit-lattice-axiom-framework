import WilsonPlaneFreeze
import WilsonPlaneLocalMove

/-! The full set of earlier links may be inserted temporarily.
Restrict the output of a latest-link expansion before recursing. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Filter
namespace ObliqueWilson.Time.LocalTrial
open Fold Wave Information Information.Junction Information.Patch Overlap.Two
open Response Cylinder
attribute [local instance] Response.countable Response.prob Cylinder.suCompact

variable {N : ℕ} [NeZero N]
open scoped Classical

structure Box (t k d : ℕ) (S : Finset (Link N)) : Prop where
  ok : inRange t S
  thin : (layer t S).card ≤ k
  near : confined d S

variable {t k d : ℕ} {S : Finset (Link N)} {e : Link N}

theorem fill (b : Box t k d S) :
    ∃ T : Finset (Link N), S ⊆ T ∧ Level t k T := by
  let A := univ.filter (fun y : Link N => 5 ≤ (y.1 2).val ∧ (y.1 2).val < t)
  refine ⟨S ∪ A,subset_union_left,⟨?_,?_,?_⟩⟩
  · intro y m
    rcases mem_union.mp m with h|h
    · exact b.ok y h
    have a := (mem_filter.mp h).2
    exact ⟨a.1,a.2.le⟩
  · intro y a c i
    exact mem_union.mpr (Or.inr (mem_filter.mpr ⟨mem_univ _,a,c⟩))
  apply le_trans _ b.thin
  apply card_le_card
  intro y m
  obtain ⟨p,v⟩ := mem_filter.mp m
  exact mem_filter.mpr ⟨(mem_union.mp p).resolve_right
    (fun h => ((mem_filter.mp h).2.2).ne v),v⟩

omit [NeZero N] in
theorem restrict_level (b : Level t k S) (d : ℕ) :
    Box t k d (S.filter fun e => withinRange d e.1) := by
  refine ⟨fun y m => b.ok _ (mem_filter.mp m).1,?_,fun y m => (mem_filter.mp m).2⟩
  apply le_trans _ b.count
  apply card_le_card
  intro y m
  obtain ⟨p,v⟩ := mem_filter.mp m
  exact mem_filter.mpr ⟨(mem_filter.mp p).1,v⟩

theorem cut_link (b : Box t (k+1) d S) (a : e ∈ layer t S) :
    Box t k d (S.erase e) := by
  obtain ⟨T,p,u⟩ := fill b
  obtain ⟨m,v⟩ := mem_filter.mp a
  have w := u.remove (x:=e) (mem_filter.mpr ⟨p m,v⟩)
  refine ⟨fun y h => b.ok _ (mem_erase.mp h).2,?_,fun y h => b.near _ (mem_erase.mp h).2⟩
  apply le_trans _ w.count
  exact card_le_card (filter_subset_filter _ (erase_subset_erase _ p))

#print axioms fill
#print axioms restrict_level
#print axioms cut_link
end ObliqueWilson.Time.LocalTrial
