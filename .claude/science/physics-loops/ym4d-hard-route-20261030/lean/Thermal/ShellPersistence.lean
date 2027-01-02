import Thermal.ShellLimit
import Thermal.ShellLoss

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

def ShellPersistent (β t A : ℝ) (V N q d : ℕ) :=
  ∃ (b : ZMod V) (a : ℕ) (G : ℕ → C(ChannelSpace V,ℝ)), ShellRun β b a G ∧
    Real.exp (-t*N)^2 * shellSize β G 0 < shellSize β G N ∧
    q * shellCount β (q*t) G N < N ∧
    ∀ i, i < N → shellPaid β (q*t) G i = 0 → ShellLoss d A β (q*t) b a G i

def ShellPersistence (L M : ℕ) (g₀ : ℝ) (K : ℕ → ℕ+) (m : ℝ) :=
  ∀ q : ℕ, 0 < q → ∀ d : ℕ, ∀ᶠ j in atTop, ∀ N : ℕ, 0 < N → ∃ᶠ w in atTop,
    ShellPersistent (betaAt L M (K j) g₀) (m*mesh L K j) (mesh L K j)
      (volumeSide L (K j) w) N q d

theorem shell_persistence (hL : Conventions.IsAdmissibleBlockingFactor L) {X₂ X₄}
    (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄) {m : ℝ} (hm : 0 < m)
    (hn : ¬ (HasMassGap (centredOf S) m ∧ HasUniqueVacuum (centredOf S))) :
    ShellPersistence L M g₀ K m := by
  intro q hq d
  have hq' : 0 < (q:ℝ) := by exact_mod_cast hq
  filter_upwards [shell_escape hL hw.inputs hm hn,rotate_rate hL hw (mul_pos hq' hm) d]
    with j hj he
  intro N hN
  obtain ⟨p,hp,hc⟩ := he
  rw [mul_assoc (q:ℝ) m] at hc
  have grow := volumeSide_tendsto (L := L) (by have := hL.2; omega) (K j : ℕ)
  have ht := mul_pos hm (mesh_pos (by have := hL.2; omega : 0 < L) K j)
  refine ((hj N hN).and_eventually (grow (eventually_ge_atTop 2))).mono ?_
  rintro w ⟨hbad,hv⟩
  obtain ⟨b,a,G,h,hl,hs⟩ := shell_sparse hv ht hbad q
  exact ⟨b,a,G,h,hl,hs,fun i _ => shell_loss hv (hw.inputs.beta_pos j).le
    (mul_pos hq' ht) hp hc h i⟩

def ShellResult (L M : ℕ) (g₀ : ℝ) : Prop :=
  ∃ K v ν S X₂ X₄, FixedObservableWitnesses L M g₀ K v ν S X₂ X₄ ∧
    Excitation.Rich S ∧
    (∀ m, 0 < m → (∃ᶠ j in atTop, ShellPhysical L M g₀ K m j) →
      HasMassGap (centredOf S) m ∧ HasUniqueVacuum (centredOf S)) ∧
    (∀ m, 0 < m → ∀ d, ∀ᶠ j in atTop, ∀ V, 2 ≤ V →
      RotateContract d (betaAt L M (K j) g₀) V (mesh L K j) (m*mesh L K j)) ∧
    (∃ m, 0 < m ∧ ShellPersistence L M g₀ K m) ∧
    ∀ m, 0 < m → (HasMassGap (centredOf S) m ∧ HasUniqueVacuum (centredOf S)) ∨
      ShellPersistence L M g₀ K m

theorem su2_shell_result : FixedObservableLimit ShellResult := by
  obtain ⟨L₀,h⟩ := su2_rotate_result
  refine ⟨max L₀ 13,fun L hodd hL => ?_⟩
  obtain ⟨M,δ,hside,hδ,hall,hlim⟩ := h L hodd ((le_max_left ..).trans hL)
  have hadm : Conventions.IsAdmissibleBlockingFactor L := ⟨hodd,(le_max_right ..).trans hL⟩
  refine ⟨M,δ,hside,hδ,hall,fun g₀ hg₀ => ?_⟩
  obtain ⟨K,v,ν,S,X₂,X₄,hw,hr,_⟩ := hlim g₀ hg₀
  obtain ⟨D,hd,hbad⟩ := ceiling hr.2.1 (by norm_num : (0:ℝ) < 1)
  have hd' : 0 < (D:ℝ)*1 := by positivity
  exact ⟨K,v,ν,S,X₂,X₄,hw,hr,fun _ => shell_gap hadm hw.inputs,
    fun _ => rotate_contract hadm hw,⟨_,hd',shell_persistence hadm hw hd' fun h => hbad h.1⟩,
    fun _ hm => or_iff_not_imp_left.mpr (shell_persistence hadm hw hm)⟩

#print axioms shell_persistence
#print axioms su2_shell_result
end
end GapChain.Thermal
