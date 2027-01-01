import Thermal.FaceVisible

namespace GapChain.Thermal
open Wilson
noncomputable section

variable {R : Box}

variable {hv : R.Valid} {u v s l : List (Edge R)} {f e : Edge R}

def faceMoment (hv : R.Valid) (f e : Edge R) (a b : ℝ) : PairFn (Slice R) :=
  ⟨fun z => (a * faceError hv f z.1)^2 + (b * faceError hv e z.2)^2,
    ((continuous_const.mul ((face_error_cont hv f).comp continuous_fst)).pow 2).add
      ((continuous_const.mul ((face_error_cont hv e).comp continuous_snd)).pow 2)⟩

def jointMove (f e : Edge R) (a b : ℝ) (x y : Slice R × Slice R) :=
  (a * loss (x.1 f) (y.1 f)) * (b * loss (x.2 e) (y.2 e))

theorem joint_bound (a b X Y X₁ X₂ Y₁ Y₂ : ℝ)
    (hx : X^2 ≤ 8 * (X₁^2 + X₂^2)) (hy : Y^2 ≤ 8 * (Y₁^2 + Y₂^2)) :
    (a*X)*(b*Y) ≤ 4 * (((a*X₁)^2 + (b*Y₁)^2) + ((a*X₂)^2 + (b*Y₂)^2)) := by
  linarith only [sq_nonneg (a*X-b*Y),mul_le_mul_of_nonneg_left hx (sq_nonneg a),
    mul_le_mul_of_nonneg_left hy (sq_nonneg b)]

theorem joint_face (hf : faceOrder hv = u ++ f :: s) (he : faceOrder hv = v ++ e :: l)
    (a b : ℝ) (z : Slice R × Slice R) (h t g : SU2) :
    jointMove f e a b (put e h z) (swappedInput f e z t g) ≤
      4 * (faceMoment hv f e a b (put e h z) + faceMoment hv f e a b (swappedInput f e z t g)) := by
  have hh : loss (z.1 f) (((rotateLink f g)⁻¹ * z.1) f) ^ 2 ≤
      8 * (faceError hv f z.1 ^ 2 + faceError hv f ((rotateLink f g)⁻¹ * z.1) ^ 2) := by
    refine face_square hf (x := z.1) (y := (rotateLink f g)⁻¹*z.1) ?_
    intro i hi
    have hn : i ≠ f := fun hh => hi (List.mem_cons.mpr (Or.inl hh))
    simp [rotateLink,hn]
  have h₀ := joint_bound a b _ _ _ _ _ _ hh (face_motion he z.2 h t)
  simpa only [jointMove,faceMoment,put,swappedInput,hideAt,ContinuousMap.coe_mk] using h₀

theorem moment_first (hf : faceOrder hv = u ++ f :: s) (e : Edge R) (a b : ℝ)
    {j : Edge R} (hj : j ∈ u) : FirstFixed j (faceMoment hv f e a b) := by
  intro g z
  simp only [reverseEnds,faceMoment,put,hideAt,ContinuousMap.coe_mk,Prod.fst_swap,
    Prod.snd_swap,face_fixed hf hj]

theorem moment_last (he : faceOrder hv = v ++ e :: l) (f : Edge R) (a b : ℝ)
    {j : Edge R} (hj : j ∈ v) : FixedAt j (faceMoment hv f e a b) := by
  intro g z
  simp only [faceMoment,put,hideAt,ContinuousMap.coe_mk,face_fixed he hj]

#print axioms joint_bound
#print axioms joint_face
#print axioms moment_first
#print axioms moment_last
end
end GapChain.Thermal
