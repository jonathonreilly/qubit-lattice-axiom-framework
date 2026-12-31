import WilsonPlaneEliminate

/-! Count distinct links at the last time. All earlier links may
be used in a correction. Only the finitely many slots that are
actually read need to be retained upon lowering the last time. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Cylinder
open Fold Wave Information Information.Junction Overlap.Two
open Response
attribute [local instance] Response.countable Response.prob
open Temporal
attribute [local instance] suCompact

variable {N : ℕ} {S T : Finset (Link N)} {t k : ℕ} {R : Reader ℝ} {f : Obs G N}

def layer (t : ℕ) (S : Finset (Link N)) := S.filter (fun e => (e.1 2).val = t)
def inRange (t : ℕ) (S : Finset (Link N)) :=
  ∀ e ∈ S, 5 ≤ (e.1 2).val ∧ (e.1 2).val ≤ t

structure Level (t k : ℕ) (S : Finset (Link N)) : Prop where
  ok : inRange t S
  full : ∀ y : Site N, 5 ≤ (y 2).val → (y 2).val < t → ∀ j, (y,j) ∈ S
  count : (layer t S).card ≤ k

theorem Reader.uses.increase (a : R.uses S f) (b : S ⊆ T) : R.uses T f := by
  obtain ⟨p,u,c,e⟩ := a
  refine ⟨p,u,fun i => ?_,e⟩
  rcases c i with v|⟨x,h,w⟩
  · exact Or.inl v
  exact Or.inr ⟨x,b h,w⟩

theorem thicken [NeZero N] (a : R.uses S f) (b : inRange t S) :
    ∃ T, Level t (Fintype.card R.I) T ∧ R.uses T f := by
  obtain ⟨V,v,m,k⟩ := a.thin
  let W := univ.filter (fun e : Link N => 5 ≤ (e.1 2).val ∧ (e.1 2).val < t)
  refine ⟨V ∪ W,⟨?_,?_,?_⟩,k.increase subset_union_left⟩
  · intro e h
    rcases mem_union.mp h with u|u
    · exact b e (v u)
    obtain ⟨_,d,r⟩ := mem_filter.mp u
    exact ⟨d,r.le⟩
  · intro y hy hy' i
    exact mem_union.mpr (Or.inr (mem_filter.mpr ⟨mem_univ _,hy,hy'⟩))
  apply le_trans _ m
  apply card_le_card
  intro e h
  obtain ⟨z,w⟩ := mem_filter.mp h
  exact (mem_union.mp z).resolve_right (fun u => ((mem_filter.mp u).2.2).ne w)

theorem Level.remove (b : Level t (k+1) S) {x : Link N} (h : x ∈ layer t S) :
    Level t k (S.erase x) := by
  refine ⟨fun e m => b.ok e (mem_erase.mp m).2,?_,?_⟩
  · intro y d u j
    have w := (mem_filter.mp h).2
    exact mem_erase.mpr ⟨fun q => u.ne ((congrArg (fun v : Link N => (v.1 2).val) q).trans w),
      b.full y d u j⟩
  have r : layer t (S.erase x) = (layer t S).erase x := by
    ext e
    simp [layer,and_assoc]
  rw [r,card_erase_of_mem h]
  exact Nat.sub_le_iff_le_add.mpr b.count

theorem lower_level (b : Level (t+1) 0 S) : inRange t S := by
  intro e h
  refine ⟨(b.ok e h).1,?_⟩
  have a : (e.1 2).val ≠ t+1 := fun z => (not_lt_of_ge b.count)
    (card_pos.mpr ⟨e,mem_filter.mpr ⟨h,z⟩⟩)
  exact Nat.le_of_lt_succ (lt_of_le_of_ne (b.ok e h).2 a)

#print axioms thicken
#print axioms Level.remove
#print axioms lower_level
end ObliqueWilson.Time.Cylinder
