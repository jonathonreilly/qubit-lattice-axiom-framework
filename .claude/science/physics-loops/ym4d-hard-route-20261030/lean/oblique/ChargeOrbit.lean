import ChargeAction

/-! Pointwise interval averages of the time translates of a bounded
operator. Strong continuity suffices, even on nonseparable spaces. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

variable (T : HermitianScalarTheory H)

theorem tick_add (s t : ℝ) (x : H) :
    tick T s (tick T t x) = tick T (s+t) x := by
  have e : time (s+t) = time s + time t := by ext i; fin_cases i <;> simp [time]
  simp only [tick,e,rep_add]

theorem tick_cont (x : H) : Continuous fun t => tick T t x := by
  have c : Continuous fun t : ℝ => pureTranslation (time t) := by
    have a : Continuous time := by
      apply continuous_pi
      intro i
      fin_cases i <;> simp [time] <;> fun_prop
    exact (a.prodMk continuous_const).subtype_mk _
  exact (T.rep_continuous x).comp c

theorem moving {f : ℝ → H} (cf : Continuous f) :
    Continuous fun t => tick T t (f t) := by
  rw [continuous_iff_continuousAt]
  intro s
  rw [Metric.continuousAt_iff]
  intro ε hp
  have c := (cf.tendsto s).dist (tendsto_const_nhds (x := f s))
  have d := ((tick_cont T (f s)).tendsto s).dist
    (tendsto_const_nhds (x := tick T s (f s)))
  have u := c.add d
  simp only [dist_self,add_zero] at u
  obtain ⟨δ,hδ,a⟩ := Metric.eventually_nhds_iff.mp (u.eventually (gt_mem_nhds hp))
  refine ⟨δ,hδ,fun {t} ht => ?_⟩
  have z := dist_triangle (tick T t (f t)) (tick T t (f s)) (tick T s (f s))
  rw [LinearIsometryEquiv.dist_map] at z
  exact z.trans_lt (a ht)

def orbit (B : BddOp H) (t : ℝ) : BddOp H :=
  ((tick T t).toContinuousLinearEquiv : H →L[ℂ] H).comp
    (B.comp ((tick T (-t)).toContinuousLinearEquiv : H →L[ℂ] H))

theorem orbit_apply (B : BddOp H) (t : ℝ) (x : H) :
    orbit T B t x = tick T t (B (tick T (-t) x)) := rfl

theorem orbit_cont (B : BddOp H) (x : H) : Continuous fun t => orbit T B t x :=
  moving T (B.continuous.comp ((tick_cont T x).comp continuous_neg))

theorem orbit_add (B : BddOp H) (t u : ℝ) :
    orbit T (orbit T B t) u = orbit T B (u+t) := by
  ext x
  simp only [orbit_apply,tick_add,neg_add_rev]

theorem orbit_bound (B : BddOp H) (t : ℝ) (x : H) :
    ‖orbit T B t x‖ ≤ ‖B‖ * ‖x‖ := by
  rw [orbit_apply,LinearIsometryEquiv.norm_map]
  simpa only [LinearIsometryEquiv.norm_map] using B.le_opNorm (tick T (-t) x)

open intervalIntegral

theorem integral_bound (B : BddOp H) (x : H) (a b : ℝ) :
    ‖∫ t in a..b, orbit T B t x‖ ≤ ‖B‖ * ‖x‖ * |b-a| :=
  intervalIntegral.norm_integral_le_of_norm_le_const (fun t _ => orbit_bound T B t x)

def total (B : BddOp H) (r : ℝ) : BddOp H :=
  LinearMap.mkContinuous
    (⟨⟨fun x => ∫ t in (0:ℝ)..r, orbit T B t x, by
       intro x y
       simp only [map_add]
       exact integral_add ((orbit_cont T B x).intervalIntegrable _ _)
         ((orbit_cont T B y).intervalIntegrable _ _)⟩,by
       intro z x
       simp only [map_smul, RingHom.id_apply]
       exact intervalIntegral.integral_smul _ _⟩ : H →ₗ[ℂ] H)
    (‖B‖ * |r|) (fun x => by
      simpa only [LinearMap.coe_mk,AddHom.coe_mk,sub_zero,mul_right_comm _ ‖x‖]
        using integral_bound T B x 0 r)

theorem total_apply (B : BddOp H) (r : ℝ) (x : H) :
    total T B r x = ∫ t in (0:ℝ)..r, orbit T B t x := rfl

#print axioms tick_add
#print axioms orbit_cont
#print axioms orbit_add
#print axioms total_apply
end StressCharge.Wightman
