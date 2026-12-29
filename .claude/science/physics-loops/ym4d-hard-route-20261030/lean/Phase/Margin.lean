import Choose
import Minimum

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Phase
noncomputable section

variable {S : CumulantFamily} {A : DecompositionData} {s b : ℝ}

def excess (σ : TupleFunctional) (s : ℝ) (Z : PositiveSpan) :=
  loss σ Z - (4*s - 4*s^2 - 2*s^2 * firstCost σ Z)

theorem excess_eq (ha : A.IsCanonical (centredOf S)) (s : ℝ) (Z : PositiveSpan) :
    ∫ x, surplus (A.comp x) s Z ∂A.law = excess (centredOf S) s Z := by
  have := ha.isProb
  have hi := integrable_re ha (pair Z 0 - pair Z 1)
  have hj : Integrable (fun x => 4*s - 4*s^2 - 2*s^2 * firstCost (A.comp x) Z) A.law :=
    (integrable_const _).sub (hi.const_mul _)
  obtain ⟨hk,hk'⟩ := loss_eq ha Z
  unfold surplus excess
  rw [integral_sub hk hj,hk']
  unfold firstCost
  rw [integral_sub (integrable_const _) (hi.const_mul _),
    integral_const_mul,average_re ha]
  simp

theorem strict_rate (h : Rich S) (ha : A.IsCanonical (centredOf S)) (x : A.space)
    (hs₀ : 0 < s) (hs₁ : s < 1/2) (hb : 0 < b) (hu : b ≤ 1)
    (hf : ∀ Z, b/2 ≤ surplus (A.comp x) s Z) :
    HasMassGap (A.comp x) (b*s^2/64) := by
  have he := improvement_avoids (Excitation.unique h A ha x) hs₀ hs₁ (half_pos hb)
    (by linarith only [hu]) hf
  rw [show b*s^2/64 = (b/2*s^2/8)/4 by ring]
  apply interior_gap h ha x (by linarith only [hs₁]) (by linarith only [hs₀])
    (by positivity) _ he
  rw [sub_sub_cancel]
  linarith only [sq_nonneg s,mul_le_mul_of_nonneg_right hu (sq_nonneg s)]

theorem compact_margin (h : Rich S) (ha : A.IsCanonical (centredOf S))
    (hs₀ : 0 < s) (hs₁ : s < 1/2) (hb : 0 < b) (hu : b ≤ 1)
    (hf : ∀ Z, b ≤ excess (centredOf S) s Z)
    {K : Set A.space} (hk : IsCompact K) (hh : K ⊆ (gapEvent A (b*s^2/64))ᶜ) :
    A.law.real K ≤ 1-b/2 := by
  have := ha.compact
  have := ha.isProb
  have := ha.metrizable
  let F (Z : PositiveSpan) x := surplus (A.comp x) s Z
  have hc (Z) : Continuous (F Z) := surplus_cont ha _ _
  have hn (Z x) : 0 ≤ F Z x := surplus_nonneg (Excitation.unique h A ha x) _ _
  have h₀ (x) : F 0 x ≤ 1 := by
    unfold F
    rw [surplus_zero (Excitation.unique h A ha x)]
    nlinarith only [mul_nonneg hs₀.le (show 0 ≤ 1-s by linarith only [hs₁])]
  let U (Z) := {x | F Z x < b/2}
  have hcov : K ⊆ ⋃ Z, U Z := by
    intro x hx
    apply Set.mem_iUnion.mpr
    by_contra! hall
    exact hh hx (strict_rate h ha x hs₀ hs₁ hb hu (fun Z => le_of_not_gt (hall Z)))
  obtain ⟨t,ht⟩ := hk.elim_finite_subcover U (fun Z => isOpen_lt (hc Z) continuous_const) hcov
  have hf' (Z) : b ≤ ∫ x, F Z x ∂A.law := (hf Z).trans_eq (excess_eq ha s Z).symm
  obtain ⟨f,hc',hu',ht',hb'⟩ := minimum_bound hc hn (select_min h ha s) hf' 0 h₀ t
  have hi := hc'.integrable_of_hasCompactSupport (μ := A.law) (HasCompactSupport.of_compactSpace _)
  have hj := (integrable_const (μ := A.law) (1:ℝ)).indicator hk.measurableSet
  have he : (∫ x, f x + K.indicator (fun _ => (1:ℝ)) x ∂A.law) ≤
      ∫ _ : A.space, 1 + b/2 ∂A.law := by
    apply integral_mono (hi.add hj) (integrable_const _)
    intro x
    by_cases hx : x ∈ K
    · obtain ⟨Z,hZ⟩ := Set.mem_iUnion.mp (ht hx)
      obtain ⟨hz,hx'⟩ := Set.mem_iUnion.mp hZ
      have hl : f x < b/2 := lt_of_le_of_lt (ht' Z hz x) hx'
      change f x + K.indicator (fun _ => (1:ℝ)) x ≤ _
      rw [Set.indicator_of_mem hx]
      linarith only [hl]
    change f x + K.indicator (fun _ => (1:ℝ)) x ≤ _
    rw [Set.indicator_of_notMem hx]
    linarith only [hu' x,hb]
  rw [integral_add hi hj,integral_indicator_const _ hk.measurableSet,smul_eq_mul,mul_one,
    show (∫ _ : A.space, 1+b/2 ∂A.law) = 1+b/2 by simp] at he
  linarith only [he,hb']

theorem strict_weight (h : Rich S) (ha : A.IsCanonical (centredOf S))
    (hs₀ : 0 < s) (hs₁ : s < 1/2) (hb : 0 < b) (hu : b ≤ 1)
    (hf : ∀ Z, b ≤ excess (centredOf S) s Z) :
    b/2 ≤ A.law.real (gapEvent A (b*s^2/64)) := by
  have := ha.compact
  have := ha.isProb
  have := ha.metrizable
  let G := gapEvent A (b*s^2/64)
  have hg : IsClosed G := gap_closed h ha (by positivity)
  have hn : 0 ≤ 1-b/2 := by linarith only [hu]
  have hle : A.law Gᶜ ≤ ENNReal.ofReal (1-b/2) := by
    rw [hg.isOpen_compl.measure_eq_iSup_isCompact A.law]
    refine iSup_le fun K => iSup_le fun hK => iSup_le fun hk => ?_
    exact (ENNReal.toReal_le_toReal (measure_ne_top A.law K) ENNReal.ofReal_ne_top).mp
      (by rw [ENNReal.toReal_ofReal hn]; exact compact_margin h ha hs₀ hs₁ hb hu hf hk hK)
  have hl : A.law.real Gᶜ ≤ 1-b/2 :=
    (ENNReal.toReal_mono ENNReal.ofReal_ne_top hle).trans_eq (ENNReal.toReal_ofReal hn)
  rw [measureReal_compl hg.measurableSet] at hl
  have he : A.law.real Set.univ = 1 := by simp
  change b/2 ≤ A.law.real G
  linarith only [he,hl]

#print axioms excess_eq
#print axioms strict_rate
#print axioms compact_margin
#print axioms strict_weight
end
end Phase
