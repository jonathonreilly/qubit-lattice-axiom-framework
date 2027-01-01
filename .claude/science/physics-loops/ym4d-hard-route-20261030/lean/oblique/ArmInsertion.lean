import ArmSum

/-! Replace the full shear at one endpoint, with a test at the
other end that may have arbitrary spatial support. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

variable {B t : ℕ} (per : N = 2*B) (lo : 4 ≤ t) (hi : t+4 ≤ B)
  {h : Obs G N} (nh : near h)

include per lo hi nh in
theorem insertion (bp : 1 ≤ β) {q : ℕ} (large : 3 ≤ q) (fit : 2*q+3 < N) :
    (bil β (slide 2 (t:ZMod N) h) (stress β N + wallScore β (2*q+3) N))^2 ≤
      9 * (cost β q * gram β t h) := by
  let L : Slab N := ⟨5,5+B,by decide,by omega,by omega⟩
  have op : L.opposed := by change 5+B+(5+B) = N+(5+5); omega
  rw [← stress_eq,wallScore,← combine_add]
  apply combine_bound
  intro j i b
  have v : i ≠ 2 := by rcases b with rfl|rfl <;> decide
  have z : i ≠ 0 := by rcases b with rfl|rfl <;> decide
  constructor
  · exact loss_bound β per lo hi nh L rfl op j i v z bp large fit
  rw [switched β i,mirror_slide i v,← mirror_gram β i v t h]
  exact loss_bound β per lo hi (mirror_near i v nh) L rfl op j i v z bp large fit

omit [NeZero N] in
theorem stress_odd : stress β N ∈ oddSlab := oddSlab.smul_mem β odd

omit [NeZero N] in
theorem reverses : theta 0 (stress β N) = -stress β N := by
  rw [(stress_odd β).2,mul_zero,slide_zero]

omit [NeZero N] in
theorem reverse_slide (z : ZMod N) (f : Obs G N) :
    theta 0 (slide 2 z f) = slide 2 (-z) (theta 0 f) := by
  ext U
  have e : rev 0 (Pi.single 2 z) = Pi.single 2 (-z) := by
    funext k
    by_cases h : k = 2 <;> simp [rev,h]
  change f (Fold.move (Pi.single 2 z) (Time.reflect 0 U)) =
    f (Time.reflect 0 (Fold.move (Pi.single 2 (-z)) U))
  rw [rev_move,e]

theorem gram_time (t : ℕ) (h : Obs G N) :
    gram β t h = bil β (slide 2 ((↑(t+t)):ZMod N) h) (theta 0 h) := by
  rw [gram,reverse_slide,← Columns.invariant β (Pi.single 2 (t:ZMod N))]
  change bil β (slide 2 (t:ZMod N) (slide 2 t h))
    (slide 2 t (slide 2 (-(t:ZMod N)) (theta 0 h))) = _
  rw [← slide_add,← slide_add,add_neg_cancel,slide_zero,Nat.cast_add]

theorem gram_stress (t : ℕ) :
    gram β t (stress β N) = V β (stress β N) (t+t) := by
  rw [gram_time,reverses,map_neg,Columns.sym]
  rfl

theorem interchange (t : ℕ) (f g : Obs G N) :
    bil β (slide 2 (t:ZMod N) (theta 0 g)) f =
      bil β (slide 2 (t:ZMod N) (theta 0 f)) g := by
  let z : ZMod N := t
  have m : bil β (theta 0 (slide 2 z (theta 0 g))) (theta 0 f) =
      bil β (slide 2 z (theta 0 g)) f :=
    Time.isometry ct (su_symm 2 (by decide)) (su_cyclic 2 (by decide)) β 0 _ _
  rw [← m,reverse_slide,theta_theta,← Columns.invariant β (Pi.single 2 z)]
  change bil β (slide 2 z (slide 2 (-z) g)) (slide 2 z (theta 0 f)) = _
  rw [← slide_add,add_neg_cancel,slide_zero,Columns.sym]

#print axioms insertion
#print axioms gram_stress
#print axioms interchange
end Arm
end ObliqueWilson.Time.Shear.Ward
