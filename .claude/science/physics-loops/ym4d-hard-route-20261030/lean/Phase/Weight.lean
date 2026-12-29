import Uniform

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Phase
noncomputable section

/-- The event is defined on actual phases, including exceptional points. -/
def gapEvent (A : DecompositionData) (m : ℝ) : Set A.space :=
  {x | HasMassGap (A.comp x) m}

def violations (A : DecompositionData) (m : ℝ) (Z : PositiveSpan) : Set A.space :=
  {x | 0 < defect (A.comp x) (Real.exp (-m)^2) Z 0}

variable {S : CumulantFamily} {A : DecompositionData} {m : ℝ}

theorem gap_closed (h : Rich S) (ha : A.IsCanonical (centredOf S)) (hm : 0 < m) :
    IsClosed (gapEvent A m) := by
  have he : gapEvent A m = ⋂ Z : PositiveSpan, {x | defect (A.comp x) (Real.exp (-m)^2) Z 0 ≤ 0} := by
    ext x
    rw [Set.mem_iInter]
    exact step_iff (Excitation.unique h A ha x) hm
  rw [he]
  exact isClosed_iInter fun Z => isClosed_le (continuous_defect ha _ Z 0) continuous_const

theorem violations_subset (h : Rich S) (ha : A.IsCanonical (centredOf S))
    (hm : 0 < m) (Z : PositiveSpan) : violations A m Z ⊆ (gapEvent A m)ᶜ :=
  fun x hx hg => (not_lt_of_ge ((step_iff (Excitation.unique h A ha x) hm).mp hg Z)) hx

/-- Compress all violations on a compact set into one finite preparation.
The compact set need not be the support of a decomposition. -/
theorem compact_test (h : Rich S) (ha : A.IsCanonical (centredOf S))
    (hm : 0 < m) {K : Set A.space} (hk : IsCompact K) (hn : K.Nonempty)
    (hb : K ⊆ (gapEvent A m)ᶜ) :
    ∃ Z, K ⊆ violations A m Z := by
  classical
  have hs := Excitation.unique h A ha
  have : CompactSpace K := isCompact_iff_compactSpace.mp hk
  have : Nonempty K := hn.to_subtype
  let r := Real.exp (-m)^2
  let a (Z : PositiveSpan) (x : K) := obs (A.comp x.val) Z
  have bad (x : K) : ∃ Z, r * a Z x 0 < a Z x 1 := by
    by_contra! hall
    exact hb x.property ((step_iff (hs x.val) hm).mpr (fun Z => sub_nonpos.mpr (hall Z)))
  have nn (Z x k) : 0 ≤ a Z x k := by
    obtain ⟨_,hr,_⟩ := hs x.val
    unfold a
    rw [readout hr,orbit]
    exact sq_nonneg _
  obtain ⟨s,k,hk'⟩ := amplify (r := r) (by unfold r; positivity) a
    (fun Z i => (average ha Z i).1.comp continuous_subtype_val) nn
    (fun Z x => obs_curved (hs x.val) Z r) bad
  let f (x : A.space) := ∑ Z ∈ s, defect (A.comp x) r Z k
  have hf : Continuous f := continuous_finsetSum _ fun Z _ => continuous_defect ha r Z k
  obtain ⟨x,hx,hmin⟩ := hk.exists_isMinOn hn hf.continuousOn
  have he : 0 < f x / 2 := half_pos (hk' ⟨x,hx⟩)
  obtain ⟨_,_,hc⟩ := h.2.2
  obtain ⟨_,_,_,_,_,hp⟩ := hc 1 ⟨zero_lt_one,le_rfl⟩
  obtain ⟨Y,hY⟩ := combine hs (fun ξ => (hp A ha ξ).clustering) r k s _ he
  obtain ⟨Z,hZ⟩ := age r k Y
  refine ⟨Z,fun y hy => ?_⟩
  change 0 < defect (A.comp y) r Z 0
  rw [hZ _ (hs y)]
  have h₁ : f x ≤ f y := hmin hy
  have h₂ : f y < defect (A.comp y) r Y k + f x / 2 := hY y
  linarith only [h₁,h₂,he]

/-- One Z need only approach the weight from below. -/
theorem weight (h : Rich S) (ha : A.IsCanonical (centredOf S)) (hm : 0 < m)
    {b : ℝ} : A.law.real (gapEvent A m)ᶜ ≤ b ↔
      ∀ Z, A.law.real (violations A m Z) ≤ b := by
  have := ha.compact
  have := ha.metrizable
  have := ha.isProb
  constructor
  · exact fun hb Z => (measureReal_mono (violations_subset h ha hm Z)).trans hb
  intro hall
  have hn : 0 ≤ b := measureReal_nonneg.trans (hall 0)
  have he : A.law (gapEvent A m)ᶜ ≤ ENNReal.ofReal b := by
    rw [(gap_closed h ha hm).isOpen_compl.measure_eq_iSup_isCompact A.law]
    refine iSup_le fun K => iSup_le fun hK => iSup_le fun hk => ?_
    rcases K.eq_empty_or_nonempty with hh | hh
    · simp [hh]
    obtain ⟨Z,hZ⟩ := compact_test h ha hm hk hh hK
    have hl : A.law.real K ≤ b := (measureReal_mono hZ).trans (hall Z)
    exact (ENNReal.toReal_le_toReal (measure_ne_top A.law K) ENNReal.ofReal_ne_top).mp
      (by rw [ENNReal.toReal_ofReal hn]; exact hl)
  exact (ENNReal.toReal_mono ENNReal.ofReal_ne_top he).trans_eq (ENNReal.toReal_ofReal hn)

#print axioms weight
#print axioms gap_closed
#print axioms violations_subset
#print axioms compact_test
end
end Phase
