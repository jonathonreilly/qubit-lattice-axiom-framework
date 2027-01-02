import Thermal.RotateField

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 800000
open Stage3 YangMills YangMills.Construction TransferOperators
open Classical in
def rotateFee (p : ℕ) (x : SU2) : ℝ := if x = 1 then 0 else 6/2^p

def RotateBill (x y : SU2) (r : ℝ) := ∀ a, loss y a ≤ loss x a + r

variable {x y u v : SU2} {r s : ℝ} {p : ℕ}

theorem rotate_free (x : SU2) : RotateBill x x 0 := fun a => by simp

theorem rotate_bill (hx : rotateSmall p x) (u : SU2) : RotateBill u (x*u) (rotateFee p x) := by
  by_cases he : x = 1
  · simpa [rotateFee,he] using rotate_free u
  intro a
  rw [rotateFee,if_neg he,loss_swap,loss_swap u]
  refine rotate_lipschitz ?_ a
  rw [loss_swap]
  simpa only [one_mul] using
    (show ((2:ℝ)^p)^2 * loss (1*x*u) (1*u) ≤ 2 by rw [rotate_mul_loss]; exact hx)

theorem rotate_bill_inv (h : RotateBill x y r) : RotateBill x⁻¹ y⁻¹ r := by
  intro a
  have he (b : SU2) : loss b⁻¹ a = loss b a⁻¹ := by
    rw [loss_swap,loss,loss,inv_inv,inv_inv]
    exact congrArg (fun z : ℂ => 1-z.re/2) (Matrix.trace_mul_comm a.val b.val)
  rw [he,he]
  exact h _

theorem rotate_bill_mul (h : RotateBill x y r) (k : RotateBill u v s) :
    RotateBill (x*u) (y*v) (r+s) := by
  intro a
  have he (b : SU2) : loss (b*v) a = loss b (a*v⁻¹) := by
    simp only [loss,mul_inv_rev,inv_inv,mul_assoc]
  have hf (b : SU2) : loss (x*b) a = loss b (x⁻¹*a) := by
    unfold loss
    rw [mul_inv_rev,inv_inv,show x*b*a⁻¹ = x*(b*(x⁻¹*a)⁻¹)*x⁻¹ by group,
      halfTrace_conjugate,mul_inv_rev,inv_inv]
  have h₁ := h (a*v⁻¹)
  rw [← he,← he] at h₁
  exact h₁.trans (by rw [hf,hf]; linarith only [k (x⁻¹*a)])

theorem rotate_bill_sign (h : RotateBill x y r) (b : Bool) :
    1 - bitSign b * halfTrace y ≤ 1 - bitSign b * halfTrace x + r := by
  simpa only [loss,inv_one,mul_one,halfTrace_linkCentre,zero_add] using
    rotate_bill_mul (rotate_free (linkCentre b)) h 1

#print axioms rotate_free
#print axioms rotate_bill
#print axioms rotate_bill_inv
#print axioms rotate_bill_mul
#print axioms rotate_bill_sign
end
end GapChain.Thermal
