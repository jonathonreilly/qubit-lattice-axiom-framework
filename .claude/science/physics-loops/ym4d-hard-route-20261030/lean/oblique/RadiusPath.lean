import RadiusMetric

/-! Count each link once. A path on K sites has at most 4K
link changes. The range of the Wilson weight enters only once
regardless of the length of the words on the separate links. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Spatial
open Response.Screen
open Sweep

namespace Links
open Overlap.Two
variable {a j : ℕ} {v : Obs G N}

variable {D : Finset (Site N)} {M : ℝ}
variable (ne : a ≠ j) (g : neutral j v) (h : spatialTest a j v)
  (d : ∀ x ∈ D, (x 2).val = j) (nn : 0 ≤ M) (r : response β v j M)

abbrev edgeSet (D : Finset (Site N)) := D ×ˢ (univ : Finset (Fin 4))
def restrict (I : Finset (Site N × Fin 4)) (R : Field G N) : Field G N :=
  fun y l => if (y,l) ∈ I then R y l else 1

omit [NeZero N] in
theorem update (I : Finset (Site N × Fin 4)) (R : Field G N) (x : Site N)
    (k : Fin 4) (out : (x,k) ∉ I) :
    restrict (insert (x,k) I) R = changeOne x k (R x k) * restrict I R := by
  funext y l
  by_cases b : y=x ∧ l=k
  · simp [restrict,changeOne,b,out]
  simp [restrict,changeOne,b]

def budget (D : Finset (Site N)) := 32 * Response.scale β * price β D

omit [NeZero N] in
theorem budget_pos : 0 < budget β D :=
  mul_pos (mul_pos (by norm_num) (Response.scale_pos _)) (price_pos _)

include ne g h d nn r

theorem path (R : Field G N) (I : Finset (Site N × Fin 4)) (sub : I ⊆ edgeSet D) :
    dist β v 1 (restrict I R) ≤ (I.card:ℝ)^2 * (budget β D * M) := by
  induction I using Finset.induction_on with
  | empty =>
    rw [dist,show restrict ∅ R = 1 by ext; simp [restrict],sub_self,Q,map_zero]
    simp
  | @insert p I out ih =>
    obtain ⟨x,k⟩ := p
    obtain ⟨mem,u⟩ := insert_subset_iff.mp sub
    have b := (mem_product.mp mem).1
    have s : onSet D (restrict I R) := by
      intro y m
      funext l
      have a : (y,l) ∉ I := fun t => m (mem_product.mp (u t)).1
      simp [restrict,a]
    obtain ⟨n,l,t⟩ := Spin.length β
    have z := segment β ne g h b (d x b) nn r k (t (R x k)) s
    have c : dist β v (restrict I R) (changeOne x k (R x k) * restrict I R) ≤
        (1:ℝ)^2 * (budget β D * M) := by
      rw [one_pow,one_mul,budget,mul_assoc (32 * _)]
      exact z.trans (mul_le_mul_of_nonneg_right l.le (mul_nonneg (price_pos _).le nn))
    rw [update _ _ _ _ out,card_insert_of_notMem out,Nat.cast_add,Nat.cast_one]
    exact Links.add β (by positivity) (by norm_num) (mul_nonneg (budget_pos β).le nn) (ih u) c

theorem travel (R : Field G N) (s : onSet D R) :
    cost β v R ≤ (4*(D.card:ℝ))^2 * (budget β D * M) := by
  have m : restrict (edgeSet D) R = R := by
    funext y l
    by_cases u : y ∈ D <;> simp [restrict,u,s y]
  have t := path β ne g h d nn r R _ (Subset.refl (edgeSet D))
  rw [m,dist,show left 1 v = v by ext; simp [left],card_product,card_univ,
    Fintype.card_fin,Nat.cast_mul,Nat.cast_ofNat,mul_comm _ (4:ℝ)] at t
  exact t

#print axioms update
#print axioms budget_pos
#print axioms path
#print axioms travel
end Links
end Spatial
end ObliqueWilson.Time.Staple.Radius
