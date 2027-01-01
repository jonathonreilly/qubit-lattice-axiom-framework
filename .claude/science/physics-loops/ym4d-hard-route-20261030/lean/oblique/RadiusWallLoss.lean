import RadiusWallCharge

/-! Separate the good and bad regions without introducing any discontinuous test into the reflection argument. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Surface
open Overlap.Two Ward LinkMirror

def loss (K : ℝ) := 1 + factor K ^ 2 * (8 * cap K)

theorem point_loss {a y t D W f c : ℝ} (ap : |a| ≤ 8) (yp : |y| ≤ c)
    (dp : 0 ≤ D) (wp : 0 ≤ W) (fp : 0 ≤ f) (l : W ≤ f*D) (r : D ≤ f*W)
    (k : ℕ) (h : t ≤ |a| → 1 ≤ a*y) :
    W * (a^k)^2 ≤ f * (D * (a^(2*k+1)*y)) +
      ((1+f^2*(8*c)) * (t^k)^2) * W := by
  have cp := (abs_nonneg _).trans yp
  have e : a^(2*k+1)*y = (a*y)*(a^k)^2 := by
    rw [pow_succ,mul_comm 2 k,pow_mul]
    ring
  rw [e]
  rcases le_total t |a| with q|q
  · have b := l.trans (le_mul_of_one_le_right (mul_nonneg fp dp) (h q))
    linarith only [mul_le_mul_of_nonneg_right b (sq_nonneg (a^k)),
      show 0 ≤ (1+f^2*(8*c)) * (t^k)^2 * W from by positivity]
  have b := pow_le_pow_left₀ (pow_nonneg (abs_nonneg _) k) (pow_le_pow_left₀
    (abs_nonneg _) q k) 2
  rw [← abs_pow,sq_abs] at b
  have v : -(a*y) ≤ 8*c := (neg_le_abs _).trans (by
    rw [abs_mul]; exact mul_le_mul ap yp (abs_nonneg _) (by norm_num))
  have z := mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left v dp) fp
  have m := z.trans (mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_right r
    (by positivity : 0 ≤ 8*c)) fp)
  have u := (mul_le_mul_of_nonneg_right m (sq_nonneg (a^k))).trans
    (mul_le_mul_of_nonneg_left b (by positivity))
  linarith only [u,mul_le_mul_of_nonneg_left b wp]

#print axioms point_loss
end Surface
end ObliqueWilson.Time.Staple.Radius
