import WilsonPlaneVariance

/-! All insertions may use the same information, including translates. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.SlabEnergy
open Fold Wave Information

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)

variable (m : Diagram N)

theorem pointwise (f : Obs G N) (hf : m.A.reads f) (U : Field G N) :
    0 ≤ m.D.given ct β (m.logRatio ct β) U ∧
    (m.D.given ct β f U - m.E.given ct β f U)^2 ≤
      m.D.given ct β (m.logRatio ct β) U *
        (2 * (m.D.given ct β (f*f) U + m.E.given ct β (f*f) U)) := by
  let p := m.D.conditional m.B ct β U
  let q := m.E.conditional m.A ct β U
  have c : Continuous (fun V => f (m.D.join U V)) :=
    f.continuous.comp ((sew_cont m.D.d m.D.k).comp (continuous_const.prodMk continuous_id))
  have a := comparison (base G N) p q (m.D.cont m.B ct β U) (m.E.cont m.A ct β U)
    (m.D.positive m.B ct β U) (m.E.positive m.A ct β U) (m.D.normalize m.B ct β U m.db)
    (m.E.normalize m.A ct β U m.ea) _ c
  have z := nonneg (base G N) p q (m.D.cont m.B ct β U) (m.E.cont m.A ct β U)
    (m.D.positive m.B ct β U) (m.E.positive m.A ct β U) (m.D.normalize m.B ct β U m.db)
    (m.E.normalize m.A ct β U m.ea)
  have b (V : Field G N) : Real.log (p V) - Real.log (q V) = m.logRatio ct β (m.D.join U V) := by
    rw [Diagram.logRatio,ContinuousMap.sub_apply,m.restrict (m.small ct β)]
    exact congrArg₂ (· - ·) (m.D.log_eq m.B ct β U V) (m.E.log_eq m.A ct β U V)
  have k : m.A.reads (f*f) := by intro V W; simp only [ContinuousMap.mul_apply,hf V W]
  rw [← m.D.evaluate m.B ct β U m.db _ (m.large ct β),
    ← m.D.evaluate m.B ct β U m.db f (m.A.reads_mono m.B m.ab hf),
    ← m.D.evaluate m.B ct β U m.db (f*f) (m.A.reads_mono m.B m.ab k),
    ← m.E.evaluate m.A ct β U m.ea f hf,← m.E.evaluate m.A ct β U m.ea (f*f) k]
  simp only [b] at a z
  simp only [ContinuousMap.mul_apply,← m.restrict hf]
  exact ⟨z,a⟩

variable [IsProbabilityMeasure (law G N β)] {ι : Type*} [Fintype ι]

theorem array (f : ι → Obs G N) (hf : ∀ i, m.A.reads (f i)) {C : ℝ}
    (d : ∀ U, m.D.given ct β (∑ i, f i*f i) U ≤ C)
    (e : ∀ U, m.E.given ct β (∑ i, f i*f i) U ≤ C) :
    (∑ i, energyOf β (m.D.given ct β (f i) - m.E.given ct β (f i))) ≤
      4*C * m.info ct β := by
  let g := fun i => m.D.given ct β (f i) - m.E.given ct β (f i)
  let v := m.D.given ct β (m.logRatio ct β)
  let μ := law G N β
  have l (U : Field G N) : (∑ i, g i U * g i U) ≤ 4*C*v U := by
    have t : 0 ≤ v U := (pointwise ct β m 0 (by intro _ _; rfl) U).1
    have w := add_le_add (d U) (e U)
    simp only [map_sum,ContinuousMap.sum_apply] at w
    have r := sum_le_sum (s:=univ) (fun i _ => (pointwise ct β m _ (hf i) U).2)
    simp only [← mul_sum,sum_add_distrib] at r
    simp only [g,ContinuousMap.sub_apply,← sq,v]
    unfold v at t
    linarith only [r,mul_le_mul_of_nonneg_left w t]
  have a := integral_mono (integrable_finsetSum univ (fun i _ => mul_int μ (g i) (g i)))
    ((integrable μ v.continuous).const_mul (4*C)) l
  rw [integral_finsetSum univ (fun i _ => mul_int μ (g i) (g i)),integral_const_mul,
    m.D.mean ct β (m.logRatio ct β),m.mean ct β] at a
  exact a

#print axioms pointwise
#print axioms array
end ObliqueWilson.Time.SlabEnergy
