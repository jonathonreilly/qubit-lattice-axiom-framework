import WilsonScreenJump

/-! Exact subtraction in the diagonal term of the local force. -/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Response.Screen
open Overlap.Two Fold Wave

variable {N : ℕ} [NeZero N] (β : ℝ)
attribute [local instance] countable prob
variable (p : Face N) (i : Move)

theorem complement (U : Field G N) :
    accept β p i U + accept β p (reverse i) (rot β p i U) = 1 := by
  have a : 0 < weight β U := Real.exp_pos _
  have b : 0 < weight β (rot β p i U) := Real.exp_pos _
  simp only [accept,rel,ContinuousMap.coe_mk,reverse_twice,unrot]
  field_simp
  ring

theorem flux_jump (f : Obs G N) :
    jump β p i f = flux β p i f - moved β p i (flux β p (reverse i) f) := by
  ext U
  simp only [jump,flux,moved,ContinuousMap.mul_apply,ContinuousMap.coe_mk,
    ContinuousMap.sub_apply,unrot]
  linear_combination -(f U - f (rot β p i U)) * complement β p i U

def localEnergy (f : Obs G N) := test (law G N β) (flux β p i f) (jump β p i f)

theorem force_diagonal (f : Obs G N) :
    let μ := law G N β
    let a := flux β p i f
    let b := flux β p (reverse i) f
    test μ (force β p i f) (force β p i f) + test μ (a-b) (a-b) =
      2*localEnergy β p i f := by
  let μ := law G N β
  let a := flux β p i f
  let b := flux β p (reverse i) f
  have h := move_pair β p i a b (g := 1) (fun _ _ _ => rfl)
  rw [show push β p i a = -b from reflect_flux β p i f,mul_one,mul_one,map_neg,symmetry _ _ a] at h
  have e : localEnergy β p i f = test μ a a + test μ b b := by
    rw [localEnergy,flux_jump,map_sub,sub_eq_add_neg]
    exact congrArg (test μ a a + ·) (neg_eq_iff_eq_neg.mpr h.symm)
  rw [e]
  have z := (Wave.square μ).para a b
  change test μ (a+b) (a+b) + test μ (a-b) (a-b) = _
  rw [add_comm, mul_add]
  exact z

#print axioms complement
#print axioms flux_jump
#print axioms force_diagonal
end ObliqueWilson.Response.Screen
