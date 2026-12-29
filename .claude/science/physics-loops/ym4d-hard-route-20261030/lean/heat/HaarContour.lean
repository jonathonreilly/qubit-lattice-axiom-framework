import HaarSwitch

/-!
Local posterior erasure and finite volume error. The decoder uses
only internal faces. In particular it does not use the exterior's
marginal density. The graph can include several disjoint boxes.
-/
noncomputable section
open Finset Real
namespace HaarLists.Box

variable {F E I : Type*} [DecidableEq E] (P : Interaction F E I)

inductive Touch (D M : Finset E) : E → Prop where
  | start (i) : i ∈ D → i ∈ M → Touch D M i
  | next (i j f) : Touch D M i → i ∈ P.support f → j ∈ P.support f →
    j ∈ D → Touch D M j

def escapes (D M B : Finset E) : Prop :=
  ∃ i ∈ B, Touch P D M i

open scoped Classical in
def inside [Fintype E] (M B D : Finset E) : Finset E :=
  if escapes P D M B then ∅ else univ.filter (Touch P D M)

variable [Fintype E] [DecidableEq I]

omit [DecidableEq E] [DecidableEq I] in
theorem safe (M B D : Finset E) (i : E) (hi : i ∈ B) :
    i ∉ inside P M B D := by
  classical
  unfold inside
  split
  · simp
  · exact fun h => ‹¬escapes P D M B› ⟨i,hi,(mem_filter.mp h).2⟩

omit [DecidableEq E] in
theorem closed (M B : Finset E) (u : Pair E I) :
    Closed P (inside P M B (diff u)) u.1 u.2 := by
  classical
  intro f
  unfold inside
  split
  · simp
  · rintro ⟨i,hi,t⟩ j hj h
    by_contra bad
    have tj := Touch.next i j f (mem_filter.mp t).2 hi hj
      (show j ∈ diff u from mem_filter.mpr ⟨mem_univ _,bad⟩)
    exact h (mem_filter.mpr ⟨mem_univ _,tj⟩)

theorem recover (M B : Finset E) (u : Pair E I) (h : ¬ escapes P (diff u) M B)
    (i : E) (hi : i ∈ M) :
    put (inside P M B (diff u)) u.2 u.1 i = u.2 i := by
  classical
  by_cases eq : u.1 i = u.2 i
  · simp [put,eq]
  · have t := Touch.start (P := P) (D := diff u) i (mem_filter.mpr ⟨mem_univ _,eq⟩) hi
    simp [put,inside,h,t]

variable [Fintype I] [Fintype F]

/-- The contribution from a specified component with prescribed
alternative labels, compared with the free partition function. -/
theorem erase_bound (s : Finset E) (x k : E → I)
    (A : Finset (E → I))
    (hc : ∀ y ∈ A, Closed P s x y)
    (fixed : ∀ y ∈ A, ∀ i ∈ s, y i = k i)
    {t : ℝ} (ht : 0 ≤ t) (lt : t ≤ 1) :
    ∑ y ∈ A, exp (-energy P y) ≤
    exp (t * (energy P x - energy P (put s k x))) * ∑ y, exp (-energy P y) := by
  have sub (S : Finset (E → I)) : ∑ y ∈ S, exp (-energy P y) ≤ ∑ y, exp (-energy P y) :=
    sum_le_sum_of_subset_of_nonneg (subset_univ _) (fun y _ _ => (exp_pos _).le)
  let δ := energy P x - energy P (put s k x)
  rcases le_total 0 δ with h | h
  · apply (sub A).trans
    exact le_mul_of_one_le_left (sum_nonneg (fun _ _ => (exp_pos _).le))
      (one_le_exp_iff.mpr (mul_nonneg ht h))
  have inj : Set.InjOn (put s x) ↑A := by
    intro y hy z hz eq
    funext e
    by_cases r : e ∈ s
    · rw [fixed y hy e r,fixed z hz e r]
    · simpa [put,r] using congrFun eq e
  apply le_trans _ (mul_le_mul_of_nonneg_left (sub (A.image (put s x))) (exp_pos _).le)
  rw [sum_image inj,mul_sum]
  apply sum_le_sum
  intro y hy
  rw [← exp_add]
  apply exp_monotone
  have a : energy P (put s x y) - energy P y = δ :=
    change P s x y k (hc y hy) (fixed y hy)
  change -energy P y ≤ t*δ + -energy P (put s x y)
  nlinarith [mul_nonneg (sub_nonneg.mpr lt) (neg_nonneg.mpr h)]

/- The observable may be a product on any number of disjoint
interiors. Only the boundary cost is allowed to differ. -/
open scoped Classical in
theorem transport (M B : Finset E) (b g : (E → I) → ℝ)
    (boundary : ∀ x y, (∀ i ∈ B, x i = y i) → b x = b y)
    (mark : ∀ x y, (∀ i ∈ M, x i = y i) → g x = g y)
    (K : ℝ) (bound : ∀ x, |g x| ≤ K) :
    |(∑ u : Pair E I, weight P b u * g u.1) -
      ∑ u : Pair E I, weight P b u * g u.2| ≤
      2*K * ∑ u : Pair E I, if escapes P (diff u) M B then weight P b u else 0 := by
  classical
  have ext (u : Pair E I) : b (put (inside P M B (diff u)) u.2 u.1) = b u.1 := by
    apply boundary; intro i hi
    simp [put,safe P M B (diff u) i hi]
  have h := switch P b (inside P M B) (closed P M B) ext (fun u => g u.1)
  rw [← h, ← sum_sub_distrib,mul_sum]
  apply (abs_sum_le_sum_abs _ _).trans
  apply sum_le_sum
  intro u _
  by_cases o : escapes P (diff u) M B
  · let v := (swap (inside P M B (diff u)) u).1
    rw [if_pos o, ← mul_sub,abs_mul,abs_of_pos (show 0 < weight P b u from exp_pos _), mul_comm (2*K)]
    apply mul_le_mul_of_nonneg_left _ (exp_pos _).le
    exact (abs_sub (g v) (g u.2)).trans (by linarith only [bound v,bound u.2])
  · have a := mark _ _ (recover P M B u o)
    simp [swap,a,o]

#print axioms transport
#print axioms closed
#print axioms recover
#print axioms erase_bound
end HaarLists.Box
