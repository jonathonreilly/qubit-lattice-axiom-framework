import WilsonScreenScore

/-!
On separated bases the centered changes of density can be multiplied.
Two different subsets give orthogonal functions even when the exterior
multipliers differ.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Response.Screen
open Overlap.Two Fold Wave

variable {N : ℕ} [NeZero N] (β : ℝ)
attribute [local instance] countable prob

def mixed (D : Finset (Face N)) (g : Obs G N) : Obs G N :=
  (∏ p ∈ D, score β p 1) * g

theorem insert_score {D : Finset (Face N)} {p : Face N} (hp : p ∉ D) (g : Obs G N) :
    mixed β (insert p D) g = score β p (mixed β D g) := by
  classical
  rw [mixed,prod_insert hp,mul_assoc]
  ext U
  simp only [score,mixed,transport,ContinuousMap.coe_mk,ContinuousMap.mul_apply,
    ContinuousMap.one_apply,ContinuousMap.sub_apply,ContinuousMap.add_apply,
    ContinuousMap.smul_apply,smul_eq_mul]
  ring

theorem avoid (q : Face N) (D : Finset (Face N))
    (far : ∀ p ∈ D, q.val.1 ∉ Local.nbr p.val.1) {g : Obs G N} (h : outside q g) :
    outside q (mixed β D g) := by
  classical
  induction D using Finset.induction_on with
  | empty => simpa [mixed] using h
  | @insert p D hp ih =>
    rw [insert_score β hp]
    exact score_out β p q (far _ (mem_insert_self _ _))
      (ih fun r hr => far _ (mem_insert_of_mem hr))

variable {D : Finset (Face N)}

omit [NeZero N] in
theorem apart (sep : spaced D) {p : Face N} (hp : p ∈ D)
    {A : Finset (Face N)} (hs : A ⊆ D) (off : p ∉ A) :
    ∀ q ∈ A, p.val.1 ∉ Local.nbr q.val.1 :=
  fun q hq => sep q (hs hq) p hp (by rintro rfl; exact off hq)

theorem split (sep : spaced D) {g : Obs G N} (out : ∀ p ∈ D, outside p g)
    {A : Finset (Face N)} (sub : A ⊆ D) {p : Face N} (hp : p ∈ A) :
    mixed β A g = score β p (mixed β (A.erase p) g) ∧ outside p (mixed β (A.erase p) g) := by
  classical
  refine ⟨?_,avoid β p _ (apart sep (sub hp) ((erase_subset p A).trans sub)
    (notMem_erase p A)) (out p (sub hp))⟩
  simpa only [insert_erase hp] using insert_score β (notMem_erase p A) g

theorem left_zero (sep : spaced D) {g h : Obs G N} (out : ∀ p ∈ D, outside p g)
    (out' : ∀ p ∈ D, outside p h) {A B : Finset (Face N)} (ha : A ⊆ D) (hb : B ⊆ D)
    (diff : ¬ A ⊆ B) :
    test (law G N β) (mixed β A g) (mixed β B h) = 0 := by
  obtain ⟨p,hp,off⟩ := not_subset.mp diff
  obtain ⟨e,a⟩ := split β sep out ha hp
  rw [e]
  exact centered β p a (avoid β p B (apart sep (ha hp) hb off) (out' p (ha hp)))

theorem orthogonal (sep : spaced D) {g h : Obs G N} (out : ∀ p ∈ D, outside p g)
    (out' : ∀ p ∈ D, outside p h) {A B : Finset (Face N)} (ha : A ⊆ D) (hb : B ⊆ D)
    (diff : A ≠ B) :
    test (law G N β) (mixed β A g) (mixed β B h) = 0 := by
  by_cases sub : A ⊆ B
  · rw [symmetry]
    exact left_zero β sep out' out hb ha (fun t => diff (Subset.antisymm sub t))
  exact left_zero β sep out out' ha hb sub

theorem energy (hn : 2 ≤ N) (sep : spaced D) {g : Obs G N} (out : ∀ p ∈ D, outside p g)
    (A : Finset (Face N)) (sub : A ⊆ D) :
    test (law G N β) (mixed β A g) (mixed β A g) ≤
      2^A.card * test (law G N β) g g := by
  classical
  induction A using Finset.induction_on with
  | empty => simp [mixed]
  | @insert p A hp ih =>
    have a := (insert_subset_iff.mp sub).2
    have h := avoid β p _ (apart sep (sub (mem_insert_self _ _)) a hp)
      (out p (sub (mem_insert_self _ _)))
    rw [insert_score β hp,card_insert_of_notMem hp,pow_succ',mul_assoc]
    exact (cost β p hn h).trans (mul_le_mul_of_nonneg_left (ih a) (by norm_num))

#print axioms insert_score
#print axioms avoid
#print axioms orthogonal
#print axioms energy
end ObliqueWilson.Response.Screen
