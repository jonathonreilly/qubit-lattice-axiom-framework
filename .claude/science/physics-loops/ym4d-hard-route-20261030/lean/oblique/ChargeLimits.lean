import ChargeSpeed

/-! A strong convergence lemma for bounded spectral multipliers,
including limits taken within a complex half-domain. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E)

variable {f g : RealVec4 → ℂ} {u z : ℂ} {s b C : ℝ} {S : Set ℂ}

theorem sub_bdd (hf : IsBddMeasurableFun f) (hg : IsBddMeasurableFun g) :
    IsBddMeasurableFun (fun p => f p - g p) := by
  obtain ⟨m,M,h⟩ := hf
  obtain ⟨n,N,k⟩ := hg
  exact ⟨m.sub n,M+N,fun p => (norm_sub_le _ _).trans (add_le_add (h p) (k p))⟩

include hE in
theorem spectral_sub (hf : IsBddMeasurableFun f) (hg : IsBddMeasurableFun g) :
    pvmIntegral E (fun p => f p - g p) = pvmIntegral E f - pvmIntegral E g := by
  have d := pvmIntegral_linear_comb hE.isPVM facts calcFacts weakFacts 1 (-1) hf hg
  simpa only [one_mul,neg_one_mul,← sub_eq_add_neg,one_smul,neg_smul] using d

include hE in
theorem spectral_limit {ι : Type} {l : Filter ι} [l.IsCountablyGenerated] {F : ι → RealVec4 → ℂ}
    (x : H) (hg : IsBddMeasurableFun g)
    (h : ∀ᶠ u in l, Measurable (F u) ∧ ∀ p, ‖F u p‖ ≤ C)
    (a : ∀ p, Tendsto (fun u => F u p) l (𝓝 (g p))) :
    Tendsto (fun u => pvmIntegral E (F u) x) l (𝓝 (pvmIntegral E g x)) := by
  have := isFiniteMeasure_diagPos hE.isPVM facts x
  obtain ⟨M,m⟩ := hg.2
  let w := fun u p => ‖F u p - g p‖^2
  have r : Tendsto (fun u => ∫ p, w u p ∂diagPos hE.isPVM x) l
      (𝓝 (∫ _ : RealVec4, (0:ℝ) ∂diagPos hE.isPVM x)) := by
    apply tendsto_integral_filter_of_dominated_convergence (fun _ => (C+M)^2)
    · filter_upwards [h] with u hu
      exact ((hu.1.sub hg.1).norm.pow_const 2).aestronglyMeasurable
    · filter_upwards [h] with u hu
      filter_upwards with p
      rw [show w u p = _ from rfl,Real.norm_of_nonneg (sq_nonneg _)]
      exact pow_le_pow_left₀ (norm_nonneg _) ((norm_sub_le _ _).trans
        (add_le_add (hu.2 p) (m p))) _
    · exact integrable_const _
    · filter_upwards with p
      simpa using ((a p).sub_const (g p)).norm.pow 2
  rw [integral_zero] at r
  have d := r.sqrt
  rw [Real.sqrt_zero] at d
  rw [tendsto_iff_norm_sub_tendsto_zero]
  refine d.congr' ?_
  filter_upwards [h] with u hu
  have k : IsBddMeasurableFun (F u) := ⟨hu.1,C,hu.2⟩
  have e := norm_pvmIntegral_apply_sq hE.isPVM facts calcFacts weakFacts (sub_bdd k hg) x
  rw [spectral_sub hE k hg,_root_.sub_apply] at e
  unfold w
  rw [← e,Real.sqrt_sq (norm_nonneg _)]

#print axioms spectral_sub
#print axioms spectral_limit
end StressCharge.Wightman
