import WilsonSliceConditional

/-!
Condition on the intersection of two sets of link origins.
The error from also observing D is controlled by four expectations
of log marginal densities. B may contain extra variables.
-/
noncomputable section
open MeasureTheory YangMills.Wilson
namespace ObliqueWilson.Time.Information
open Fold Wave

structure Diagram (N : ℕ) where
  E : Region N
  D : Region N
  A : Region N
  B : Region N
  ed : E.sub D
  ea : E.sub A
  ab : A.sub B
  db : D.sub B
  meet : ∀ x, A.has x → D.has x → E.has x

namespace Diagram
variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (m : Diagram N) (ct : Continuous G.normalizedRealTrace) (β : ℝ)

omit [NeZero N] [SecondCountableTopology G.Carrier] in
theorem restrict {f : Obs G N} (h : m.A.reads f) (U V : Field G N) :
    f (m.D.join U V) = f (m.E.join U V) := by
  apply Band.same_kept m.A.d h
  intro x hx
  by_cases hd : m.D.k (m.D.d.r x)
  · simp [Region.join,sew,hd,show m.E.k (m.E.d.r x) = true from m.meet x hx hd]
  · have he : ¬m.E.k (m.E.d.r x) := fun e => hd (m.ed x e)
    simp [Region.join,sew,hd,he]

def logRatio :=
  (m.B.logD ct β - m.D.logD ct β) - (m.A.logD ct β - m.E.logD ct β)

def info :=
  (m.B.entropy ct β - m.D.entropy ct β) - (m.A.entropy ct β - m.E.entropy ct β)

omit [NeZero N] [SecondCountableTopology G.Carrier] in
theorem sub_reads {R : Region N} {f g : Obs G N} (a : R.reads f) (b : R.reads g) :
    R.reads (f-g) := by
  intro U V
  simp only [ContinuousMap.sub_apply,a U V,b U V]

theorem small : m.A.reads (m.A.logD ct β - m.E.logD ct β) :=
  sub_reads (m.A.log_reads ct β) (m.E.reads_mono m.A m.ea (m.E.log_reads ct β))

theorem large : m.B.reads (m.logRatio ct β) :=
  sub_reads (sub_reads (m.B.log_reads ct β) (m.D.reads_mono m.B m.db (m.D.log_reads ct β)))
    (m.A.reads_mono m.B m.ab (m.small ct β))

theorem pointwise (f : Obs G N) (hf : m.A.reads f) {M : ℝ} (bd : ∀ V, |f V| ≤ M) (U : Field G N) :
    (m.D.given ct β f U - m.E.given ct β f U)^2 ≤
      4*M^2 * m.D.given ct β (m.logRatio ct β) U := by
  let p := m.D.conditional m.B ct β U
  let q := m.E.conditional m.A ct β U
  have c : Continuous (fun V => f (m.D.join U V)) :=
    f.continuous.comp ((sew_cont m.D.d m.D.k).comp (continuous_const.prodMk continuous_id))
  have a := compare (base G N) p q _ (m.D.cont m.B ct β U) (m.E.cont m.A ct β U) c
    (m.D.positive m.B ct β U) (m.E.positive m.A ct β U) (m.D.normalize m.B ct β U m.db)
    (m.E.normalize m.A ct β U m.ea) (fun V => bd _)
  have b (V : Field G N) : Real.log (p V) - Real.log (q V) = m.logRatio ct β (m.D.join U V) := by
    rw [logRatio,ContinuousMap.sub_apply,m.restrict (m.small ct β)]
    exact congrArg₂ (· - ·) (m.D.log_eq m.B ct β U V) (m.E.log_eq m.A ct β U V)
  simp only [b] at a
  unfold p q at a
  rw [m.D.evaluate m.B ct β U m.db f (m.A.reads_mono m.B m.ab hf),
    m.D.evaluate m.B ct β U m.db _ (m.large ct β)] at a
  simp only [m.restrict hf] at a
  rwa [m.E.evaluate m.A ct β U m.ea f hf] at a

variable [IsProbabilityMeasure (law G N β)]
theorem mean : (∫ U, m.logRatio ct β U ∂law G N β) = m.info ct β := by
  let μ := law G N β
  have h (f g : Obs G N) : (∫ U, (f-g) U ∂μ) = (∫ U, f U ∂μ) - ∫ U, g U ∂μ :=
    integral_sub (integrable μ f.continuous) (integrable μ g.continuous)
  unfold logRatio
  rw [h,h,h]
  rfl

theorem loss_bound (f : Obs G N) (hf : m.A.reads f) {M : ℝ} (bd : ∀ V, |f V| ≤ M) :
    energyOf β (m.D.given ct β f - m.E.given ct β f) ≤ 4*M^2 * m.info ct β := by
  let g := m.D.given ct β f - m.E.given ct β f
  let v := m.D.given ct β (m.logRatio ct β)
  let μ := law G N β
  have a := integral_mono (mul_int μ g g) ((integrable μ v.continuous).const_mul (4*M^2))
    (fun U => by simpa only [sq,ContinuousMap.sub_apply,g,v] using m.pointwise ct β f hf bd U)
  rw [integral_const_mul,m.D.mean ct β (m.logRatio ct β),m.mean ct β] at a
  exact a

#print axioms restrict
#print axioms pointwise
#print axioms mean
#print axioms loss_bound
end Diagram
end ObliqueWilson.Time.Information
