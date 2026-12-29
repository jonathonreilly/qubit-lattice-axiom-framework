import Approximate
import Gain
import Distribution

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Phase
noncomputable section

/-- A number built from the original mixture with at most two
insertions of the finite stencil. -/
def residual (σ : TupleFunctional) (m : ℝ) (Z : PositiveSpan) :=
  moments σ (form Z (Real.exp (-m)^2)) 1 2 []

variable {S : CumulantFamily} {A : DecompositionData} {m : ℝ}

theorem residual_gain (ha : A.IsCanonical (centredOf S)) (m : ℝ) (Z : PositiveSpan) :
    1 - residual (centredOf S) m Z =
      ∫ ξ, gain (defect (A.comp ξ) (Real.exp (-m)^2) Z 0) ∂A.law := by
  have := ha.compact
  have := ha.isProb
  let f (ξ : A.space) := defect (A.comp ξ) (Real.exp (-m)^2) Z 0
  have hc : Continuous f := continuous_defect ha _ _ _
  have hi : Integrable (fun ξ => (1 - f ξ)^2) A.law :=
    ((continuous_const.sub hc).pow 2).integrable_of_hasCompactSupport
      (HasCompactSupport.of_compactSpace _)
  have hid (x : ℝ) : gain x = 1 - (1-x)^2 := by unfold gain; ring
  rw [residual,moment_eq ha]
  simp only [train,List.map_nil,List.prod_nil,mul_one,form_eq,hid]
  rw [integral_sub (integrable_const (1:ℝ)) hi]
  simp [f]

theorem gain_integrable (ha : A.IsCanonical (centredOf S)) (m : ℝ) (Z : PositiveSpan) :
    Integrable (fun ξ => gain (defect (A.comp ξ) (Real.exp (-m)^2) Z 0)) A.law := by
  have := ha.compact
  have := ha.isProb
  have hc : Continuous gain := by unfold gain; fun_prop
  exact (hc.comp (continuous_defect ha _ _ _)).integrable_of_hasCompactSupport
    (HasCompactSupport.of_compactSpace _)

theorem gain_upper (h : Rich S) (ha : A.IsCanonical (centredOf S)) (hm : 0 < m)
    (Z : PositiveSpan) :
    1 - residual (centredOf S) m Z ≤ A.law.real (gapEvent A m)ᶜ := by
  have := ha.isProb
  have ho := (gap_closed h ha hm).isOpen_compl.measurableSet
  rw [residual_gain ha,← integral_indicator_one ho]
  apply integral_mono (gain_integrable ha m Z) ((integrable_const _).indicator ho)
  intro ξ
  by_cases hx : ξ ∈ (gapEvent A m)ᶜ
  · rw [Set.indicator_of_mem hx]
    exact gain_le _
  rw [Set.indicator_of_notMem hx]
  exact gain_nonpos (le_of_not_gt fun hp => hx (violations_subset h ha hm Z hp))

theorem gain_lower (h : Rich S) (ha : A.IsCanonical (centredOf S)) (hm : 0 < m)
    {K : Set A.space} (hk : IsCompact K) (hb : K ⊆ (gapEvent A m)ᶜ)
    {ε : ℝ} (he : 0 < ε) (he' : ε ≤ 1) :
    ∃ W, A.law.real K ≤ 1 - residual (centredOf S) m W + 3*ε := by
  have := ha.metrizable
  have := ha.isProb
  let r := Real.exp (-m)^2
  have hv : ∃ Z d, 0 < d ∧ ∀ ξ ∈ K, d ≤ defect (A.comp ξ) r Z 0 := by
    rcases K.eq_empty_or_nonempty with hh | hh
    · exact ⟨0,1,zero_lt_one,by simp [hh]⟩
    obtain ⟨Z,hZ⟩ := compact_test h ha hm hk hh hb
    obtain ⟨x,hx,hl⟩ := hk.exists_isMinOn hh (continuous_defect ha r Z 0).continuousOn
    exact ⟨Z,_,hZ hx,fun ξ hξ => hl hξ⟩
  obtain ⟨Z,d,hd,hZ⟩ := hv
  let f (ξ : A.space) := defect (A.comp ξ) r Z 0
  have hf : Continuous f := continuous_defect ha _ _ _
  have hg : Continuous (fun ξ => clipFactor d (f ξ)) :=
    (hf.max continuous_const).sqrt.div (hf.max continuous_const)
      (fun ξ => (hd.trans_le (le_max_right _ _)).ne')
  obtain ⟨W,hw⟩ := approximate_defect h ha Z r hg he
  refine ⟨W,?_⟩
  have hi := gain_integrable ha m W
  have heq : (∫ _ : A.space, 3*ε ∂A.law) = 3*ε := by simp
  rw [residual_gain ha,← heq,← integral_add hi (integrable_const _),
    ← integral_indicator_one hk.measurableSet]
  apply integral_mono ((integrable_const _).indicator hk.measurableSet) (hi.add (integrable_const _))
  intro ξ
  obtain ⟨hn,hu,hv'⟩ := clipped hd (f ξ)
  apply le_trans _ (near_gain he' hn hu (hw ξ))
  by_cases hx : ξ ∈ K
  · rw [Set.indicator_of_mem hx,hv' (hZ ξ hx)]
    exact le_rfl
  rw [Set.indicator_of_notMem hx]
  exact hn

theorem two_moments (h : Rich S) (ha : A.IsCanonical (centredOf S)) (hm : 0 < m)
    {b : ℝ} : (∀ Z, b ≤ residual (centredOf S) m Z) ↔ b ≤ A.law.real (gapEvent A m) := by
  have := ha.compact
  have := ha.isProb
  have := ha.metrizable
  have hc : A.law.real (gapEvent A m)ᶜ = 1 - A.law.real (gapEvent A m) := by
    rw [measureReal_compl (gap_closed h ha hm).measurableSet]
    simp [Measure.real]
  constructor
  · intro hall
    have upper (K : Set A.space) (hK : K ⊆ (gapEvent A m)ᶜ) (hk : IsCompact K) :
        A.law.real K ≤ 1-b := by
      by_contra! hh
      let u := A.law.real K - (1-b)
      have hu : 0 < u := sub_pos.mpr hh
      obtain ⟨W,hW⟩ := gain_lower h ha hm hk hK
        (lt_min (show (0:ℝ) < u/4 by positivity) zero_lt_one) (min_le_right _ _)
      have hmin := min_le_left (u/4) 1
      unfold u at hW hmin
      linarith only [hall W,hW,hmin,hh]
    have hn : 0 ≤ 1-b := measureReal_nonneg.trans (upper ∅ (Set.empty_subset _) isCompact_empty)
    have hle : A.law (gapEvent A m)ᶜ ≤ ENNReal.ofReal (1-b) := by
      rw [(gap_closed h ha hm).isOpen_compl.measure_eq_iSup_isCompact A.law]
      refine iSup_le fun K => iSup_le fun hK => iSup_le fun hk => ?_
      exact (ENNReal.toReal_le_toReal (measure_ne_top A.law K) ENNReal.ofReal_ne_top).mp
        (by rw [ENNReal.toReal_ofReal hn]; exact upper K hK hk)
    have hl : A.law.real (gapEvent A m)ᶜ ≤ 1-b :=
      (ENNReal.toReal_mono ENNReal.ofReal_ne_top hle).trans_eq (ENNReal.toReal_ofReal hn)
    linarith only [hl,hc]
  · intro hb Z
    linarith only [gain_upper h ha hm Z,hc,hb]

theorem lower_iff (h : Rich S) (ha : A.IsCanonical (centredOf S)) (hm : 0 < m)
    {b : ℝ} : (∀ Z, b ≤ residual (centredOf S) m Z) ↔ ceilingAt (centredOf S) m (1-b) := by
  rw [two_moments h ha hm,distribution h ha hm,sub_sub_cancel]

#print axioms residual_gain
#print axioms gain_integrable
#print axioms gain_upper
#print axioms gain_lower
#print axioms two_moments
#print axioms lower_iff
end
end Phase
