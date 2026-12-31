import WilsonPlaneFaceRead

/-! At most eighty contributions, padded to the same fixed array
at all periods. The sum has no dependence on the last layer. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Cylinder
open Fold Wave Information Information.Junction Overlap.Two
open Response
attribute [local instance] Response.countable Response.prob
open Temporal
attribute [local instance] suCompact

variable {N : ℕ} {S : Finset (Link N)}

def priceMap (β : ℝ) : C((Fin 80 → ℝ),ℝ) :=
  ⟨fun v => Real.exp (-β * ∑ i, v i),by fun_prop⟩

def priceReader (β : ℝ) := (diff.vec (Fin 80)).post (priceMap β)

theorem pad (β : ℝ) (A : Finset (Face N)) (ha : A.card ≤ 80)
    (f : Face N → Field G N → ℝ) (h : ∀ p ∈ A, diff.uses S (f p)) :
    (priceReader β).uses S (fun U => Real.exp (-β * ∑ p ∈ A, f p U)) := by
  classical
  let e : A ↪ Fin 80 := A.equivFin.toEmbedding.trans (Fin.castLEEmb ha)
  let v := fun p : A => f p.val
  let g := Function.extend e v (fun _ _ => 0)
  have q (p : A) : g (e p) = v p := e.injective.extend_apply _ _ _
  have k (j) (m : j ∉ Set.range e) : g j = fun _ => 0 :=
    Function.extend_apply' _ _ j m
  have b (j) : diff.uses S (g j) := by
    by_cases a : j ∈ Set.range e
    · obtain ⟨p,rfl⟩ := a
      rw [q]
      exact h p p.property
    rw [k j a]
    exact zero_diff _
  have w (U) : ∑ p ∈ A, f p U = ∑ j, g j U := by
    rw [← sum_attach A (fun p => f p U),attach_eq_univ]
    apply Fintype.sum_of_injective e e.injective
    · intro j u
      rw [k j u]
    intro p
    rw [q]
  simp_rw [w]
  exact Reader.uses.post (priceMap β) (Reader.uses.vec b)

open Split
variable [NeZero N] (L : Slab N) (x : Site N) {i : Fin 4} (hi : i ≠ 2)
  (hx : L.a ≤ (x 2).val) (fit : (x 2).val+1 < L.b)
include fit in
theorem see_repair (β : ℝ) (r : SU)
    (all : ∀ y : Site N, L.a ≤ (y 2).val → (y 2).val ≤ (x 2).val → ∀ j, (y,j) ∈ S) :
    (priceReader β).uses S (repair L x hi β r) := by
  have v : (others L x hi).card ≤ 80 := (card_le_card
    (fun _ e => ((mem_others L x hi).mp e).1)).trans (Local.count_affected _)
  refine pad β _ v (effect L x (i:=i) r) (fun p hp => see_effect _ _ _ _ _ (see _ ?_))
  obtain ⟨_,ne,a,b⟩ := (mem_others L x hi).mp hp
  have u := other_face L x hi fit ne a b
  obtain ⟨⟨y,c,d⟩,e⟩ := p
  simp only [whole,Information.upper] at b
  exact ⟨all _ b.1.1 u.1 _,all _ b.2.1.1 u.2.1 _,all _ b.2.2.1 u.2.2 _,all _ b.1.1 u.1 _⟩

#print axioms pad
#print axioms see_repair
end ObliqueWilson.Time.Cylinder
