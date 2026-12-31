import WilsonPlaneShort

/-! A transition that keeps D and fills in A using only E.
For A-local tests this is the true conditional expectation on E. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Information.Patch
open Fold Wave Split Strip Junction

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)
variable (m : Diagram N)

def kernel : Obs G N := ⟨fun U => m.A.density ct β U / m.E.density ct β U,
  (m.A.density ct β).continuous.div (m.E.density ct β).continuous
    (fun U => (m.E.pos ct β U).ne')⟩

theorem kp (U : Field G N) : 0 < kernel ct β m U :=
  div_pos (m.A.pos ct β _) (m.E.pos ct β _)

theorem seen : m.A.reads (kernel ct β m) := fun U V =>
  congrArg₂ (· / ·) (m.A.reads_avg _ U V)
    (m.E.reads_mono _ m.ea (m.E.reads_avg _) U V)

def step : Module.End ℝ (Obs G N) where
  toFun f := m.D.avg (kernel ct β m * f)
  map_add' f g := by
    ext U
    let a := kernel ct β m
    have i (h : Obs G N) : Integrable (fun V => a (m.D.join U V) * h (m.D.join U V))
        (base G N) := integrable _ ((a.continuous.mul h.continuous).comp
          ((sew_cont _ _).comp (continuous_const.prodMk continuous_id)))
    simp only [Region.avg,ContinuousMap.coe_mk,marginal,ContinuousMap.mul_apply,
      ContinuousMap.add_apply,mul_add]
    exact integral_add (i f) (i g)
  map_smul' r f := by
    ext U
    simp only [Region.avg,ContinuousMap.coe_mk,marginal,ContinuousMap.mul_apply,
      ContinuousMap.smul_apply,smul_eq_mul,RingHom.id_apply,
      mul_left_comm (kernel ct β m _) r,integral_const_mul]

theorem act (f : Obs G N) (U : Field G N) :
    step ct β m f U = ∫ V, m.E.conditional m.A ct β U V * f (m.D.join U V) ∂base G N := by
  change (∫ V, kernel ct β m (m.D.join U V) * f (m.D.join U V) ∂base G N) = _
  simp only [m.restrict (seen ct β m)]
  simp only [kernel,ContinuousMap.coe_mk,Region.conditional,
    show ∀ V, m.E.density ct β (m.E.join U V) = _ from m.E.reads_avg _ U]
  rfl

theorem on_right {f : Obs G N} (hf : m.A.reads f) :
    step ct β m f = m.E.given ct β f := by
  ext U
  rw [act,← m.E.evaluate m.A ct β U m.ea f hf]
  simp only [m.restrict hf]

theorem unit_step : step ct β m 1 = 1 := by
  ext U
  rw [act]
  simp only [ContinuousMap.one_apply,mul_one,m.E.normalize m.A ct β U m.ea]

theorem fixed_left {g : Obs G N} (hg : m.D.reads g) (f : Obs G N) :
    step ct β m (f*g) = step ct β m f * g := by
  change m.D.avg (kernel ct β m * _) = m.D.avg (kernel ct β m * f) * g
  rw [← mul_assoc,m.D.extract _ _ hg]

#print axioms on_right
#print axioms unit_step
#print axioms fixed_left
end ObliqueWilson.Time.Information.Patch
