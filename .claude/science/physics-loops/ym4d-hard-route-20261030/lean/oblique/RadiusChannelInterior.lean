import RadiusChannelBounds

/-! A uniform interior modulus of continuity on the integer clock, for every parity. Double the separation backwards while it fits. -/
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

variable {n a b : ℕ}

theorem chord (lo : 8 ≤ base L n) (ha : base L n ≤ a) (ab : a ≤ b)
    (hi : 2*b-a ≤ L.B n+1) :
    2 * value L n b ≤ value L n a + value L n (2*b-a) := by
  have m := mid L lo ha ab (by omega)
  have v := (in_unit L lo ha (by omega)).1
  have w := (in_unit L lo (a:=2*b-a) (by omega) hi).1
  by_contra! p
  have h := pow_lt_pow_left₀ p (by linarith) (by decide : 2 ≠ 0)
  linarith only [h,m,sq_nonneg (value L n a - value L n (2*b-a))]

theorem difference (lo : 8 ≤ base L n) (ha : base L n ≤ a) (ab : a ≤ b)
    (hi : b ≤ L.B n+1) (m : ℕ) (room : base L n + 2^m*(b-a) ≤ b) :
    (2:ℝ)^m * (value L n a - value L n b) ≤ 1 := by
  induction m generalizing a with
  | zero =>
    rw [pow_zero,one_mul]
    exact (sub_le_self _ (in_unit L lo (ha.trans ab) hi).1).trans (in_unit L lo ha (ab.trans hi)).2
  | succ m ih =>
    rw [pow_succ,mul_assoc] at room
    have p := Nat.mul_le_mul_right (2*(b-a)) (one_le_pow₀ (n:=m) (by decide : 1 ≤ (2:ℕ)))
    let c := a-(b-a)
    have e : 2*a-c = b := by unfold c; omega
    have u : base L n ≤ c := by unfold c; omega
    have t := ih u (by omega) (by rw [show b-c = 2*(b-a) by omega]; exact room)
    have v := chord L lo u (b:=a) (by omega) (by omega)
    rw [e] at v
    rw [pow_succ]
    linarith only [t,mul_le_mul_of_nonneg_left v (by positivity : 0 ≤ (2:ℝ)^m)]

#print axioms chord
#print axioms difference
end Channel
end ObliqueWilson.Time.Staple.Radius
