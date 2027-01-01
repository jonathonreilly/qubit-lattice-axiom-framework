import Thermal.FaceMoment

namespace GapChain.Thermal
open Wilson
noncomputable section

variable {R : Box}

variable {hv : R.Valid} {u v s l : List (Edge R)} {f e : Edge R}
variable {a b c : ℝ} {k w : PairFn (Slice R)}

/-- Allow a cost w on either direct sample in addition to the
two displacement factors. All acceptance bounds are hypotheses. -/
def moveBound (f e : Edge R) (a b c : ℝ) (p w : PairFn (Slice R)) :=
  ∀ z h t g,
    forwardPart (copyProduct f e p z h t g) (copyProduct f e p z t h g) ≤
      copyProduct f e p z h t g ^ 2 * (w (put e h z) + w (swappedInput f e z t g) +
        c * jointMove f e a b (put e h z) (swappedInput f e z t g))

def faceWeight (hv : R.Valid) (f e : Edge R) (a b c : ℝ) (w : PairFn (Slice R)) :=
  w + ContinuousMap.const _ (4*c) * faceMoment hv f e a b

theorem move_cover (hf : faceOrder hv = u ++ f :: s) (he : faceOrder hv = v ++ e :: l)
    (hc : 0 ≤ c) (hm : moveBound f e a b c k w) :
    directCover f e k (faceWeight hv f e a b c w) := by
  intro z h t g
  refine (hm z h t g).trans (mul_le_mul_of_nonneg_left ?_ (sq_nonneg _))
  simp only [faceWeight,ContinuousMap.add_apply,ContinuousMap.mul_apply,ContinuousMap.const_apply]
  linarith only [mul_le_mul_of_nonneg_left (joint_face hf he a b z h t g) hc]

theorem move_charge (hk : StrictAmp k)
    (hf : faceOrder hv = u ++ f :: s) (he : faceOrder hv = v ++ e :: l)
    (hc : 0 ≤ c) (hw : ∀ z, 0 ≤ w z)
    (hu : ∀ j ∈ u, FirstFixed j w) (hv' : ∀ j ∈ v, FixedAt j w)
    (hm : moveBound f e a b c (twoEnds k u v) w) :
    swapCharge f e (twoEnds k u v) ≤ 2 * weighted k (faceWeight hv f e a b c w) := by
  have hp (z) : 0 ≤ faceWeight hv f e a b c w z := by
    simp only [faceWeight,ContinuousMap.add_apply,ContinuousMap.mul_apply,ContinuousMap.const_apply,
      faceMoment,ContinuousMap.coe_mk]
    exact add_nonneg (hw z) (mul_nonneg (by positivity) (add_nonneg (sq_nonneg _) (sq_nonneg _)))
  refine (direct_charge (twoEnds_pos hk u v) hp (move_cover hf he hc hm)).trans_eq ?_
  congr 1
  refine direct_weight k u v ?_ ?_
  · intro j hj g z
    have ha := hu j hj g z
    have hb := moment_first hf e a b hj g z
    simp only [reverseEnds,ContinuousMap.coe_mk] at ha hb
    simp only [reverseEnds,ContinuousMap.coe_mk,faceWeight,ContinuousMap.add_apply,
      ContinuousMap.mul_apply,ContinuousMap.const_apply,ha,hb]
  intro j hj g z
  simp only [faceWeight,ContinuousMap.add_apply,ContinuousMap.mul_apply,ContinuousMap.const_apply,
    hv' j hj g z,moment_last he f a b hj g z]

#print axioms move_cover
#print axioms move_charge
end
end GapChain.Thermal
