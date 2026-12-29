import Translates

/-! A positive one-step rate for an infinite family on the actual
finite-torus trajectory and in every canonical component. -/

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed

namespace Excitation
noncomputable section

theorem uniform_margin {I : Type*} [TopologicalSpace I] [CompactSpace I] [Nonempty I]
    {f g : I → ℝ} (hf : Continuous f) (hg : Continuous g)
    (hp : ∀ i, 0 < g i) (h : ∀ i, g i < f i) :
    ∃ δ r : ℝ, 0 < δ ∧ 0 < r ∧ r < 1 ∧
      ∀ i, δ ≤ f i - δ ∧ g i + δ ≤ r * (f i - δ) := by
  obtain ⟨j,_,hj⟩ := isCompact_univ.exists_isMinOn Set.univ_nonempty (hf.sub hg).continuousOn
  let δ := (f j - g j)/4
  have hδ : 0 < δ := div_pos (sub_pos.mpr (h j)) (by norm_num)
  have hm (i) : δ ≤ f i - δ ∧ g i + δ < f i - δ := by
    have he : f j - g j ≤ f i - g i := hj (Set.mem_univ i)
    unfold δ
    constructor <;> linarith [hp i,h j]
  have hu (i) := hδ.trans_le (hm i).1
  let q := fun i => (g i + δ)/(f i - δ)
  have hq : Continuous q := (hg.add continuous_const).div
    (hf.sub continuous_const) (fun i => (hu i).ne')
  obtain ⟨k,_,hk⟩ := isCompact_univ.exists_isMaxOn Set.univ_nonempty hq.continuousOn
  exact ⟨δ,q k,hδ,div_pos (add_pos (hp k) hδ) (hu k),
    (div_lt_one (hu k)).mpr (hm k).2, fun i =>
      ⟨(hm i).1,(div_le_iff₀ (hu i)).mp (hk (Set.mem_univ i))⟩⟩

theorem choose_spacing (C : SystemsWithFiveBounds.LimitConstants) (X : Upper)
    {δ : ℝ} (hδ : 0 < δ) :
    ∃ D : ℝ, 0 < D ∧ radius C X ≤ D ∧ errorBound C X D ≤ δ := by
  have ht : Tendsto (errorBound C X) atTop (𝓝 0) := by
    have h : Tendsto (fun x : ℝ => x⁻¹) atTop (𝓝 0) := tendsto_inv_atTop_zero
    change Tendsto (fun D => 4 * amplitude C X * (D^2)⁻¹ * cost) atTop (𝓝 0)
    simpa [inv_pow] using (((h.pow 2).const_mul (4 * amplitude C X)).mul_const cost)
  exact ((eventually_gt_atTop 0).and ((eventually_ge_atTop (radius C X)).and
    ((ht.eventually_lt_const hδ).mono (fun _ h => h.le)))).exists

def BatchRate (σ : TupleFunctional) (X : Upper) (D δ r : ℝ) : Prop :=
  ∀ a, Spaced a D → ∀ s c,
    δ * energy s c ≤ obs σ (batch X a s c) 0 ∧
    obs σ (batch X a s c) 1 ≤ r * obs σ (batch X a s c) 0

variable {σ : TupleFunctional} {hp : IsPosSemidef (reflectionForm σ)}
    {A : DecompositionData} {S : CumulantFamily}

theorem phase_rate (hr : HasReconstruction σ hp) {C : SystemsWithFiveBounds.LimitConstants}
    (hc : SystemsWithFiveBounds.InverseSquareClustering C σ)
    (X : Upper) {D δ r : ℝ} (hD : 0 < D) (hR : radius C X ≤ D)
    (he : errorBound C X D ≤ δ) (hr' : 0 < r)
    (h : δ ≤ obs σ (posTupleVec X) 0 - δ ∧
      obs σ (posTupleVec X) 1 + δ ≤ r * (obs σ (posTupleVec X) 0 - δ)) :
    BatchRate σ X D δ r := by
  intro a ha s c
  have hu := batch_estimate hr hc X hD hR ha s c
  have hn : 0 ≤ energy s c := Finset.sum_nonneg (fun _ _ => sq_nonneg _)
  have he' := mul_le_mul_of_nonneg_right he hn
  have hlo : (obs σ (posTupleVec X) 0 - δ) * energy s c ≤ obs σ (batch X a s c) 0 := by
    rw [sub_mul]
    linarith only [he',(abs_le.mp (hu 0)).1]
  refine ⟨(mul_le_mul_of_nonneg_right h.1 hn).trans hlo,?_⟩
  apply le_trans _ (mul_le_mul_of_nonneg_left hlo hr'.le)
  rw [← mul_assoc]
  apply le_trans _ (mul_le_mul_of_nonneg_right h.2 hn)
  rw [add_mul]
  linarith only [he',(abs_le.mp (hu 1)).2]

theorem average_batch (ha : A.IsCanonical σ) {X : Upper} {D δ r : ℝ}
    (h : ∀ ξ, BatchRate (A.comp ξ) X D δ r) : BatchRate σ X D δ r := by
  have := ha.compact
  have := ha.isProb
  intro a hd s c
  let Z := batch X a s c
  have hi (k) : Integrable (fun ξ => obs (A.comp ξ) Z k) A.law :=
    (average ha Z k).1.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  change δ * energy s c ≤ obs σ Z 0 ∧ obs σ Z 1 ≤ r * obs σ Z 0
  rw [← (average ha Z 1).2,← (average ha Z 0).2,← integral_const_mul]
  constructor
  · have hb := integral_mono (integrable_const (μ := A.law) (δ * energy s c))
      (hi 0) (fun ξ => (h ξ a hd s c).1)
    simpa using hb
  · exact integral_mono (hi 1) ((hi 0).const_mul r) (fun ξ => (h ξ a hd s c).2)

theorem arrays (hs : Rich S) (ha : A.IsCanonical (centredOf S)) :
    ∃ (X : Upper) (D δ r : ℝ), 0 < D ∧ 0 < δ ∧ 0 < r ∧ r < 1 ∧
      (∀ ξ, BatchRate (A.comp ξ) X D δ r) ∧ BatchRate (centredOf S) X D δ r := by
  have := ha.compact
  have := ha.isProb
  have ht : ∀ᵐ _ ∂A.law, True := Eventually.of_forall (fun _ => trivial)
  obtain ⟨ξ₀,_⟩ := ht.exists
  have : Nonempty A.space := ⟨ξ₀⟩
  obtain ⟨X,hX⟩ := common_entry hs
  obtain ⟨C,_,hh⟩ := hs.2.2
  obtain ⟨_,_,_,_,_,hc⟩ := hh 1 ⟨zero_lt_one,le_rfl⟩
  have hm (ξ) := motion (unique hs A ha ξ) (hX A ha ξ)
  obtain ⟨δ,r,hδ,hr,hr',hsplit⟩ := uniform_margin
    (average ha (posTupleVec X) 0).1 (average ha (posTupleVec X) 1).1
    (fun ξ => (hm ξ 1).1) (fun ξ => (hm ξ 0).2)
  obtain ⟨D,hD,hR,he⟩ := choose_spacing C X hδ
  have hall (ξ) : BatchRate (A.comp ξ) X D δ r := by
    have hξ := hc A ha ξ
    obtain ⟨_,hrec,_⟩ := hξ.reconstruction.conditions.2.2
    exact phase_rate hrec hξ.clustering X hD hR he hr (hsplit ξ)
  exact ⟨X,D,δ,r,hD,hδ,hr,hr',hall,average_batch ha hall⟩

def LineTests (L M : ℕ) (g₀ : ℝ) : Prop :=
  ∃ K v ν S X₂ X₄, FixedObservableWitnesses L M g₀ K v ν S X₂ X₄ ∧ Rich S ∧
    ∀ A : DecompositionData, A.IsCanonical (centredOf S) →
    ∃ (X : Upper) (D δ m : ℝ), 0 < D ∧ 0 < δ ∧ 0 < m ∧
      (∀ ξ, BatchRate (A.comp ξ) X D δ (Real.exp (-m)^2)) ∧
      BatchRate (centredOf S) X D δ (Real.exp (-m)^2) ∧
      ∀ a, Spaced a D → ∀ s c, ∀ ε : ℝ, 0 < ε →
        ∀ᶠ j in atTop,
          let p := diff (values L M g₀ K v j (batch X a s c))
          δ * energy s c ≤ p 0 + ε ∧ p 1 ≤ Real.exp (-m)^2 * p 0 + ε

theorem line_tests : FixedObservableLimit LineTests := by
  obtain ⟨L₀,h⟩ := Excitation.su2
  refine ⟨L₀,fun L hodd hL => ?_⟩
  obtain ⟨M,δ,hside,hδ,hall,hlim⟩ := h L hodd hL
  refine ⟨M,δ,hside,hδ,hall,fun g₀ hg => ?_⟩
  obtain ⟨K,v,ν,S,X₂,X₄,hw,hs,_⟩ := hlim g₀ hg
  refine ⟨K,v,ν,S,X₂,X₄,hw,hs,fun A ha => ?_⟩
  obtain ⟨X,D,b,r,hD,hb,hr,hr',hξ,hav⟩ := arrays hs ha
  let m := -(Real.log r)/2
  have hm : 0 < m := half_pos (neg_pos.mpr (Real.log_neg hr hr'))
  have he : Real.exp (-m)^2 = r := by
    rw [sq, ← Real.exp_add,show -m + -m = Real.log r by unfold m; ring,Real.exp_log hr]
  refine ⟨X,D,b,m,hD,hb,hm,?_,?_,?_⟩
  · rw [he]
    exact hξ
  · rw [he]
    exact hav
  intro a hsp s c ε hε
  let Z := batch X a s c
  have h₀ := readout_limit hw Z 0
  have h₁ := readout_limit hw Z 1
  have lo := (hav a hsp s c).1
  have up := (hav a hsp s c).2
  have hh : b * energy s c < obs (centredOf S) Z 0 + ε := lo.trans_lt (lt_add_of_pos_right _ hε)
  have lim := h₁.sub (h₀.const_mul r)
  filter_upwards [(h₀.add_const ε).eventually_const_lt hh,
    lim.eventually_lt_const ((sub_nonpos.mpr up).trans_lt hε)] with j hj hj'
  rw [he]
  exact ⟨hj.le,(sub_lt_iff_lt_add'.mp hj').le⟩

#print axioms uniform_margin
#print axioms choose_spacing
#print axioms phase_rate
#print axioms average_batch
#print axioms arrays
#print axioms line_tests
end
end Excitation
