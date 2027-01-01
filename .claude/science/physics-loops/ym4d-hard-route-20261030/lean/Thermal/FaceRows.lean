import Thermal.SlabMoves

namespace GapChain.Thermal
open Wilson
noncomputable section

variable {R : Box}

def faceLoss (x : Vertex R) (p : SpatialPlane) (w : Slice R) :=
  1 - halfTrace (w (x,p.1.1) * w (spatialStep x p.1.1,p.1.2) *
    (w (spatialStep x p.1.2,p.1.1))⁻¹ * (w (x,p.1.2))⁻¹)

def facePairs (i j : Edge R) (x : Vertex R) (p : SpatialPlane) :=
  if j = i then 0 else faceCharge i x p * faceCharge j x p / 4

def sharedFaces (i j : Edge R) : ℝ := ∑ x, ∑ p, facePairs i j x p

theorem charge_cases (i : Edge R) (x : Vertex R) (p : SpatialPlane) :
    faceCharge i x p = 0 ∨ 2 ≤ faceCharge i x p := by
  unfold faceCharge edgeCharge
  split_ifs <;> norm_num

theorem charge_pos (i : Edge R) (x : Vertex R) (p : SpatialPlane) :
    0 ≤ faceCharge i x p := by rcases charge_cases i x p with h|h <;> linarith

theorem shared_pos (i j : Edge R) : 0 ≤ sharedFaces i j := by
  refine Finset.sum_nonneg fun x _ => Finset.sum_nonneg fun p _ => ?_
  unfold facePairs
  split
  · exact le_rfl
  · exact div_nonneg (mul_nonneg (charge_pos ..) (charge_pos ..)) (by norm_num)

theorem pair_row (i : Edge R) (x : Vertex R) (p : SpatialPlane) :
    ∑ j, facePairs i j x p ≤ (3/2)*faceCharge i x p := by
  have h : (∑ j, faceCharge j x p) = 8 := by
    simp [faceCharge,edgeCharge,Finset.sum_add_distrib]
    norm_num
  have e (j) : facePairs i j x p = faceCharge i x p * faceCharge j x p / 4 -
      (if j = i then faceCharge i x p ^ 2 / 4 else 0) := by
    by_cases he : j = i <;> simp [facePairs,he,pow_two]
  simp_rw [e]
  rw [Finset.sum_sub_distrib,← Finset.sum_div,← Finset.mul_sum,h]
  simp only [Finset.sum_ite_eq',Finset.mem_univ,if_true]
  rcases charge_cases i x p with hf|hf
  · rw [hf]; norm_num
  · nlinarith

theorem shared_row (i : Edge R) : ∑ j, sharedFaces i j ≤ 12 := by
  unfold sharedFaces
  rw [Finset.sum_comm,show (12:ℝ) = 3/2*8 by norm_num,← spatial_charge i,Finset.mul_sum]
  refine Finset.sum_le_sum fun x _ => ?_
  rw [Finset.sum_comm,Finset.mul_sum]
  exact Finset.sum_le_sum fun p _ => pair_row i x p

theorem outside_face (i : Edge R) (x : Vertex R) (p : SpatialPlane)
    (h : faceCharge i x p = 0) (g w : Slice R) :
    faceLoss x p (turn i g w) = faceLoss x p w := by
  have he (z : Vertex R) (k : Fin 3) (hh : edgeCharge i z k ≤ faceCharge i x p) :
      turn i g w (z,k) = w (z,k) := by
    apply turn_other
    intro he
    norm_num [h,edgeCharge,he] at hh
  have hp (z : Vertex R) (k : Fin 3) : 0 ≤ edgeCharge i z k := by
    unfold edgeCharge; split <;> norm_num
  have h₁ := hp x p.1.1
  have h₂ := hp (spatialStep x p.1.1) p.1.2
  have h₃ := hp (spatialStep x p.1.2) p.1.1
  have h₄ := hp x p.1.2
  unfold faceLoss
  rw [he x p.1.1 (by unfold faceCharge; linarith),
    he (spatialStep x p.1.1) p.1.2 (by unfold faceCharge; linarith),
    he (spatialStep x p.1.2) p.1.1 (by unfold faceCharge; linarith),
    he x p.1.2 (by unfold faceCharge; linarith)]

theorem magnetic_cross (i j : Edge R) (h : i ≠ j) (g l w : Slice R) :
    spatialAction (turn j l w) - spatialAction (turn i g (turn j l w)) -
      (spatialAction w - spatialAction (turn i g w)) ≤ 4 * sharedFaces i j := by
  have he (v : Slice R) : spatialAction v = ∑ x, ∑ p, faceLoss x p v := rfl
  simp only [he,sharedFaces,← Finset.sum_sub_distrib,Finset.mul_sum]
  refine Finset.sum_le_sum fun x _ => Finset.sum_le_sum fun p _ => ?_
  rw [facePairs,if_neg (Ne.symm h)]
  rcases charge_cases i x p with hi|hi
  · rw [outside_face _ _ _ hi,outside_face _ _ _ hi,hi]; simp
  rcases charge_cases j x p with hj|hj
  · rw [turn_pair i j h,outside_face _ _ _ hj,outside_face _ _ _ hj,hj]; simp
  have hd (a b : Slice R) : faceLoss x p a ≤ faceLoss x p b + 2 := trace_move _ _
  linarith only [hd (turn j l w) (turn i g (turn j l w)),hd (turn i g w) w,
    mul_le_mul hi hj (by norm_num) (charge_pos i x p)]

#print axioms charge_cases
#print axioms charge_pos
#print axioms shared_pos
#print axioms pair_row
#print axioms shared_row
#print axioms outside_face
#print axioms magnetic_cross
end
end GapChain.Thermal
