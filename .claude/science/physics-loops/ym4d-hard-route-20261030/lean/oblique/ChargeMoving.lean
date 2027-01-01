import ChargeDerivative

/-! A product rule for applying a strongly differentiable family
of bounded operators to a differentiable moving vector. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

variable {f g : RealVec4 → ℂ} {u z : ℂ} {s b C : ℝ} {S : Set ℂ}

omit [CompleteSpace H] in
theorem move_deriv {F : ℂ → BddOp H} {v : ℂ → H} (hz : z ∈ S)
    (d : ∀ y : H, DifferentiableOn ℂ (fun w => F w y) S)
    (a : ∀ w ∈ S, ∀ y, ‖F w y‖ ≤ C * ‖y‖)
    (h : DifferentiableWithinAt ℂ v S z) :
    DifferentiableWithinAt ℂ (fun w => F w (v w)) S z := by
  let y := derivWithin v S z
  let g := fun w => F w (v z)
  let l := 𝓝[S \ {z}] z
  have p : Tendsto (_root_.slope v z) l (𝓝 y) :=
    hasDerivWithinAt_iff_tendsto_slope.mp h.hasDerivWithinAt
  have e : Tendsto (fun w => F w (_root_.slope v z w - y)) l (𝓝 0) := by
    rw [tendsto_zero_iff_norm_tendsto_zero]
    have m := (tendsto_iff_norm_sub_tendsto_zero.mp p).const_mul C
    rw [mul_zero] at m
    refine squeeze_zero' (Eventually.of_forall fun _ => norm_nonneg _) ?_ m
    filter_upwards [self_mem_nhdsWithin] with w hw
    exact a w hw.1 _
  have t : Tendsto (fun w => F w y) l (𝓝 (F z y)) :=
    (d y z hz).continuousWithinAt.mono Set.sdiff_subset
  have b : Tendsto (_root_.slope g z) l (𝓝 (derivWithin g S z)) :=
    hasDerivWithinAt_iff_tendsto_slope.mp (d (v z) z hz).hasDerivWithinAt
  apply HasDerivWithinAt.differentiableWithinAt (f' := 0 + F z y + derivWithin g S z)
  rw [hasDerivWithinAt_iff_tendsto_slope]
  apply ((e.add t).add b).congr'
  filter_upwards with w
  simp only [g,slope_def_module,map_sub,map_smul,smul_sub]
  abel

#print axioms move_deriv
end StressCharge.Wightman
