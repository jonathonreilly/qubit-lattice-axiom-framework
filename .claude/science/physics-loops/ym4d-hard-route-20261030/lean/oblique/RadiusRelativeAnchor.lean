import RadiusRelativeSeed

/-! A positive reference controls the full return correction at a suitable rate, also if the reference clock is odd. -/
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

theorem parity (n : ℕ) : 2*step L n ≤ base L n ∧ base L n ≤ 2*step L n+1 := by
  unfold Shear.Probe.step base
  omega

theorem anchor_price : ∃ K : ℕ, ∀ᶠ n in atTop, L.β n ≤ 1/64000 → 0 < unit L n →
    ∃ q : ℝ, 2 ≤ q ∧ 16000*|L.β n| * q ≤ 1 ∧ 1 ≤ q^(K*step L n) * unit L n := by
  obtain ⟨D,p,w⟩ := seed_exponent
  refine ⟨2*D*2,?_⟩
  filter_upwards [room_mul L 4,(Mixing.long L).eventually_ge_atTop 4] with n a b
  intro h u
  rcases (L.bp n).eq_or_lt with e|e
  · let q := max 2 (1/unit L n)
    have v : 2 ≤ q := le_max_left _ _
    have k := pow_le_pow_right₀ (show 1 ≤ q by linarith)
      (show 1 ≤ 2*D*2*step L n by exact Nat.one_le_iff_ne_zero.mpr (by positivity))
    rw [pow_one] at k
    refine ⟨q,v,by rw [← e]; norm_num,?_⟩
    exact (div_le_iff₀ u).mp ((le_max_right _ _).trans k)
  obtain ⟨q,f,g,k⟩ := w (side L n) (L.B n+1) rfl (by omega) _ e h
  refine ⟨q,f,g,?_⟩
  have qp : 1 ≤ q := by linarith only [f]
  have d := ReturnPath.propagate (N:=side L n) (B:=L.B n+1) (L.β n) rfl
    (r:=3) (s:=step L n+1) le_rfl (by omega) (by omega) (one_le_pow₀ qp) k
  have m := parity L n
  have t : V (L.β n) (clover (side L n)) (2*(step L n+1)) ≤ unit L n :=
    Averages.order_raw L (n:=n) (a:=base L n) (by omega) (by omega) (by omega)
  rw [← pow_mul,← pow_mul,← mul_assoc D,mul_comm D 2] at d
  have z := pow_le_pow_right₀ qp
    (show 2*D*(step L n+1) ≤ 2*D*2*step L n by
      rw [mul_assoc (2*D)]
      exact Nat.mul_le_mul_left _ (by omega))
  exact le_trans (by norm_num : (1:ℝ) ≤ 4) (d.trans
    ((mul_le_mul_of_nonneg_left t (pow_nonneg (zero_le_one.trans qp) _)).trans
      (mul_le_mul_of_nonneg_right z u.le)))

#print axioms parity
#print axioms anchor_price
end Channel
end ObliqueWilson.Time.Staple.Radius
