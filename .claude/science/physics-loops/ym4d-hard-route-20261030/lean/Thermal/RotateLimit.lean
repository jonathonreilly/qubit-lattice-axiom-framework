import Thermal.RotateMargin

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 800000
open Stage3 YangMills YangMills.Construction TransferOperators
open Filter Stage3b ShortSteps Wilson.Assembly
open scoped BigOperators Topology InnerProductSpace ComplexConjugate
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction LimitTheorem
open InfiniteLattice
variable {L M : ℕ} {g₀ : ℝ} {K v : ℕ → ℕ+} {ν : CutoffStates L K} {S : CumulantFamily}

def RotateSlowAt (L M : ℕ) (g₀ : ℝ) (K : ℕ → ℕ+) (m : ℝ) (d : ℕ) (R : ℝ) (j : ℕ) :=
  ∃ᶠ w in atTop, RotateSlow d (mesh L K j) R (betaAt L M (K j) g₀)
    (volumeSide L (K j) w) (m*mesh L K j)

def RotateObstruction (L M : ℕ) (g₀ : ℝ) (K : ℕ → ℕ+) (m : ℝ) :=
  ∀ (d : ℕ) (R : ℝ), 0 < R → ∀ᶠ j in atTop, RotateSlowAt L M g₀ K m d R j

theorem rotate_limit (hL : Conventions.IsAdmissibleBlockingFactor L) {X₂ X₄}
    (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄) {m : ℝ} (hm : 0 < m)
    (hn : ¬ (HasMassGap (centredOf S) m ∧ HasUniqueVacuum (centredOf S))) :
    RotateObstruction L M g₀ K m := by
  have h : ¬∃ᶠ j in atTop, ChannelPhysical L M g₀ K m j :=
    fun h => hn (channel_gap hL hw.inputs hm h)
  intro d R hR
  filter_upwards [not_frequently.mp h,rotate_margin hL hw hm d hR] with j hj he
  have grow := volumeSide_tendsto (L := L) (by have := hL.2; omega) (K j : ℕ)
  have ht := mul_pos hm (mesh_pos (by have := hL.2; omega : 0 < L) K j)
  intro hbad
  apply hj
  filter_upwards [hbad,grow (eventually_ge_atTop 2)] with w hw' hv
  exact channel_step_rate hv ht (of_not_not fun hs => hw' (he _ hv hs))

theorem rotate_ceiling (hL : Conventions.IsAdmissibleBlockingFactor L) {X₂ X₄}
    (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄) (hr : Excitation.Rich S) :
    ∃ m : ℝ, 0 < m ∧ RotateObstruction L M g₀ K m := by
  obtain ⟨D,hd,hbad⟩ := ceiling hr.2.1 (by norm_num : (0:ℝ) < 1)
  have hd' : 0 < (D:ℝ)*1 := by positivity
  exact ⟨_,hd',rotate_limit hL hw hd' fun hg => hbad hg.1⟩

def RotateResult (L M : ℕ) (g₀ : ℝ) : Prop :=
  ∃ K v ν S X₂ X₄, FixedObservableWitnesses L M g₀ K v ν S X₂ X₄ ∧
    Excitation.Rich S ∧ (∃ m, 0 < m ∧ RotateObstruction L M g₀ K m) ∧
    ∀ m, 0 < m → (HasMassGap (centredOf S) m ∧ HasUniqueVacuum (centredOf S)) ∨
      RotateObstruction L M g₀ K m

theorem su2_rotate_result : FixedObservableLimit RotateResult := by
  obtain ⟨L₀,h⟩ := su2_channel_result
  refine ⟨max L₀ 13, fun L hodd hL => ?_⟩
  obtain ⟨M,δ,hside,hδ,hall,hlim⟩ := h L hodd ((le_max_left ..).trans hL)
  have hadm : Conventions.IsAdmissibleBlockingFactor L := ⟨hodd,(le_max_right ..).trans hL⟩
  refine ⟨M,δ,hside,hδ,hall,fun g₀ hg₀ => ?_⟩
  obtain ⟨K,v,ν,S,X₂,X₄,hw,hr,_⟩ := hlim g₀ hg₀
  exact ⟨K,v,ν,S,X₂,X₄,hw,hr,rotate_ceiling hadm hw hr,fun _ hm =>
    or_iff_not_imp_left.mpr (rotate_limit hadm hw hm)⟩

#print axioms rotate_limit
#print axioms rotate_ceiling
#print axioms su2_rotate_result
end
end GapChain.Thermal
