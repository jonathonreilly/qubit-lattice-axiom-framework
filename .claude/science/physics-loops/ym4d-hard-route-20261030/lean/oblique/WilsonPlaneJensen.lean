import WilsonPlaneRefresh

/-! Compare the conditional law to a normalized positive test. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Information.Patch
open Fold Wave Split Strip Junction

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)
variable (m : Diagram N)

theorem stay {g : Obs G N} (hg : m.D.reads g) : step ct β m g = g := by
  simpa only [unit_step,one_mul] using fixed_left ct β m hg 1

theorem monotone_step {f g : Obs G N} (h : ∀ U, f U ≤ g U) (U : Field G N) :
    step ct β m f U ≤ step ct β m g U := by
  have i (a : Obs G N) : Integrable
      (fun V => m.E.conditional m.A ct β U V * a (m.D.join U V)) (base G N) :=
    integrable _ ((m.E.cont m.A ct β U).mul
      (a.continuous.comp ((sew_cont _ _).comp (continuous_const.prodMk continuous_id))))
  rw [act,act]
  exact integral_mono (i f) (i g) (fun V =>
    mul_le_mul_of_nonneg_left (h _) (m.E.positive m.A ct β U V).le)

theorem preserve (f : Obs G N) :
    (∫ U, (kernel ct β m * m.D.avg f) U ∂base G N) = ∫ U, f U ∂base G N := by
  have k : m.D.avg (kernel ct β m) = 1 := by
    have a := unit_step ct β m
    change m.D.avg (kernel ct β m * 1) = 1 at a
    rwa [mul_one] at a
  simp only [ContinuousMap.mul_apply]
  rw [← marginal_int m.D.d m.D.k (kernel ct β m).continuous (m.D.avg f).continuous
    (m.D.reads_avg f)]
  change (∫ U, m.D.avg (kernel ct β m) U * m.D.avg f U ∂base G N) = _
  rw [k]
  simpa only [Region.avg,ContinuousMap.coe_mk,ContinuousMap.one_apply,one_mul,mul_one] using
    (marginal_int m.D.d m.D.k f.continuous (f:=fun _ => (1:ℝ)) continuous_const
      (fun _ _ => rfl))

theorem jensen {f : Obs G N} (p : ∀ U, 0 < f U) (U : Field G N) :
    step ct β m (logs f p - logs (kernel ct β m) (kp ct β m)) U ≤
      Real.log (m.D.avg f U) := by
  let k := kernel ct β m
  let a := m.D.avg f U
  have ha : 0 < a := marginal_pos _ _ f.continuous p _
  let b : Obs G N := ⟨fun V => f V / k V / a,
    (f.continuous.div k.continuous fun V => (kp ct β m V).ne').div_const _⟩
  have e : k*b = a⁻¹ • f := by
    ext V
    change k V * (f V / k V / a) = a⁻¹ * f V
    rw [← mul_div_assoc,mul_div_cancel₀ _ (kp ct β m V).ne',inv_mul_eq_div]
  have u : step ct β m b U = 1 := by
    change m.D.avg (k*b) U = _
    rw [e]
    change (∫ V, a⁻¹ * f (m.D.join U V) ∂base G N) = 1
    rw [integral_const_mul]
    exact inv_mul_cancel₀ ha.ne'
  have h := monotone_step ct β m (f := logs f p - logs k (kp ct β m) -
      Real.log a • (1 : Obs G N)) (g:= b - 1) (fun V => by
    have t := Real.log_le_sub_one_of_pos (div_pos (div_pos (p V) (kp ct β m V)) ha)
    rw [Real.log_div (div_pos (p V) (kp ct β m V)).ne' ha.ne',
      Real.log_div (p V).ne' (kp ct β m V).ne'] at t
    simpa only [ContinuousMap.sub_apply,ContinuousMap.smul_apply,ContinuousMap.one_apply,
      smul_eq_mul,mul_one,logs,ContinuousMap.coe_mk,b,k] using t) U
  rw [map_sub,map_smul,map_sub _ b 1,unit_step,ContinuousMap.sub_apply,ContinuousMap.smul_apply,
    ContinuousMap.sub_apply,u,ContinuousMap.one_apply,smul_eq_mul,mul_one,sub_self] at h
  exact sub_nonpos.mp h

#print axioms preserve
#print axioms jensen
end ObliqueWilson.Time.Information.Patch
