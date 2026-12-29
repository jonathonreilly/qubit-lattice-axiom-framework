import Band

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Phase
noncomputable section

variable {L M : ℕ} {g₀ : ℝ} {K v : ℕ → ℕ+} {ν : CutoffStates L K}
    {S : CumulantFamily} {X₂ : TestSpaces.SepTupleOfCard 2} {X₄ : TestSpaces.SepTupleOfCard 4}
    {A : DecompositionData} {s η : ℝ}

def scaleValue (L M : ℕ) (g₀ : ℝ) (K v : ℕ → ℕ+) (Z : PositiveSpan) (j : ℕ) :=
  (torus L M g₀ K v j (pair Z 0 - pair Z 1)).re + 2

/-- Tests are restricted using only finite-torus numbers. The
placement, test, age and tolerance precede the quantifier on j. -/
def FiniteBand (L M : ℕ) (g₀ : ℝ) (K v : ℕ → ℕ+) (P : Placement) (s η : ℝ) : Prop :=
  ∀ Z k, ∀ ε : ℝ, 0 < ε → ∃ᶠ j in atTop,
    1/2 < s * scaleValue L M g₀ K v Z j → s * scaleValue L M g₀ K v Z j < 2 →
    2+η-ε ≤ scaleValue L M g₀ K v Z j * reading L M g₀ K v P Z k j

theorem finite_band (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄)
    (h : Rich S) (ha : A.IsCanonical (centredOf S)) (P : Placement)
    (hf : FiniteBand L M g₀ K v P s η) : Band (centredOf S) s η := by
  intro Z
  let Q := firstCost (centredOf S) Z + 2
  change 1/2 < s*Q → s*Q < 2 → 2+η ≤ Q * loss (centredOf S) Z
  intro hl hu
  have hp : 0 < Q := add_pos_of_nonneg_of_pos (first_nonneg h ha Z) (by norm_num)
  have ht : Tendsto (scaleValue L M g₀ K v Z) atTop (𝓝 Q) :=
    ((Complex.continuous_re.tendsto _).comp (torus_limit hw _)).add_const 2
  have hb := ((ht.const_mul s).eventually_const_lt hl).and ((ht.const_mul s).eventually_lt_const hu)
  apply (div_le_iff₀' hp).mp
  let α := 1 - 2 * obs (centredOf S) Z 1
  have he : loss (centredOf S) Z =
      α + ∫ x, ((A.comp x).spanExtension (stencil Z 0)).re^2 ∂A.law := by
    rw [loss,moment_eq ha]
    simp [α,train]
  rw [he,← sub_le_iff_le_add',← reflected_bounds h ha P]
  intro k
  rw [sub_le_iff_le_add',div_le_iff₀' hp]
  have hs (W : FormalSpan) :
      Tendsto (fun j => (torus L M g₀ K v j W).re) atTop
        (𝓝 ((centredOf S).spanExtension W).re) :=
    (Complex.continuous_re.tendsto _).comp (torus_limit hw _)
  have hr : Tendsto (reading L M g₀ K v P Z k) atTop
      (𝓝 (α + ((centredOf S).spanExtension (pair (place P (stencil Z 0)) k)).re)) :=
    (tendsto_const_nhds.sub ((hs (stencil Z 1)).const_mul (2:ℝ))).add
      (hs (pair (place P (stencil Z 0)) k))
  apply (limit_lower (ht.mul hr)).mp
  intro ε he'
  exact ((hf Z k ε he').and_eventually hb).mono fun j hj => hj.1 hj.2.1 hj.2.2

theorem finite_band_iff (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄)
    (h : Rich S) (ha : A.IsCanonical (centredOf S)) (P : Placement) :
    (∃ s η, 0 < s ∧ s < 1/2 ∧ 0 < η ∧ η ≤ 1 ∧ FiniteBand L M g₀ K v P s η) ↔
      ∃ m > 0, 0 < A.law.real (gapEvent A m) := by
  constructor
  · rintro ⟨s,η,hs,ht,he,hu,hb⟩
    exact (band_iff h ha).mp ⟨s,η,hs,ht,he,hu,finite_band hw h ha P hb⟩
  intro hh
  obtain ⟨b,hb,hf⟩ := (floor_iff h ha).mpr hh
  let a := min 1 b
  have ha' : 0 < a := lt_min one_pos hb
  have hu : a ≤ 1 := min_le_left _ _
  have hl : a ≤ b := min_le_right _ _
  refine ⟨a/8,1,by positivity,by linarith only [hu],one_pos,le_rfl,?_⟩
  intro Z k ε he
  apply (((common_iff hw h ha P).mpr hf) Z k (a/4) (by positivity)).mono
  intro j hj h₁ _
  have hp : 0 < scaleValue L M g₀ K v Z j := pos_of_mul_pos_right
    (lt_trans (by norm_num) h₁) (by positivity)
  have hh' : 3*a/4 ≤ reading L M g₀ K v P Z k j := by linarith only [hl,hj]
  linarith only [h₁,mul_le_mul_of_nonneg_left hh' hp.le,he]

#print axioms finite_band
#print axioms finite_band_iff
end
end Phase
