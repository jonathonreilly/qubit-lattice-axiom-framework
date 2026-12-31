import ChargeOrbit

/-! A translated time integral differs by two boundary intervals.
Control them uniformly before differentiating on moving inputs. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

open intervalIntegral
variable (T : HermitianScalarTheory H) (B : BddOp H) (r : ℝ)

theorem slide (t : ℝ) (x : H) :
    orbit T (total T B r) t x = ∫ u in t..t+r, orbit T B u x := by
  let U : H →L[ℂ] H := (tick T t).toContinuousLinearEquiv
  change U (total T B r (tick T (-t) x)) = _
  rw [total_apply,← U.intervalIntegral_comp_comm
    ((orbit_cont T B (tick T (-t) x)).intervalIntegrable _ _)]
  have h : ∀ u, U (orbit T B u (tick T (-t) x)) = orbit T B (t+u) x :=
    fun u => congrArg (fun C : BddOp H => C x) (orbit_add T B u t)
  simp_rw [h]
  simpa only [add_zero] using integral_comp_add_left (fun u => orbit T B u x)
    (a := 0) (b := r) t

def changeAt (t : ℝ) : BddOp H := orbit T (total T B r) t - total T B r

theorem boundary_eq (t : ℝ) (x : H) :
    changeAt T B r t x = (∫ u in r..t+r, orbit T B u x) -
      ∫ u in (0:ℝ)..t, orbit T B u x := by
  have h := (orbit_cont T B x).intervalIntegrable (μ := volume)
  rw [changeAt,_root_.sub_apply,slide,total_apply,← integral_interval_sub_left
    (h 0 (t+r)) (h 0 t),← integral_interval_sub_left (h 0 (t+r)) (h 0 r)]
  abel

theorem boundary_bound (t : ℝ) (x : H) :
    ‖changeAt T B r t x‖ ≤ 2 * ‖B‖ * ‖x‖ * ‖t‖ := by
  rw [boundary_eq]
  refine (norm_sub_le _ _).trans ?_
  refine (add_le_add (integral_bound T B x r (t+r)) (integral_bound T B x 0 t)).trans ?_
  rw [add_sub_cancel_right,sub_zero,Real.norm_eq_abs]
  exact le_of_eq (by ring)

theorem boundary_limit (x : H) :
    Tendsto (fun t : ℝ => t⁻¹ • changeAt T B r t x) (𝓝[≠] 0)
      (𝓝 ((orbit T B r - B) x)) := by
  have c := orbit_cont T B x
  have d : ∀ a : ℝ, HasDerivAt (fun t => ∫ u in a..t, orbit T B u x) (orbit T B a x) a :=
    fun a => integral_hasDerivAt_right (c.intervalIntegrable _ _)
      c.stronglyMeasurable.stronglyMeasurableAtFilter c.continuousAt
  have h := (hasDerivAt_iff_tendsto_slope_zero.mp (d r)).sub
    (hasDerivAt_iff_tendsto_slope_zero.mp (d 0))
  have z : orbit T B 0 x = B x := by simp [orbit_apply,tick_zero]
  simpa only [boundary_eq,smul_sub,integral_same,sub_zero,zero_add,add_comm r,z,
    _root_.sub_apply] using h

theorem step_total : Step T (total T B r) (orbit T B r - B) := by
  intro x
  rw [hasDerivAt_iff_tendsto_slope_zero]
  simp only [tick_zero,zero_add,sub_self,sub_zero]
  have h : Tendsto (fun t => tick T t x - x) (𝓝[≠] 0) (𝓝 0) := by
    simpa only [tick_zero,sub_self] using
      (tendsto_nhdsWithin_of_tendsto_nhds (s := {0}ᶜ) ((tick_cont T x).tendsto 0)).sub_const x
  have e : Tendsto (fun t : ℝ => t⁻¹ • changeAt T B r t (tick T t x - x))
      (𝓝[≠] 0) (𝓝 0) := by
    rw [tendsto_zero_iff_norm_tendsto_zero]
    have l := h.norm.const_mul (2 * ‖B‖)
    rw [norm_zero,mul_zero] at l
    refine squeeze_zero' (Eventually.of_forall fun _ => norm_nonneg _) ?_ l
    have nz : ∀ᶠ t : ℝ in 𝓝[≠] 0, t ≠ 0 := self_mem_nhdsWithin
    filter_upwards [nz] with t ht
    rw [norm_smul,norm_inv,inv_mul_le_iff₀ (norm_pos_iff.mpr ht),mul_comm ‖t‖]
    exact boundary_bound T B r t _
  have l := e.add (boundary_limit T B r x)
  rw [zero_add] at l
  apply l.congr'
  filter_upwards with t
  rw [← smul_add,← map_add,sub_add_cancel]
  simp only [changeAt,_root_.sub_apply,orbit_apply,tick_add,neg_add_cancel,tick_zero]

#print axioms slide
#print axioms boundary_bound
#print axioms boundary_limit
#print axioms step_total
end StressCharge.Wightman
