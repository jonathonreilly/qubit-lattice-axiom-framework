import Arrays

/-! A common threshold for every phase of the chosen decomposition. -/

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Momentum
noncomputable section

variable {S : CumulantFamily} {A : DecompositionData}

def Uniform (A : DecompositionData) : Prop :=
  ∃ (X : Upper) (δ K : ℝ), 0 < δ ∧ 0 < K ∧
    ∀ᶠ N in atTop, 0 < rate N ∧ ∀ ξ,
      ∃ hp : IsPosSemidef (reflectionForm (A.comp ξ)),
        HasReconstruction (A.comp ξ) hp ∧ Arrays (A.comp ξ) hp N X δ K

theorem uniform (hs : Rich S) (ha : A.IsCanonical (centredOf S)) : Uniform A := by
  have := ha.compact
  have := ha.isProb
  have ht : ∀ᵐ _ ∂A.law, True := Eventually.of_forall fun _ => trivial
  obtain ⟨ξ₀,_⟩ := ht.exists
  have : Nonempty A.space := ⟨ξ₀⟩
  obtain ⟨X,hX⟩ := common_entry hs
  obtain ⟨C,_,hh⟩ := hs.2.2
  obtain ⟨_,_,_,_,_,hc⟩ := hh 1 ⟨zero_lt_one,le_rfl⟩
  let d := fun ξ => correlation (A.comp ξ) X 0 0
  have hd : Continuous d := by
    unfold d correlation
    exact (ha.continuous_comp _).sub ((ha.continuous_comp _).mul (ha.continuous_comp _))
  have hp (ξ) : 0 < d ξ := by
    obtain ⟨hp,hr,_⟩ := (hc A ha ξ).reconstruction.conditions.2.2
    have hn : localState (A.comp ξ) hp X ≠ 0 :=
      fun he => hX A ha ξ hp hr ⟨_,sub_eq_zero.mp he⟩
    unfold d
    rw [origin hr]
    exact sq_pos_of_pos (norm_pos_iff.mpr hn)
  obtain ⟨j,_,hj⟩ := isCompact_univ.exists_isMinOn Set.univ_nonempty hd.continuousOn
  obtain ⟨l,_,hl⟩ := isCompact_univ.exists_isMaxOn Set.univ_nonempty hd.continuousOn
  let δ := d j / 4
  have hδ : 0 < δ := div_pos (hp _) (by norm_num)
  have hK : 0 < size C X (d l) :=
    add_pos_of_pos_of_nonneg (hp l) (mul_nonneg (envelope_pos C X (hp l).le) cost_nonneg)
  have h₁ : Tendsto (fun N : ℕ => envelope C X (d l) * ((N:ℝ)^2)⁻¹ * cost) atTop (𝓝 0) := by
    have hi : Tendsto (fun N : ℕ => (N:ℝ)⁻¹) atTop (𝓝 0) :=
      tendsto_inv_atTop_zero.comp tendsto_natCast_atTop_atTop
    simpa [inv_pow] using (((hi.pow 2).const_mul (envelope C X (d l))).mul_const cost)
  have h₂ : Tendsto (fun N : ℕ => 4 * (size C X (d l) / N)) atTop (𝓝 0) := by
    have ht' : Tendsto (fun N : ℕ => size C X (d l) / N) atTop (𝓝 0) :=
      tendsto_const_nhds.div_atTop tendsto_natCast_atTop_atTop
    simpa only [mul_zero] using ht'.const_mul 4
  refine ⟨X,δ/2,_,half_pos hδ,hK,?_⟩
  filter_upwards [eventually_gt_atTop 0,h₁.eventually_lt_const hδ,
    h₂.eventually_lt_const (half_pos hδ)] with N hn hN hN'
  refine ⟨positive_rate N,fun ξ => ?_⟩
  have hξ := hc A ha ξ
  obtain ⟨hp,hr,_⟩ := hξ.reconstruction.conditions.2.2
  have hm : 4 * δ ≤ d ξ := by
    unfold δ
    linarith only [show d j ≤ d ξ from hj (Set.mem_univ ξ)]
  exact ⟨hp,hr,phase_arrays (X := X) (D := d l) hr (cone hr (hξ.reconstruction.energyBound hp 0))
    hξ.clustering hδ hm (hl (Set.mem_univ ξ)) hn hN.le hN'.le⟩

def UniformResult (L M : ℕ) (g₀ : ℝ) : Prop :=
  ∃ K v ν S X₂ X₄, FixedObservableWitnesses L M g₀ K v ν S X₂ X₄ ∧ Rich S ∧
    (∃ A : DecompositionData, A.IsCanonical (centredOf S)) ∧
    ∀ A : DecompositionData, A.IsCanonical (centredOf S) → Uniform A

theorem su2_uniform : FixedObservableLimit UniformResult := by
  obtain ⟨L₀,h⟩ := Momentum.su2
  refine ⟨L₀,fun L hodd hL => ?_⟩
  obtain ⟨M,δ,hside,hδ,hall,hlim⟩ := h L hodd hL
  refine ⟨M,δ,hside,hδ,hall,fun g₀ hg => ?_⟩
  obtain ⟨K,v,ν,S,X₂,X₄,hw,hs,ha,_⟩ := hlim g₀ hg
  exact ⟨K,v,ν,S,X₂,X₄,hw,hs,ha,fun _ hA => uniform hs hA⟩

#print axioms uniform
#print axioms su2_uniform
end
end Momentum
