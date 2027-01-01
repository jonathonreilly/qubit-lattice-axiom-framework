import RadiusContactAverage

/-! Use max(1, β) throughout the inverse-fourth-power estimate, including the approach to the Haar law. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Contact
open Columns Smear

def signal (N t : ℕ) [NeZero N] := |V β (Columns.expand (Smear.spatial N t) (clover N)) t|
def A : ℝ := 64000^2 * 5374781568

theorem quartic {t : ℕ} (ht : 14 ≤ t) : (t:ℝ)^4 ≤ 4 * 2^t := by
  induction t, ht using Nat.le_induction with
  | base => norm_num
  | succ t h ih =>
    have q : 14 ≤ (t:ℝ) := by exact_mod_cast h
    have k := pow_le_pow_left₀ (by positivity : 0 ≤ (t:ℝ)+1)
      (by linarith : (t:ℝ)+1 ≤ 15/14 * t) 4
    rw [mul_pow] at k
    rw [Nat.cast_succ,pow_succ (2:ℝ) t]
    linarith only [k,ih,show (0:ℝ) ≤ 2^t by positivity]

theorem scaled_upper {B t : ℕ} (per : N = 2*B) (bp : 0 ≤ β)
    (a : 14 ≤ t) (b : t ≤ B) :
    (t:ℝ)^4 * (max 1 β)^2 * signal β N t ≤ A := by
  have z : 0 ≤ signal β N t := abs_nonneg _
  by_cases h : β ≤ 1/64000
  · have k : signal β N t ≤ 64000 / 2^t :=
      small_mean β _ (weight_nn (by omega : 0 < t)) (Smear.unit N t)
        zero_time (by rwa [abs_of_nonneg bp]) (by omega)
    rw [max_eq_left (show β ≤ 1 by linarith),one_pow,mul_one]
    have e := (le_div_iff₀ (by positivity : (0:ℝ) < 2^t)).mp k
    unfold A
    linarith only [e,mul_le_mul_of_nonneg_right (quartic a) z]
  have k : max 1 β ≤ 64000 * β := max_le (by linarith) (by linarith)
  have e := pow_le_pow_left₀ (zero_le_one.trans (le_max_left _ _)) k 2
  have d := Smear.pair_bound β per bp a b
  change (t:ℝ)^4 * (β^2 * signal β N t) ≤ _ at d
  unfold A
  linarith only [d,mul_le_mul_of_nonneg_right e
    (show 0 ≤ (t:ℝ)^4 * signal β N t by positivity)]

#print axioms quartic
#print axioms scaled_upper
end Contact
end ObliqueWilson.Time.Staple.Radius
