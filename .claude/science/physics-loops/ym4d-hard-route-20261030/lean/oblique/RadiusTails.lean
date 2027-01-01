import RadiusObstruction

/-! Haar transport and the uniform second difference bound
give all power moments of the likelihood ratio. Only the last
step of the recurrence uses the change of variables. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Spatial
open Response.Screen
variable (p : Face N) (i : Move)

theorem rel_pos (U : Field G N) : 0 < rel β p i U :=
  div_pos (Real.exp_pos _) (Real.exp_pos _)

theorem ratio_step (hn : 2 ≤ N) (U : Field G N) :
    rel β p i (rot β p i U) ≤ 3 * rel β p i U := by
  have c : 400*(256*Response.price β (Response.choose β)) ≤ 307200 :=
    (Response.calibrated β).2
  have le : Response.price β (Response.choose β) ≤ 3 := by linarith only [c]
  refine le_trans ?_ (mul_le_mul_of_nonneg_right le (rel_pos β p i U).le)
  simp only [rel,ContinuousMap.coe_mk,unrot]
  rw [← mul_div_assoc,le_div_iff₀ (show 0 < weight β U from Real.exp_pos _),
    mul_comm _ (weight β U)]
  exact Response.density β (Response.choose β) p i.1.castSucc i.2 i.2 hn U

theorem change (f : Obs G N) :
    (∫ U, rel β p i U * f U ∂law G N β) =
      ∫ U, f (rot β p i U) ∂law G N β := by
  have h := dual β p i 1 f
  have t : Screen.push β p i 1 = rel β p i := by ext; simp [Screen.push,moved]
  rw [t] at h
  change _ = ∫ U, (1:ℝ) * f (rot β p i U) ∂law G N β at h
  simp only [one_mul] at h
  exact h

def momentLimit (k : ℕ) : ℝ := 3^(k*(k-1)/2)

theorem moment_step (k : ℕ) : momentLimit (k+1) = 3^k * momentLimit k := by
  have e : (k+1)*k = 2*k + k*(k-1) := by
    cases k with
    | zero => simp
    | succ k => rw [Nat.succ_sub_one]; ring
  rw [momentLimit,momentLimit,Nat.add_sub_cancel,e,Nat.add_comm (2*k),Nat.add_mul_div_left
    _ _ (by decide : 0 < 2),pow_add,mul_comm]

theorem moments (hn : 2 ≤ N) (k : ℕ) :
    (∫ U, (rel β p i U)^k ∂law G N β) ≤ momentLimit k := by
  let μ := law G N β
  let z := rel β p i
  induction k with
  | zero => simp [momentLimit]
  | succ k ih =>
    have a := change β p i (z^k)
    simp only [ContinuousMap.pow_apply,z] at a
    simp only [pow_succ',a,moment_step]
    have h := integral_mono
      (integrable μ ((z.continuous.comp (rot_cont β p i)).pow k))
      ((integrable μ (z.continuous.pow k)).const_mul (3^k))
      (fun U => (pow_le_pow_left₀ (rel_pos β p i _).le (ratio_step β p i hn U) k).trans_eq
        (mul_pow _ _ _))
    rw [integral_const_mul] at h
    exact h.trans (mul_le_mul_of_nonneg_left ih (by positivity))

#print axioms ratio_step
#print axioms change
#print axioms moment_step
#print axioms moments
end Spatial
end ObliqueWilson.Time.Staple.Radius
