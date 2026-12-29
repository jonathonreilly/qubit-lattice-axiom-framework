import Loss

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Phase
noncomputable section

def floorTest (σ : TupleFunctional) (b : ℝ) := ∀ Z, b ≤ loss σ Z

variable {S : CumulantFamily} {A : DecompositionData} {m b : ℝ}

theorem floor_weight (h : Rich S) (ha : A.IsCanonical (centredOf S)) (hm : 0 < m)
    (hb : floorTest (centredOf S) b) :
    b/2 - (1 - Real.exp (-m)^2) ≤ A.law.real (gapEvent A m) := by
  rw [← two_moments h ha hm]
  intro Z
  apply le_of_forall_pos_le_add
  intro ε he
  obtain ⟨W,hW⟩ := loss_upper h ha hm Z
    (lt_min (show (0:ℝ) < ε/5 by positivity) zero_lt_one) (min_le_right _ _)
  linarith only [hb W,hW,min_le_left (ε/5) 1,he]

theorem floor_mass (h : Rich S) (ha : A.IsCanonical (centredOf S))
    (hb : 0 < b) (ht : floorTest (centredOf S) b) :
    b/4 ≤ A.law.real (gapEvent A (b/8)) := by
  apply le_trans _ (floor_weight h ha (show 0 < b/8 by positivity) ht)
  rw [sq,← Real.exp_add]
  linarith only [Real.add_one_le_exp (-(b/8) + -(b/8))]

theorem floor_iff (h : Rich S) (ha : A.IsCanonical (centredOf S)) :
    (∃ b > 0, floorTest (centredOf S) b) ↔
      ∃ m > 0, 0 < A.law.real (gapEvent A m) := by
  constructor
  · rintro ⟨b,hb,ht⟩
    exact ⟨b/8,by positivity,lt_of_lt_of_le (by positivity) (floor_mass h ha hb ht)⟩
  · rintro ⟨m,hm,hp⟩
    have hr := Real.exp_lt_one_iff.mpr (neg_neg_of_pos hm)
    have hu := pow_lt_one₀ (Real.exp_pos _).le hr (by decide : 2 ≠ 0)
    have hv := pow_lt_one₀ (sq_nonneg _) hu (by decide : 2 ≠ 0)
    exact ⟨_,mul_pos (sub_pos.mpr hv) hp,loss_lower h ha hm⟩

/-- A finite torus measurement without a trial mass parameter. -/
def reading (L M : ℕ) (g₀ : ℝ) (K v : ℕ → ℕ+) (P : Placement)
    (Z : PositiveSpan) (k j : ℕ) : ℝ :=
  1 - 2 * (torus L M g₀ K v j (stencil Z 1)).re +
    (torus L M g₀ K v j (pair (place P (stencil Z 0)) k)).re

def commonFloor (L M : ℕ) (g₀ : ℝ) (K v : ℕ → ℕ+) (P : Placement) (b : ℝ) : Prop :=
  ∀ Z k, ∀ ε : ℝ, 0 < ε → ∃ᶠ j in atTop, b - ε ≤ reading L M g₀ K v P Z k j

theorem common_iff {L M : ℕ} {g₀ : ℝ} {K v : ℕ → ℕ+} {ν : CutoffStates L K}
    {X₂ : TestSpaces.SepTupleOfCard 2} {X₄ : TestSpaces.SepTupleOfCard 4}
    (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄)
    (h : Rich S) (ha : A.IsCanonical (centredOf S)) (P : Placement) :
    commonFloor L M g₀ K v P b ↔ floorTest (centredOf S) b := by
  unfold commonFloor floorTest
  refine forall_congr' fun Z => ?_
  let α := 1 - 2 * obs (centredOf S) Z 1
  have he : loss (centredOf S) Z =
      α + ∫ x, ((A.comp x).spanExtension (stencil Z 0)).re^2 ∂A.law := by
    rw [loss,moment_eq ha]
    simp [α,train]
  rw [he,← sub_le_iff_le_add',← reflected_bounds h ha P]
  refine forall_congr' fun k => ?_
  rw [sub_le_iff_le_add']
  have ht (W : FormalSpan) :
      Tendsto (fun j => (torus L M g₀ K v j W).re) atTop
        (𝓝 ((centredOf S).spanExtension W).re) :=
    (Complex.continuous_re.tendsto _).comp (torus_limit hw _)
  exact limit_lower ((tendsto_const_nhds.sub ((ht (stencil Z 1)).const_mul (2:ℝ))).add
    (ht (pair (place P (stencil Z 0)) k)))

#print axioms floor_weight
#print axioms floor_mass
#print axioms floor_iff
#print axioms common_iff
end
end Phase
