import RadiusRelativeReturn

/-! Uniform relative decay of the raw clover across a doubling, on every mesh, with the odd clock and exact Haar case included. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Channel
open Shear.Smear Shear.Probe Shear.Probe.LocalTime Filter Topology
variable (L : Mesh)

open Shear.Ward.Arm

theorem remove_one {s : ℕ} (a : 1 ≤ s) : rate (s-1)^2 = 4 * rate s ^ 2 := by
  rw [rate_sq,rate_sq]
  have e : (4:ℝ)^s = 4 * 4^(s-1) := by rw [← pow_succ',Nat.sub_add_cancel a]
  rw [e]
  field_simp

theorem contraction : ∀ᶠ n in atTop, L.β n ≤ 1/64000 →
    Averages.raw L n (grid L n 1) ≤ 5 * rate (step L n)^2 * unit L n := by
  filter_upwards [room_mul L 6,(Mixing.long L).eventually_ge_atTop 4,paid L]
    with n r s t
  intro h
  have e := parity L n
  have g : grid L n 1 = 2 * base L n := rfl
  have b : 0 ≤ unit L n := raw_nn L (a:=base L n) (by omega) (by omega)
  rcases b.eq_or_lt with z|z
  · rw [← z,mul_zero,z]
    exact Averages.order_raw L (a:=base L n) (by omega) (by omega) (by omega)
  obtain ⟨q,l,c,d⟩ := t h z
  let k := step L n
  have a : 4 ≤ k := s
  have y : 6*k ≤ L.B n := r
  have v := ReturnPath.two_planes (N:=side L n) (B:=L.B n+1) (L.β n) rfl
    (show 4 ≤ k+1 by omega) (show k+1 ≤ 2*k by omega) (by omega)
    (by rwa [abs_of_nonneg (L.bp n)]) (by linarith only [l] : 1 ≤ q) c
  rw [show 2*k-(k+1) = k-1 by omega,show L.B n+1-2*k-1 = L.B n-2*k by omega,
    remove_one (by omega)] at v
  change Averages.raw L n (2*(2*k)) ≤ 4*rate k^2 * Averages.raw L n (2*(k+1)) + _ at v
  have x : Averages.raw L n (2*(k+1)) ≤ unit L n :=
    Averages.order_raw L (a:=base L n) (by omega) (by unfold k; omega) (by omega)
  apply (Averages.order_raw L (a:=2*(2*k)) (b:=grid L n 1) (n:=n)
    (by omega) (by unfold k; omega) (by omega)).trans
  linarith only [v,d,mul_le_mul_of_nonneg_left x (show 0 ≤ 4*rate k^2 by positivity)]

#print axioms remove_one
#print axioms contraction
end Channel
end ObliqueWilson.Time.Staple.Radius
