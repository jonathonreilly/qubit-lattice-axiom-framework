import Rescale

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Phase
noncomputable section

def AtCost (σ : TupleFunctional) (B δ : ℝ) : Prop :=
  ∀ Z, firstCost σ Z = B → 2/(B+2) + δ ≤ loss σ Z

variable {S : CumulantFamily} {A : DecompositionData} {B δ s : ℝ}

theorem fixed_excess (h : Rich S) (ha : A.IsCanonical (centredOf S))
    (hb : 0 < B) (hs : s*(B+2) = 1) (hs₀ : 0 < s)
    (hf : AtCost (centredOf S) B δ) (Z : PositiveSpan) :
    min (s*(1-2*s)^2/2) (δ/(16+2*B)) ≤ excess (centredOf S) s Z := by
  let Q := firstCost (centredOf S) Z
  let H := excess (centredOf S) s Z
  have hq : 0 ≤ Q := first_nonneg h ha Z
  have hc : 2*(1-s*(Q+2))^2 ≤ (Q+2)*H := by
    unfold H excess Q
    linarith only [baseline h ha Z]
  have hn : 0 ≤ H := nonneg_of_mul_nonneg_right ((by positivity : 0 ≤ 2*(1-s*(Q+2))^2).trans hc)
    (by positivity : 0 < Q+2)
  rcases le_or_gt Q (B/2) with hl | hl
  · exact (min_le_left _ _).trans (small_cost hb hl rfl hs hs₀ hn hc)
  have hp : 0 < Q := (half_pos hb).trans hl
  let t := Real.sqrt (B/Q)
  have ht : t^2 * Q = B := by
    rw [show t^2 = _ from Real.sq_sqrt (div_pos hb hp).le,div_mul_cancel₀ _ hp.ne']
  have ht' : t^2 ≤ 2 := le_of_mul_le_mul_right (by linarith only [ht,hl]) hp
  have he := normalization_error hb rfl hs hn hc ht ht'
  have hw : firstCost (centredOf S) ((t:ℂ) • Z) = B := (first_dilation h ha Z t).trans ht
  have hy := hf _ hw
  have ht₀ : 2/(B+2) = 2*s := (div_eq_iff (by positivity : (B+2) ≠ 0)).mpr
    (by linarith only [hs])
  have hm := mixed_dilation h ha Z s ht'
  rw [excess,hw] at hm
  apply (min_le_right _ _).trans
  apply (div_le_iff₀ (by positivity : 0 < 16+2*B)).mpr
  change δ ≤ H * _
  change loss (centredOf S) ((t:ℂ) • Z) - _ ≤ 8*H + _ at hm
  linarith only [hm,hy,ht₀,he,congrArg (fun a : ℝ => s*a) hs]

def lowerMargin (B δ : ℝ) :=
  let t := 1/(B+2)
  min 1 (min (t*(1-2*t)^2/2) (δ/(16+2*B)))

def guaranteedRate (B δ : ℝ) := lowerMargin B δ * (1/(B+2))^2/64

theorem fixed_weight (h : Rich S) (ha : A.IsCanonical (centredOf S))
    (hb : 0 < B) (hd : 0 < δ) (hf : AtCost (centredOf S) B δ) :
    0 < guaranteedRate B δ ∧ 0 < lowerMargin B δ / 2 ∧
    lowerMargin B δ / 2 ≤ A.law.real (gapEvent A (guaranteedRate B δ)) := by
  let t := 1/(B+2)
  have ht : 0 < t := by unfold t; positivity
  have hu : t < 1/2 := one_div_lt_one_div_of_lt (by norm_num) (by linarith only [hb])
  have hv : t*(B+2) = 1 := div_mul_cancel₀ _ (by positivity)
  have hx : 0 < 1-2*t := by linarith only [hu]
  have hp : 0 < lowerMargin B δ :=
    lt_min one_pos (lt_min (show 0 < t*(1-2*t)^2/2 by positivity) (by positivity))
  exact ⟨by unfold guaranteedRate; positivity,half_pos hp,
    strict_weight h ha ht hu hp (min_le_left _ _)
      (fun Z => (min_le_right _ _).trans (fixed_excess h ha hb hv ht hf Z))⟩

/-- A strict improvement at just one positive value of the first difference. -/
theorem fixed_iff (h : Rich S) (ha : A.IsCanonical (centredOf S)) :
    (∃ B > 0, ∃ δ > 0, AtCost (centredOf S) B δ) ↔
      ∃ m > 0, 0 < A.law.real (gapEvent A m) := by
  constructor
  · rintro ⟨B,hb,δ,hd,hf⟩
    obtain ⟨hm,hw,hp⟩ := fixed_weight h ha hb hd hf
    exact ⟨_,hm,hw.trans_le hp⟩
  intro hh
  obtain ⟨b,hb,hf⟩ := (floor_iff h ha).mpr hh
  refine ⟨4/b,by positivity,b/2,half_pos hb,fun Z _ => ?_⟩
  have hl : 2/(4/b+2) ≤ b/2 :=
    (div_le_iff₀ (by positivity)).mpr (by linarith only [div_mul_cancel₀ (4:ℝ) hb.ne',hb])
  linarith only [hf Z,hl]

#print axioms fixed_excess
#print axioms fixed_weight
#print axioms fixed_iff
end
end Phase
