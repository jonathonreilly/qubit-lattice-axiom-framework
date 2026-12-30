import WilsonResponseString

/-! Select enough disjoint tests on any collection of distinct sites. -/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Response
open Overlap.Two Fold Wave
open Local

variable {N : ℕ} [NeZero N] (β : ℝ) (d : Step) (p : Face N)
attribute [local instance] countable prob

omit [NeZero N] in
theorem incidence (x y : Site N) : x ∈ src y ↔ y ∈ dst x := by
  simp only [src,dst,mem_insert,mem_image,mem_univ,true_and]
  constructor
  · rintro (rfl|⟨a,rfl⟩)
    · exact Or.inl rfl
    exact Or.inr ⟨a,sub_add_cancel _ _⟩
  · rintro (rfl|⟨a,rfl⟩)
    · exact Or.inl rfl
    exact Or.inr ⟨a,add_sub_cancel_right _ _⟩

omit [NeZero N] in
theorem exchange {x y : Site N} (h : x ∈ nbr y) : y ∈ nbr x := by
  obtain ⟨z,hz,hy⟩ := mem_biUnion.mp h
  exact mem_biUnion.mpr ⟨z,(incidence z x).mpr hy,(incidence z y).mp hz⟩

def bases (D : Finset (Face N)) := D.image (fun p => p.val.1)

omit [NeZero N] in
theorem select (D : Finset (Face N)) :
    ∃ S ⊆ D, spaced S ∧ (bases D).card ≤ S.card * 25 := by
  classical
  let F := D.powerset.filter spaced
  have t : F.Nonempty := ⟨∅,mem_filter.mpr ⟨mem_powerset.mpr (empty_subset _),
    fun _ h => by simp at h⟩⟩
  obtain ⟨S,hS,maximal⟩ := exists_max_image F card t
  obtain ⟨s,sep⟩ := mem_filter.mp hS
  have sub := mem_powerset.mp s
  refine ⟨S,sub,sep,?_⟩
  let B := S.biUnion (fun p => nbr p.val.1)
  have cover : bases D ⊆ B := by
    intro z hz
    obtain ⟨p,hp,rfl⟩ := mem_image.mp hz
    by_contra e
    have far (q) (hq : q ∈ S) : p.val.1 ∉ nbr q.val.1 :=
      fun k => e (mem_biUnion.mpr ⟨q,hq,k⟩)
    have np : p ∉ S := fun k => far p k (self_nbr _)
    have ok : spaced (insert p S) := by
      intro a ha b hb ne
      rcases mem_insert.mp ha with rfl|ka
      · rcases mem_insert.mp hb with rfl|hb
        · exact (ne rfl).elim
        exact fun k => far b hb (exchange k)
      rcases mem_insert.mp hb with rfl|kb
      · exact far a ka
      exact sep a ka b kb ne
    have k := maximal (insert p S) (mem_filter.mpr ⟨mem_powerset.mpr (insert_subset hp sub),ok⟩)
    rw [card_insert_of_notMem np] at k
    omega
  calc
    _ ≤ B.card := card_le_card cover
    _ ≤ ∑ p ∈ S, (nbr p.val.1).card := card_biUnion_le
    _ ≤ ∑ _ ∈ S, 25 := sum_le_sum fun p _ => count_nbr p.val.1
    _ = _ := by rw [sum_const,smul_eq_mul]

theorem decay (hn : 2 ≤ N) (f g : Obs G N) (D : Finset (Face N))
    (lin : ∀ p ∈ D, harmonic (choose β) p f) (out : ∀ p ∈ D, outside p g) :
    test (law G N β) f g ^ 2 ≤
      factor β ^ ((bases D).card / 25) * (test (law G N β) f f * test (law G N β) g g) := by
  obtain ⟨S,sub,h,b⟩ := select D
  apply (many β hn f g S h (fun p hp => lin p (sub hp)) (fun p hp => out p (sub hp))).trans
  apply mul_le_mul_of_nonneg_right _ (mul_nonneg ((Wave.square _).pos _) ((Wave.square _).pos _))
  exact pow_le_pow_of_le_one (factor_bounds β).1 (factor_bounds β).2.le (by omega)

#print axioms select
#print axioms decay
end ObliqueWilson.Response
