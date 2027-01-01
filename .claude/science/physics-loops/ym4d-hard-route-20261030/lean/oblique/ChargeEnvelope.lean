import ChargePrepare

/-! The least nonnegative polynomial majorant is attained as an
infimum in its scalar coefficient. No maximizing vectors are used. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  {hE : T.IsEnergyMomentumMeasure E} {F : Corners E} (q : Thermal hE F)
  {j D : ℕ} {C M W B : ℝ}

def bounds (F : Corners E) (D j : ℕ) : Set ℝ :=
  {V | 0 ≤ V ∧ Envelope F D j V}

def strength (F : Corners E) (D j : ℕ) := sInf (bounds F D j)

omit [CompleteSpace H] in
theorem least (h : (bounds F D j).Nonempty) :
    strength F D j ∈ bounds F D j := by
  have z : 0 ≤ strength F D j := le_csInf h fun _ h => h.1
  refine ⟨z,fun v hv => ?_⟩
  have r := R_pos j
  rw [← div_le_iff₀ (by positivity)]
  refine le_csInf h fun V hV => ?_
  rw [div_le_iff₀ (by positivity)]
  exact hV.2 v hv

theorem admissible (hC : 0 ≤ C) (prep : Prepared T F D C)
    (hW : 0 ≤ W) (bound : Cover q.Q D j W) :
    Real.sqrt (C * (Real.exp 1 * W / R j^10)) ∈ bounds F D j :=
  ⟨Real.sqrt_nonneg _,prepare q hC prep hW bound⟩

theorem finite_strength (hC : 0 ≤ C) (prep : Prepared T F D C)
    (hB : 0 ≤ B) (uv : UV q.Q D B) (j : ℕ) :
    strength F D j ∈ bounds F D j := by
  have := R_pos j
  exact least ⟨_,admissible q hC prep (mul_nonneg (by positivity) hB)
    (initial_cover q uv j)⟩

theorem compare_strength (hC : 0 ≤ C) (prep : Prepared T F D C)
    (hW : 0 ≤ W) (bound : Cover q.Q D j W) :
    (R j ^ 5 * strength F D j)^2 ≤ C * Real.exp 1 * W := by
  have r := R_pos j
  have t := admissible q hC prep hW bound
  have a : strength F D j ≤ Real.sqrt (C * (Real.exp 1 * W / R j^10)) :=
    csInf_le ⟨0,fun _ h => h.1⟩ t
  have z := (least ⟨_,t⟩).1
  rw [mul_pow]
  refine (mul_le_mul_of_nonneg_left (pow_le_pow_left₀ z a 2) (sq_nonneg _)).trans_eq ?_
  rw [Real.sq_sqrt (by positivity),← pow_mul]
  norm_num
  field_simp

#print axioms least
#print axioms finite_strength
#print axioms compare_strength
end StressCharge.Wightman
