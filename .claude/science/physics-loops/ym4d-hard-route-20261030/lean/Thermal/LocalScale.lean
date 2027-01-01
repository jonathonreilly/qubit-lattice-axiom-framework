import Thermal.SpatialSecond
import Thermal.FaceMoment
import Thermal.EntropyTrace

namespace GapChain.Thermal
open Wilson
noncomputable section

variable {R : Box}

variable {β : ℝ} {hv : R.Valid} {e f : Edge R} {u v s l : List (Edge R)}

/-- Scale the plaquette loss by β. The three unpredicted links have unit cost. -/
def linkScale (hv : R.Valid) (β : ℝ) (e : Edge R) : ℝ :=
  if e.1 = highSite hv then 1 else β

def scaleSquare (hv : R.Valid) (β : ℝ) (e : Edge R) : C(Slice R,ℝ) :=
  ⟨fun z => (linkScale hv β e * faceError hv e z)^2,
    (continuous_const.mul (face_error_cont hv e)).pow 2⟩

theorem local_second (hb : 0 < β) (t : ℕ) (h : faceOrder hv = v ++ e :: l) :
    weighted (cylinder β R t) (firstWeight (scaleSquare hv β e)) ≤
      32 * Real.exp 2 * Z β (2*(t+1)) R := by
  by_cases hx : e.1 = highSite hv
  · have hu : firstWeight (scaleSquare hv β e) = 1 := by
      ext z
      simp [firstWeight,scaleSquare,linkScale,faceError,hx]
    rw [hu,weighted_one,cost_eq_Z hb]
    have ha : 1 ≤ 32 * Real.exp 2 := by linarith [Real.add_one_le_exp 2]
    exact le_mul_of_one_le_left (partition_pos _ _).le ha
  have hn := (face_detour h hx).1
  refine spatial_second hb.le hv t e.1 e.2 (rise e.1) hn.symm _ ?_
  intro q
  simp only [scaleSquare,ContinuousMap.coe_mk,linkScale,faceError,if_neg hx,face_path_loss]

theorem scaled_moment (hb : 0 < β) (t : ℕ) (hf : faceOrder hv = u ++ f :: s)
    (he : faceOrder hv = v ++ e :: l) :
    weighted (cylinder β R t) (faceMoment hv f e (linkScale hv β f) (linkScale hv β e)) ≤
      64 * Real.exp 2 * Z β (2*(t+1)) R := by
  change weighted (cylinder β R t)
    (firstWeight (scaleSquare hv β f) + lastWeight (scaleSquare hv β e)) ≤ _
  rw [weighted_add,weighted_sides]
  linarith only [local_second hb t hf,local_second hb t he]

#print axioms local_second
#print axioms scaled_moment
end
end GapChain.Thermal
