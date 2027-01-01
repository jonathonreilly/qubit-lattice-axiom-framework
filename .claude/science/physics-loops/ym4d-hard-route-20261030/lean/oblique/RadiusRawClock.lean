import RadiusUnfiltered

/-! Bracket a raw reading of either parity by two
filtered readings. The displacement in physical time is at
most four lattice spacings. -/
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


variable {i j n a b k : ℕ} {l u : ℕ → ℕ} {t : ℝ}

theorem order_raw (lo : 8 ≤ a) (le : a ≤ b) (hi : b ≤ L.B n+1) :
    raw L n b ≤ raw L n a :=
  LinkMirror.clover_down _ (B:=L.B n+1) rfl (L.bp n) lo le
    (by unfold side; omega)

theorem bounds (lo : 5 ≤ i) (a : 2*i+2 ≤ k) (b : k ≤ 2*j)
    (hi : 2*j+2 ≤ L.B n+1) :
    sample L n j ≤ raw L n k ∧ raw L n k ≤ sample L n i := by
  rw [sample,sample,three,three]
  constructor
  · linarith only [order_raw L (n:=n) (by omega) b (by omega),
      order_raw L (n:=n) (a:=k) (b:=2*j+1) (by omega) (by omega) (by omega),
      order_raw L (n:=n) (a:=k) (b:=2*j+2) (by omega) (by omega) hi]
  linarith only [order_raw L (n:=n) (by omega) a (by omega),
    order_raw L (n:=n) (a:=2*i+1) (b:=k) (by omega) (by omega) (by omega),
    order_raw L (n:=n) (a:=2*i) (b:=k) (by omega) (by omega) (by omega)]

def AtTime (l : ℕ → ℕ) (t : ℝ) :=
  Tendsto (fun n => L.a n * (l n:ℝ)) atTop (𝓝 t)

theorem nearby (v : AtTime L l t) (e : ∀ n, l n ≤ 2*u n+4 ∧ 2*u n ≤ l n+4) :
    Located L u t := by
  unfold AtTime at v
  have a := v.sub (L.fine.mul_const 4)
  have b := v.add (L.fine.mul_const 4)
  rw [zero_mul,sub_zero] at a
  rw [zero_mul,add_zero] at b
  apply tendsto_of_tendsto_of_tendsto_of_le_of_le a b
  · intro n
    have r : (l n : ℝ) ≤ 2*u n+4 := by exact_mod_cast (e n).1
    linarith only [mul_le_mul_of_nonneg_left r (L.pos n).le]
  intro n
  have r : 2*(u n:ℝ) ≤ l n+4 := by exact_mod_cast (e n).2
  linarith only [mul_le_mul_of_nonneg_left r (L.pos n).le]

#print axioms order_raw
#print axioms bounds
#print axioms nearby
end Averages
end ObliqueWilson.Time.Staple.Radius
