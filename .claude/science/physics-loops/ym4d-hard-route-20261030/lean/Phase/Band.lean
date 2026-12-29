import Margin

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Phase
noncomputable section

variable {S : CumulantFamily} {A : DecompositionData} {s η : ℝ}

/-- A bound on a fixed open interval of first differences only. -/
def Band (σ : TupleFunctional) (s η : ℝ) :=
  ∀ Z, let P := firstCost σ Z + 2
       1/2 < s*P → s*P < 2 → 2+η ≤ P * loss σ Z

theorem first_nonneg (h : Rich S) (ha : A.IsCanonical (centredOf S)) (Z : PositiveSpan) :
    0 ≤ firstCost (centredOf S) Z := by
  unfold firstCost
  rw [← average_re ha]
  apply integral_nonneg
  intro x
  obtain ⟨_,hr,_⟩ := Excitation.unique h A ha x
  change 0 ≤ firstCost (A.comp x) Z
  rw [first_eq hr]
  exact sub_nonneg.mpr (pow_le_pow_left₀ (norm_nonneg _) ((dynamics hr).contraction _ _) 2)

theorem baseline (h : Rich S) (ha : A.IsCanonical (centredOf S)) (Z : PositiveSpan) :
    2 ≤ (firstCost (centredOf S) Z + 2) * loss (centredOf S) Z := by
  have hn := first_nonneg h ha Z
  exact (div_le_iff₀' (by positivity)).mp (bounded_floor h ha Z hn le_rfl)

theorem band_algebra {P L : ℝ} (hp : 0 < P) (he : 0 < η) (hu : η ≤ 1)
    (hl : 2 ≤ P * L) (hb : 1/2 < s*P → s*P < 2 → 2+η ≤ P*L) :
    s*η/2 ≤ L - (4*s - 2*s^2 * P) := by
  have hx : s*P*η/2 ≤ P*L - 2 + 2*(1-s*P)^2 := by
    rcases le_or_gt (s*P) (1/2) with h | h
    · linarith only [hl,mul_le_mul_of_nonneg_right h he.le,hu,h,sq_nonneg (1/2 - s*P)]
    rcases lt_or_ge (s*P) 2 with h' | h'
    · linarith only [hb h h',mul_le_mul_of_nonneg_right h'.le he.le,hu,sq_nonneg (1-s*P)]
    · linarith only [hl,h',sq_nonneg (s*P-2),
        mul_le_mul_of_nonneg_left hu (show 0 ≤ s*P by linarith only [h])]
  apply le_of_mul_le_mul_left _ hp
  linarith only [hx]

theorem band_weight (h : Rich S) (ha : A.IsCanonical (centredOf S))
    (hs : 0 < s) (ht : s < 1/2) (he : 0 < η) (hu : η ≤ 1) (hb : Band (centredOf S) s η) :
    s*η/4 ≤ A.law.real (gapEvent A (s^3*η/128)) := by
  have hf (Z) : s*η/2 ≤ excess (centredOf S) s Z := by
    have hn := first_nonneg h ha Z
    have hl := band_algebra (by positivity) he hu (baseline h ha Z) (hb Z)
    unfold excess
    linarith only [hl]
  have hle : s*η/2 ≤ 1 := by linarith only [ht,mul_le_mul_of_nonneg_left hu hs.le]
  have hm := strict_weight h ha hs ht (by positivity) hle hf
  rwa [show s*η/2/2 = s*η/4 by ring,show s*η/2*s^2/64 = s^3*η/128 by ring] at hm

theorem band_iff (h : Rich S) (ha : A.IsCanonical (centredOf S)) :
    (∃ s η, 0 < s ∧ s < 1/2 ∧ 0 < η ∧ η ≤ 1 ∧ Band (centredOf S) s η) ↔
      ∃ m > 0, 0 < A.law.real (gapEvent A m) := by
  constructor
  · rintro ⟨s,η,hs,ht,he,hu,hb⟩
    exact ⟨s^3*η/128,by positivity,lt_of_lt_of_le (by positivity) (band_weight h ha hs ht he hu hb)⟩
  intro hh
  obtain ⟨b,hb,hf⟩ := (floor_iff h ha).mpr hh
  let a := min 1 b
  have ha' : 0 < a := lt_min one_pos hb
  have hu : a ≤ 1 := min_le_left _ _
  refine ⟨a/8,1,by positivity,by linarith only [hu],one_pos,le_rfl,?_⟩
  intro Z
  let P := firstCost (centredOf S) Z + 2
  change 1/2 < a/8*P → a/8*P < 2 → 2+1 ≤ P * loss (centredOf S) Z
  intro hz _
  have hp : 0 ≤ P := add_nonneg (first_nonneg h ha Z) (by norm_num)
  have hl : a ≤ loss (centredOf S) Z := (min_le_right _ _).trans (hf Z)
  linarith only [hz,mul_le_mul_of_nonneg_left hl hp]

#print axioms first_nonneg
#print axioms baseline
#print axioms band_algebra
#print axioms band_weight
#print axioms band_iff
end
end Phase
