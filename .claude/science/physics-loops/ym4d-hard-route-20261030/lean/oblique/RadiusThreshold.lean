import RadiusSkip

/-! Only the number of successful strips matters. It suffices
that the product beats the reference with the chosen tolerance.
Use any successful strip for the outward comparison. -/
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

variable {B s m : ℕ} {C η : ℝ}

def count (N : ℕ) [NeZero N] (B s m : ℕ) (C η : ℝ) :=
  (good β N B s m C (η*V β (clover N) (2*s))).card

theorem threshold (per : N = 2*B) (size : 12 ≤ B) (lo : 4 ≤ s) (hi : s+4 ≤ B)
    (room : 2*(m*s) ≤ B) (nn : 0 ≤ C) (pos : 0 < η) (small : η ≤ 1)
    (v : 4 * rateAt C ^ count β N B s m C η < η*V β (clover N) (2*s)) :
    Control β N B s (rateAt C) (2048*η) := by
  let x := V β (clover N) (2*s)
  let δ := η*x
  let J := good β N B s m C δ
  change 4 * rateAt C ^ J.card < δ at v
  have z : 0 < δ := lt_of_le_of_lt
    (mul_nonneg (by norm_num) (pow_nonneg (rate_range nn).1.le _)) v
  have xp : 0 < x := pos_of_mul_pos_right z pos.le
  have b : x ≤ 4 := by
    unfold x
    rw [← Triple.opposite β per lo hi Shear.odd]
    exact (Strip.ceiling β _ _).trans (Shear.moment β N)
  have jp : 0 < J.card := by
    by_contra! h
    rw [Nat.eq_zero_of_le_zero h,pow_zero,mul_one] at v
    exact (not_le.mpr v) ((mul_le_of_le_one_left xp.le small).trans b)
  obtain ⟨d,i⟩ := card_pos.mp jp
  obtain ⟨l,u⟩ := (mem_good β).mp i
  have k : 2*(d*s+s) ≤ B := by
    rw [← Nat.succ_mul]
    exact (Nat.mul_le_mul_left 2 (Nat.mul_le_mul_right s l)).trans room
  have e : 4*δ < 5*δ := by linarith only [z]
  have out := cross β per size k nn e u
  have ret := skips β per size room nn e
  refine ⟨5*δ,d*s,d*s+s,m*s,_,_,by positivity,by omega,le_rfl,out,le_rfl,room,ret,?_⟩
  change 256*(5*δ)+4*rateAt C^J.card ≤ 2048*η*x
  unfold δ at *
  linarith only [v,z]

#print axioms threshold
end Spatial
end ObliqueWilson.Time.Staple.Radius
