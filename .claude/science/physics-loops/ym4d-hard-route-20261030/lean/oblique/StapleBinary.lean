import StapleErrors

/-! Apply the error comparison after subtracting the projection
onto the shared planes. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple
open Fold Wave Information Response Columns Shear
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}
namespace Binary
variable {A B H : Region N} {K : ℝ} (hp : 0 ≤ K) (a : Compare β A B H K)
  {x y : Obs G N} (r : A.reads x) (t : B.reads y)

def factor (K : ℝ) := 1 - 1/(16*K^2)

theorem range_factor {K : ℝ} (h : 1 ≤ K) : 0 < factor K ∧ factor K < 1 := by
  have pos : 0 < K := by linarith
  have p : 0 < 16*K^2 := by positivity
  refine ⟨sub_pos.mpr ((div_lt_iff₀ p).mpr ?_),sub_lt_self _ (by positivity)⟩
  nlinarith only [h]

include a r in
theorem conditional (k : 1 ≤ K) (ha : H.sub A) (hb : H.sub B) :
    Q β (B.given ct β x) - Q β (H.given ct β x) ≤
      factor K * (Q β x - Q β (H.given ct β x)) := by
  let z := H.given ct β x
  let v := B.given ct β x
  have h : H.reads z := project_kept _ _ _ _ _
  have l := H.reads_mono _ ha h
  have u := H.reads_mono _ hb h
  have b : B.reads v := project_kept _ _ _ _ _
  have hx : A.reads (x-z) := by
    intro U V
    simp only [ContinuousMap.sub_apply,r U V,l U V]
  have hy : B.reads (v-z) := by
    intro U V
    simp only [ContinuousMap.sub_apply,b U V,u U V]
  have zero : H.given ct β (x-z) = 0 := by
    rw [map_sub,show H.given ct β z = z from Wave.fixed _ _ _ h,show H.given ct β x = z from rfl,
      sub_self]
  have f : B.given ct β (x-z) = v-z := by
    rw [map_sub,show B.given ct β z = z from Wave.fixed _ _ _ u]
  have t : Q β (v-z) ≤ Q β (x-z) := by rw [← f]; exact Strip.ceiling _ _ _
  have s := loss β (by linarith only [k]) a hx hy zero t
  have e : Q β (x-z) = Q β x - Q β z :=
    difference β x z (project_test _ _ _ _ x _ h).symm
  have j : Q β (x-v) = Q β x - Q β v :=
    difference β x v (project_test _ _ _ _ x _ b).symm
  rw [sub_sub_sub_cancel_right,e,j] at s
  have d : 0 < K := by linarith
  change Q β v - Q β z ≤ factor K * (Q β x - Q β z)
  rw [factor,sub_mul,one_mul,one_div,inv_mul_eq_div]
  have t' := (div_le_iff₀ (by positivity : 0 < 16*K^2)).mpr
    (show Q β x - Q β z ≤ (Q β x - Q β v) * (16*K^2) by linarith only [s])
  linarith only [t']

open Strip

def Questions (N : ℕ) [NeZero N] (s : ℕ) (K : ℝ) : Prop :=
  ∀ (L : Slab N) (j : ℕ), L.a+s = j → j+s = L.b →
    ∀ R : Finset ℕ, R.card ≤ 2 → (∀ i ∈ R, i ≤ L.a ∨ L.b ≤ i) →
      Compare β (edges L R) (planes N (insert j R)) (planes N R) K

theorem window {s : ℕ} (k : 1 ≤ K) (a : Questions β N s K) :
    Strip.Window β N s (factor K) := by
  intro L j l u R d e x b
  refine conditional β (a L j l u R d e) b k ?_ ?_
  · intro i h
    exact (ends _ _ i).mpr (Or.inr (Or.inr ((has i _).mp h)))
  · intro i h
    exact (has i _).mpr (mem_insert_of_mem ((has i _).mp h))

#print axioms conditional
#print axioms window
end Binary
end ObliqueWilson.Time.Staple
