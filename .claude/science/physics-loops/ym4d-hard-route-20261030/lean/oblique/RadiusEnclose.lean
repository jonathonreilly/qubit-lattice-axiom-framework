import RadiusTrap

/-! Each open interval near unit time may use just one
trapezoid inside it. The window can depend on the tolerance
and the refinement. Only the scale is shared. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Averages
open Drift

open Shear.Smear Shear.Probe Shear.Probe.LocalTime StressCharge Filter Topology
open Shear.Probe.LocalTime.Recovery Shear.Ward.Arm Shear.Ward.Arm.Distant
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α) (L : Mesh)


variable {w : ℕ → ℝ} {l : ℕ → ℕ} {x y t c d z : ℝ} {n a m i j : ℕ}

def clock (n t : ℕ) := L.a n * (2*(t:ℝ))

def InBand (n a m : ℕ) (x y : ℝ) : Prop :=
  5 ≤ a ∧ 0 < m ∧ 2*(a+m)+2 ≤ L.B n+1 ∧ x < clock L n a ∧ clock L n (a+m) < y

def Enclose (w : ℕ → ℝ) (c d : ℝ) : Prop :=
  ∀ x y : ℝ, c < x → x < y → y < d → ∀ ε : ℝ, 0 < ε →
    ∀ᶠ n in atTop, ∃ a m, InBand L n a m x y ∧
      (p.u y).V - ε < w n * trapezoid L n a m ∧
      w n * trapezoid L n a m < (p.u x).V + ε

theorem index_lt (h : clock L n i < clock L n j) : i < j := by
  exact_mod_cast lt_of_mul_lt_mul_left (lt_of_mul_lt_mul_left h (L.pos n).le)
    (by norm_num : (0:ℝ) ≤ 2)

theorem fit (loc : Located L l t) (ht : 0 < t) :
    ∀ᶠ n in atTop, 5 ≤ l n ∧ 2*l n+2 ≤ L.B n+1 := by
  have v : Located L (fun n => 2*l n) (2*t) := by
    unfold Located at loc ⊢
    exact (loc.const_mul 2).congr' (.of_forall fun n => by dsimp; push_cast; ring)
  have r := L.fine.mul_const (2*(5:ℝ))
  rw [zero_mul] at r
  unfold Located at loc
  filter_upwards [r.eventually_lt loc ht,Drift.fitting L (twin L) v,large_step L]
    with n h a b
  have u : 5 < l n := by
    exact_mod_cast lt_of_mul_lt_mul_left
      (lt_of_mul_lt_mul_left h (L.pos n).le) (by norm_num : (0:ℝ) ≤ 2)
  exact ⟨u.le,by omega⟩

theorem above (h : InBand L n a m x y) (b : clock L n i < x) (lo : 5 ≤ i) :
    trapezoid L n a m ≤ sample L n i :=
  (bracket L lo (index_lt L (b.trans h.2.2.2.1)).le h.2.1 le_rfl h.2.2.1).2

theorem below (h : InBand L n a m x y) (b : y < clock L n i) (hi : 2*i+2 ≤ L.B n+1) :
    sample L n i ≤ trapezoid L n a m :=
  (bracket L h.1 le_rfl h.2.1 (index_lt L (h.2.2.2.2.trans b)).le hi).1

#print axioms index_lt
#print axioms fit
#print axioms above
#print axioms below
end Averages
end ObliqueWilson.Time.Staple.Radius
