import Product

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Phase
noncomputable section

variable {σ : TupleFunctional} {C : SystemsWithFiveBounds.LimitConstants}
    {p : IsPosSemidef (reflectionForm σ)}

theorem later_vector (hr : HasReconstruction σ p) (X : Upper) (t : ℝ≥0) :
    posClass σ p (posTupleVec (later X t)) = timeShift σ p t (posClass σ p (posTupleVec X)) := by
  have he := hr.2.1.2.1 0 (posTupleVec (later X t))
  rw [(dynamics hr).zero, NNReal.coe_zero, zero_smul] at he
  rw [he, hr.2.1.2.1]
  have hid (Y : SepTuple) : push (SeparatedTuples.translate 0) Y = Y := by
    apply Subtype.ext
    rw [push_translate_val, pushList_translate]
    convert List.map_id Y.val using 2
    funext f u
    exact congrArg f (sub_zero u)
  simp only [posTupleVec,pushSpan_basisVec,hid,later]

theorem later_doublet (hr : HasReconstruction σ p) (Y : Upper) (n : ℕ) :
    σ (doublet (later Y n)) =
    σ ((push TimeAxis.timeReflection Y.val).juxt
      (push (translate (((n:ℝ)+n) • timeBasisVec)) Y.val)) := by
  apply Complex.ofReal_injective
  unfold doublet
  rw [← at_zero hr,later_vector hr,(dynamics hr).symm,← (dynamics hr).add,
    matrix hr,NNReal.coe_add,NNReal.coe_natCast]

theorem cluster_eventually (C : SystemsWithFiveBounds.LimitConstants)
    (P Q : SepTuple) {v : ℕ → InfiniteLattice.AmbientSpace}
    (hv : Tendsto (fun n => TorusMetric.euclidNormVec (v n)) atTop atTop)
    {δ : ℝ} (hd : 0 < δ) :
    ∀ᶠ n in atTop, ∀ τ, SystemsWithFiveBounds.InverseSquareClustering C τ →
      P.Composable (push (translate (v n)) Q) ∧
      |τ (P.juxt (push (translate (v n)) Q)) - τ P * τ Q| < δ := by
  have ht : Tendsto (fun n => C.clusterConst P Q *
      (TorusMetric.euclidNormVec (v n) ^ 2)⁻¹) atTop (𝓝 0) := by
    simpa [Function.comp_def,inv_pow] using
      ((tendsto_inv_atTop_zero.comp hv).pow 2).const_mul (C.clusterConst P Q)
  filter_upwards [hv.eventually (eventually_ge_atTop (C.clusterRadius P Q)),
    ht.eventually (gt_mem_nhds hd)] with n hn hl
  intro τ hc
  obtain ⟨hj,hk⟩ := hc P Q _ hn
  exact ⟨hj,hk.trans_lt hl⟩

theorem late_cluster (C : SystemsWithFiveBounds.LimitConstants) (Y : Upper)
    {δ : ℝ} (hd : 0 < δ) :
    ∃ t : ℕ, ∀ τ, HasUniqueVacuum τ → SystemsWithFiveBounds.InverseSquareClustering C τ →
      |τ (doublet (later Y t)) - (τ Y.val)^2| < δ := by
  let v (n : ℕ) := ((n:ℝ)+n) • timeBasisVec
  have hb : Tendsto (fun n => TorusMetric.euclidNormVec (v n)) atTop atTop := by
    refine tendsto_atTop_mono (f := fun n : ℕ => (n:ℝ)) (fun n => ?_) tendsto_natCast_atTop_atTop
    apply le_trans _ (coord (v n))
    simp only [v,timeBasisVec,PeriodicLattice.coordVec,Pi.smul_apply,Pi.single_eq_same,
      smul_eq_mul,mul_one]
    exact (le_add_of_nonneg_right (by positivity)).trans (le_abs_self _)
  obtain ⟨t,ht⟩ := (cluster_eventually C (push TimeAxis.timeReflection Y.val) Y.val hb hd).exists
  refine ⟨t,fun τ hs hc => ?_⟩
  obtain ⟨_,hr,_⟩ := hs
  rw [later_doublet hr,sq]
  simpa only [reflected hr Y] using (ht τ hc).2

theorem far_cluster (C : SystemsWithFiveBounds.LimitConstants) (P Q : SepTuple)
    {δ : ℝ} (hd : 0 < δ) :
    ∀ᶠ n in atTop, ∀ τ, SystemsWithFiveBounds.InverseSquareClustering C τ →
      P.Composable (push (translate (embedSpatial (space n))) Q) ∧
      |τ (P.juxt (push (translate (embedSpatial (space n))) Q)) - τ P * τ Q| < δ := by
  apply cluster_eventually C P Q (v := fun n => embedSpatial (space n)) _ hd
  have hz : space 0 = 0 := by ext i; fin_cases i <;> simp [space]
  simpa only [hz,sub_zero,NNReal.coe_zero,zero_smul,zero_add] using far 0 0

#print axioms later_vector
#print axioms later_doublet
#print axioms cluster_eventually
#print axioms late_cluster
#print axioms far_cluster
end
end Phase
