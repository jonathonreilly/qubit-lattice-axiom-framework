import ChargeHeatSeries

/-! Isotropy of the cumulative vacuum norms suffices to identify
the three heat functions, including any mass at energy zero. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Wightman.Pulse

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E) {F : Corners E} {A : Layer E}
  {u V : ℝ} {x : H} {j D : ℕ}

include hE in
theorem at_zero (x : H) :
    Tendsto (fun a => E (low a) x) (𝓝[>] (0:ℝ)) (𝓝 (E (low 0) x)) := by
  have b : ∀ᶠ a in 𝓝[>] (0:ℝ), Measurable (mark (low a)) ∧
      ∀ p, ‖mark (low a) p‖ ≤ 1 := by
    refine Eventually.of_forall fun a => ⟨(mark_bound _).1,fun p => ?_⟩
    by_cases h : p ∈ (low a).1 <;> simp [mark,h]
  have l := spectral_limit hE x (mark_bound (low 0)) b (fun p => by
    apply tendsto_const_nhds.congr'
    by_cases h : p ∈ (low 0).1
    · filter_upwards [self_mem_nhdsWithin] with a ha
      have d : p ∈ (low a).1 := (show |p 0| ≤ 0 from h).trans (show 0 < a from ha).le
      simp [mark,h,d]
    · filter_upwards [mem_nhdsWithin_of_mem_nhds
        (gt_mem_nhds (lt_of_not_ge h : 0 < |p 0|))] with a ha
      have d : p ∉ (low a).1 := not_le.mpr ha
      simp [mark,h,d])
  simpa only [mark,pvmIntegral_indicator_one hE.isPVM facts weakFacts] using l

def energyLaw (hE : T.IsEnergyMomentumMeasure E) (x : H) :=
  (diagPos hE.isPVM x).map (fun p => |p 0|)

theorem cumulative (x : H) (a : ℝ) :
    (energyLaw hE x).real (Set.Iic a) = ‖E (low a) x‖^2 := by
  have q := norm_pvmIntegral_apply_sq hE.isPVM facts calcFacts weakFacts (mark_bound (low a)) x
  rw [mark,pvmIntegral_indicator_one hE.isPVM facts weakFacts] at q
  rw [q,energyLaw,measureReal_def,Measure.map_apply (measurable_pi_apply 0).abs measurableSet_Iic]
  have l : (fun p => ‖mark (low a) p‖^2) = (low a).1.indicator (fun _ => (1:ℝ)) := by
    funext p
    by_cases h : p ∈ (low a).1 <;> simp [mark,h]
  change _ = ∫ p, ‖mark (low a) p‖^2 ∂diagPos hE.isPVM x
  rw [l,integral_indicator (low a).2,setIntegral_const,smul_eq_mul,mul_one]
  rfl

theorem heat_eq {y : H} (h : ∀ a, 0 < a → ‖E (low a) x‖ = ‖E (low a) y‖)
    (t : ℝ) : heat hE x t = heat hE y t := by
  have m : Measurable fun p : RealVec4 => |p 0| := (measurable_pi_apply 0).abs
  have := isFiniteMeasure_diagPos hE.isPVM facts x
  have := isFiniteMeasure_diagPos hE.isPVM facts y
  have fx : IsFiniteMeasure (energyLaw hE x) := by unfold energyLaw; infer_instance
  have fy : IsFiniteMeasure (energyLaw hE y) := by unfold energyLaw; infer_instance
  have e : energyLaw hE x = energyLaw hE y := by
    apply Measure.ext_of_Iic
    intro a
    rw [← ENNReal.toReal_eq_toReal_iff' (measure_ne_top _ _) (measure_ne_top _ _),
      ← measureReal_def,← measureReal_def,cumulative,cumulative]
    rcases lt_trichotomy a 0 with d|rfl|d
    · have z : E (low a) = 0 := by
        have k : low a = ⟨∅,MeasurableSet.empty⟩ :=
          Subtype.ext (Set.eq_empty_of_forall_notMem fun p => not_le.mpr (d.trans_le (abs_nonneg (p 0))))
        rw [k,apply_empty hE.isPVM facts]
      rw [z]
      simp
    · have q := (at_zero hE x).norm.congr' (show (fun u => ‖E (low u) x‖) =ᶠ[𝓝[>] 0]
          (fun u => ‖E (low u) y‖) from by filter_upwards [self_mem_nhdsWithin] with a ha using h a ha)
      rw [tendsto_nhds_unique q (at_zero hE y).norm]
    · rw [h _ d]
  let f := fun a : ℝ => Real.exp (-t*a)
  have r : ∀ z, heat hE z t = ∫ a, f a ∂energyLaw hE z :=
    fun z => (integral_map m.aemeasurable (show Continuous f by unfold f; fun_prop
      ).aestronglyMeasurable).symm
  rw [r,r,e]

#print axioms at_zero
#print axioms cumulative
#print axioms heat_eq
end StressCharge.Wightman.Pulse
