import RadiusTrim

/-! The measured short row extrapolates to a height on its
own clock. Keep the growing transfer modes under control
using a second exterior reading on that same clock. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Drift

open Shear.Smear Shear.Probe Shear.Probe.LocalTime StressCharge Filter Topology
open Shear.Probe.LocalTime.Recovery Shear.Ward.Arm Shear.Ward.Arm.Distant
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α) (L : Mesh) (X : Block L)


variable {a b : ℕ → ℕ} {v : ℝ} {j k : ℕ}
variable {l : ℕ → ℕ}

def reach (l : ℕ → ℕ) (j k n : ℕ) := step L n + Recovery.steps j k * l n

theorem placed (loc : Located L l (tick j)) (k : ℕ) :
    Located L (reach L l j k) (k+1) := by
  have a := anchor L
  unfold Located at loc a ⊢
  have z := (loc.const_mul (Recovery.steps j k:ℝ)).add a
  rw [Recovery.time_step] at z
  exact z.congr' (.of_forall fun n => by dsimp [reach]; push_cast; ring)

theorem finite (rev : Recovery.Symmetric L X) (loc : Located L l (tick j))
    {J : ℝ} (hJ : 1 ≤ J) (hk : 1 ≤ k) (fit : k ≤ 2^j) :
    ∀ᶠ n in atTop, |atHeight L X n (reach L l j k n) - Recovery.estimate j k (row L X l n)| ≤
      Recovery.cost j k J * Recovery.second (row L X l n) + (1/J) * lag L X n 1 := by
  filter_upwards [rev,large_step L,fitting L X (placed L loc (2*k))] with n r s space
  have c : reach L l j (2*k) n = step L n + 2*Recovery.steps j k*l n := by
    unfold reach Recovery.steps
    ring
  have d : step L n ≤ reach L l j (2*k) n := Nat.le_add_right _ _
  have e : atHeight L X n (reach L l j (2*k) n) ≤ lag L X n 1 := by
    rw [lag,one_mul]
    exact falling L X r (by omega) d (by omega)
  let f := Moments.row L X n (step L n) (l n)
  have v : f (2 * Recovery.steps j k) = atHeight L X n (reach L l j k n) := by
    unfold f Moments.row atHeight reach
    exact congrArg (Shear.Probe.pair (L.β n) (X.f n) (X.f n)) (by ring)
  have w : f (2*(2*Recovery.steps j k)) = atHeight L X n (reach L l j (2*k) n) := by
    rw [c]
    unfold f Moments.row atHeight
    exact congrArg (Shear.Probe.pair (L.β n) (X.f n) (X.f n)) (by ring)
  have t := Recovery.compare hJ hk fit f (Moments.predicted L X (n:=n) (a:=step L n) (l:=l n) (d:=2*Recovery.steps j k)
    (by omega) (by omega))
  rw [v,w] at t
  exact t.trans (add_le_add le_rfl (mul_le_mul_of_nonneg_left e (by positivity)))

#print axioms placed
#print axioms finite
end Drift
end ObliqueWilson.Time.Staple.Radius
