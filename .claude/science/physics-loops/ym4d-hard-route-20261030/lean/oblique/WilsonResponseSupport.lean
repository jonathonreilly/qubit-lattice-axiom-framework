import WilsonResponseProbe

/-! Finite range of the dual system without a mixing assumption. -/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Response
open Overlap.Two Fold Wave
open Local

variable {N : ℕ} [NeZero N] (β : ℝ) (d : Step) (p : Face N)
attribute [local instance] countable prob

omit [NeZero N] in
theorem loop_eq {U V : Field G N} (h : ∀ x ∈ dst p.val.1, U x = V x) :
    loop p U = loop p V := by
  obtain ⟨⟨x,a,b⟩,ab⟩ := p
  change ∀ k ∈ dst x, U k = V k at h
  have t (i : Fin 4) : U (x+Pi.single i 1) = V (x+Pi.single i 1) :=
    h _ (mem_insert_of_mem (mem_image_of_mem _ (mem_univ i)))
  simp only [loop,t,h _ (mem_insert_self _ _)]

variable (j : Fin 4) (s u : Bool)

theorem ratio (U : Field G N) :
    weight β (turn d p j s u U) / weight β U =
    Real.exp (β * ∑ q ∈ affected p.val.1, (energy G U q - energy G (turn d p j s u U) q)) := by
  unfold weight
  rw [← Real.exp_sub]
  congr 1
  have h : ∑ q ∈ affected p.val.1, (energy G U q - energy G (turn d p j s u U) q) =
      action G U - action G (turn d p j s u U) := by
    rw [action,action,← sum_sub_distrib]
    apply sum_subset (filter_subset _ _)
    intro q a b
    exact sub_eq_zero.mpr (far_face _ q (fun k => b (mem_filter.mpr ⟨a,k⟩))
      (unchanged d p j s u U))
  rw [h]
  ring

theorem local_part {U V : Field G N} (h : ∀ x ∈ nbr p.val.1, U x = V x) :
    part β d p j s u U = part β d p j s u V := by
  have k (x : Site N) (hx : x ∈ nbr p.val.1) :
      turn d p j (!s) (!u) U x = turn d p j (!s) (!u) V x := by
    funext a
    exact congrArg (fun w : Fin 4 → SU => moves d p j (!s) (!u) x a * w a) (h x hx)
  have r : loop p (turn d p j (!s) (!u) U) = loop p (turn d p j (!s) (!u) V) :=
    loop_eq p (fun x hx => k x (mem_biUnion.mpr ⟨_,mem_insert_self _ _,hx⟩))
  simp only [part,ContinuousMap.coe_mk,r,ratio]
  apply congrArg (_ * ·)
  apply congrArg Real.exp
  apply congrArg (β * ·)
  apply sum_congr rfl
  intro q hq
  have m (x) (hx : x ∈ dst q.val.1) : x ∈ nbr p.val.1 :=
    mem_biUnion.mpr ⟨q.val.1,(mem_filter.mp hq).2,hx⟩
  rw [Local.read_face q (fun x hx => h x (m x hx)),Local.read_face q (fun x hx => k x (m x hx))]

theorem locality {U V : Field G N} (h : ∀ x ∈ nbr p.val.1, U x = V x) :
    probe β d p U = probe β d p V := by
  simp only [probe,diff,ContinuousMap.neg_apply,ContinuousMap.sum_apply,
    ContinuousMap.sub_apply,local_part β d p _ _ _ h]

def near (q : Face N) := q.val.1 ∈ nbr p.val.1 ∧ p.val.1 ∈ nbr q.val.1

theorem sparse (q : Face N) (e : ¬near p q) :
    test (law G N β) (probe β d p) (probe β d q) = 0 := by
  by_cases h : p.val.1 ∈ nbr q.val.1
  · rw [symmetry]
    apply blind
    intro U V z
    exact locality β d p (fun x hx => z x (by rintro rfl; exact e ⟨hx,h⟩))
  apply blind
  intro U V z
  exact locality β d q (fun x hx => z x (by rintro rfl; exact h hx))

open Classical in
theorem degree : (univ.filter (near p)).card ≤ 400 := by
  let F := nbr p.val.1 ×ˢ (univ : Finset (Fin 4 × Fin 4))
  have h : (univ.filter (near p)).card ≤ F.card := by
    apply card_le_card_of_injOn Subtype.val
    · exact fun q hq => mem_product.mpr ⟨(mem_filter.mp hq).2.1,mem_univ _⟩
    · exact Subtype.val_injective.injOn
  unfold F at h
  rw [card_product,card_univ,Fintype.card_prod,Fintype.card_fin] at h
  exact h.trans (Nat.mul_le_mul_right _ (count_nbr _))

#print axioms ratio
#print axioms locality
#print axioms sparse
#print axioms degree
end ObliqueWilson.Response
