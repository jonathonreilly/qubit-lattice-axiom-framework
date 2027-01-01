import Thermal.PatchWalk
import Thermal.FaceWalk

namespace GapChain.Thermal
open Wilson
noncomputable section
variable {X : Type} {d : Moves X}

def neighbours (d : Moves X) (x y : X) :=
  (∃ a, d x a = y) ∧ ∃ b, d y b = x

theorem linked_insert [DecidableEq X] {s : Finset X} (hs : linkedBy d s)
    {x y : X} (hx : x ∈ s) (h : neighbours d x y) : linkedBy d (insert y s) := by
  refine ⟨Finset.insert_nonempty ..,?_⟩
  intro t ht hu
  by_cases h₁ : (t ∩ s).Nonempty
  · by_cases h₂ : s ⊆ t
    · have hy : y ∉ t := fun hy => hu.2 (Finset.insert_subset hy h₂)
      exact ⟨x,h₂ hx,y,Finset.mem_insert_self ..,hy,h⟩
    have hh : t ∩ s ⊂ s :=
      ⟨Finset.inter_subset_right,fun he => h₂ (he.trans Finset.inter_subset_left)⟩
    obtain ⟨p,hp,q,hq,hn,ha⟩ := hs.2 _ h₁ hh
    exact ⟨p,(Finset.mem_inter.mp hp).1,q,Finset.mem_insert_of_mem hq,
      fun hq' => hn (Finset.mem_inter.mpr ⟨hq',hq⟩),ha⟩
  obtain ⟨p,hp⟩ := ht
  have he : p = y := (Finset.mem_insert.mp (hu.1 hp)).resolve_right
    (fun hn => h₁ ⟨p,Finset.mem_inter.mpr ⟨hp,hn⟩⟩)
  subst p
  exact ⟨y,hp,x,Finset.mem_insert_of_mem hx,
    fun ht => h₁ ⟨x,Finset.mem_inter.mpr ⟨ht,hx⟩⟩,h.2,h.1⟩

theorem maximal_cluster [Fintype X] (d : Moves X) (D : Finset X) {p : X} (hp : p ∈ D) :
    ∃ s : Finset X, linkedBy d s ∧ p ∈ s ∧ s ⊆ D ∧
      ∀ x ∈ s, ∀ y ∈ D, neighbours d x y → y ∈ s := by
  classical
  let F := (linkedSets d).filter (fun s => p ∈ s ∧ s ⊆ D)
  have h : linkedBy d {p} := by
    refine ⟨Finset.singleton_nonempty p,?_⟩
    rintro t ⟨x,hx⟩ ht
    have he : x = p := Finset.mem_singleton.mp (ht.1 hx)
    exact (ht.2 (Finset.singleton_subset_iff.mpr (he ▸ hx))).elim
  have hn : F.Nonempty := ⟨{p},Finset.mem_filter.mpr
    ⟨(mem_linkedSets _ _).mpr h,Finset.mem_singleton_self _,Finset.singleton_subset_iff.mpr hp⟩⟩
  obtain ⟨s,hs,hm⟩ := F.exists_max_image Finset.card hn
  obtain ⟨hc,hp',hd⟩ := Finset.mem_filter.mp hs
  have hl := (mem_linkedSets d s).mp hc
  refine ⟨s,hl,hp',hd,?_⟩
  intro x hx y hy he
  by_contra hny
  have hi : insert y s ∈ F := Finset.mem_filter.mpr
    ⟨(mem_linkedSets _ _).mpr (linked_insert hl hx he),
      Finset.mem_insert_of_mem hp',Finset.insert_subset hy hd⟩
  have hb := hm _ hi
  rw [Finset.card_insert_of_notMem hny] at hb
  omega

variable {N : Sides}

abbrev CrossMove := Option Dir × Option Dir × Plane

def crossCode : CrossMove ↪ Fin 512 :=
  Classical.choice (Function.Embedding.nonempty_of_card_le (by
    unfold CrossMove Dir
    rw [Fintype.card_prod,Fintype.card_prod,show Fintype.card Plane = 6 by decide]
    norm_num))

def crossStep (N : Sides) : Option Dir → Equiv.Perm (Site N)
  | none => Equiv.refl _
  | some i => stepBijection N i

def cubeMoves (N : Sides) : Moves (Site N × Plane) := fun p k =>
  let : Nonempty CrossMove := ⟨none,none,⟨(0,1),by decide⟩⟩
  let r := Function.invFun crossCode k
  (crossStep N r.2.1 ((crossStep N r.1).symm p.1),r.2.2)

theorem cross_neighbours (x : Site N) (a b : Option Dir) (p q : Plane) :
    neighbours (cubeMoves N) (crossStep N a x,p) (crossStep N b x,q) := by
  let : Nonempty CrossMove := ⟨none,none,⟨(0,1),by decide⟩⟩
  have h (i j : Option Dir) (u v : Plane) :
      ∃ k, cubeMoves N (crossStep N i x,u) k = (crossStep N j x,v) := by
    refine ⟨crossCode (i,j,v),?_⟩
    simp only [cubeMoves,Function.leftInverse_invFun crossCode.injective (i,j,v),
      Equiv.symm_apply_apply]
  exact ⟨h _ _ _ _,h _ _ _ _⟩

#print axioms linked_insert
#print axioms maximal_cluster
#print axioms cross_neighbours
end
end GapChain.Thermal
