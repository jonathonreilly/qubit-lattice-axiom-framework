import ChargeFast

/-! A norm estimate for a transition between separated parts of a
possibly continuous spectrum. Differentiate the commutator only. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E)

def Step (T : HermitianScalarTheory H) (Q D : BddOp H) : Prop :=
  ∀ x : H, HasDerivAt (fun t : ℝ => tick T t (Q x) - Q (tick T t x)) (D x) 0

theorem step_limit {Q D : BddOp H} (d : Step T Q D) (x : H) :
    Tendsto (fun t : ℝ => ‖tick T t (Q x) - Q (tick T t x)‖ / ‖t‖)
      (𝓝[≠] 0) (𝓝 ‖D x‖) := by
  simpa only [zero_add,tick_zero,sub_self,sub_zero,norm_smul,norm_inv,div_eq_inv_mul]
    using (hasDerivAt_iff_tendsto_slope_zero.mp (d x)).norm

include hE in
theorem shrink (B : FourBorelSet) (x : H) : ‖E B x‖ ≤ ‖x‖ := by
  have a := isAdjointOp_adjointOp (E B) x (E B x)
  rw [(hE.isPVM.isProj B).adjoint_self, subproject hE (Set.Subset.refl B.1),
    inner_self_eq_norm_sq_to_K] at a
  have h := norm_inner_le_norm x (E B x) (𝕜 := ℂ)
  rw [← a,norm_pow,RCLike.norm_ofReal,abs_of_nonneg (norm_nonneg _),sq] at h
  by_cases z : E B x = 0
  · simp [z]
  exact le_of_mul_le_mul_right h (norm_pos_iff.mpr z)

include hE in
theorem separated_vector {Q D : BddOp H} {a b : ℝ}
    (ha : 0 ≤ a) (hb : 0 ≤ b) (d : Step T Q D) (x : H)
    (input : E (low b) x = x) (output : E (low a) (Q x) = 0) :
    a * ‖Q x‖ ≤ ‖D x‖ + ‖Q‖ * (b * ‖x‖) := by
  apply fast hE ha output ((step_limit d x).add_const _)
  intro t ht
  have z := norm_sub_le_norm_sub_add_norm_sub (tick T t (Q x)) (Q (tick T t x)) (Q x)
  unfold speed
  calc
    _ ≤ (‖tick T t (Q x) - Q (tick T t x)‖ + ‖Q (tick T t x) - Q x‖) / ‖t‖ :=
      div_le_div_of_nonneg_right z (norm_nonneg _)
    _ ≤ _ := by
      rw [add_div, ← map_sub]
      refine add_le_add le_rfl ?_
      refine (div_le_div_of_nonneg_right (Q.le_opNorm _) (norm_nonneg _)).trans ?_
      rw [mul_div_assoc]
      exact mul_le_mul_of_nonneg_left (slow hE hb input ht) (norm_nonneg _)

include hE in
theorem separated {Q D : BddOp H} {a b : ℝ}
    (hb : 0 ≤ b) (sep : b < a) (d : Step T Q D)
    (input : ∀ x, Q (E (low b) x) = Q x)
    (output : ∀ x, E (low a) (Q x) = 0) :
    (a-b)*‖Q‖ ≤ ‖D‖ := by
  have hs := sub_pos.mpr sep
  have ha : 0 ≤ a := hb.trans sep.le
  have est : ‖Q‖ ≤ (‖D‖ + ‖Q‖ * b) / a := by
    apply Q.opNorm_le_bound (by positivity)
    intro x
    let y := E (low b) x
    have h := separated_vector hE ha hb d y
      (subproject hE (Set.Subset.refl (low b).1) _) (output y)
    have l := shrink hE (low b) x
    change ‖y‖ ≤ ‖x‖ at l
    rw [show Q y = Q x from input x] at h
    rw [div_mul_eq_mul_div,le_div_iff₀ (hb.trans_lt sep),mul_comm _ a]
    refine h.trans ?_
    calc
      _ ≤ ‖D‖ * ‖x‖ + ‖Q‖ * (b * ‖x‖) := by
        apply add_le_add
        · exact (D.le_opNorm _).trans (by gcongr)
        · gcongr
      _ = _ := by ring
  rw [le_div_iff₀ (hb.trans_lt sep)] at est
  linarith only [est]

#print axioms shrink
#print axioms step_limit
#print axioms separated_vector
#print axioms separated
end StressCharge.Wightman
