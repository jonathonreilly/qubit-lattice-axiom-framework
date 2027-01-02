import Thermal.ShellPair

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

/- The volume and cutoff limits follow ChannelLimit, using the
block estimate shell_pair for the same window covariance. -/
theorem shell_slab {L : ℕ} (hL : Conventions.IsAdmissibleBlockingFactor L) (k : ℕ+)
    {β : ℝ} (hβ : 0 < β) {ν : Measure (GaugeField (PeriodicLattice.meshSize L ((k:ℕ) : ℤ)))}
    (hν : IsInfiniteVolumeLimit L k β ν) {r : ℝ} (hr : 0 < r) (ht : ShellAt L k β r)
    (Z : PositiveSpan) :
    ∃ C : ℝ, ∀ d : ℕ, latticeU ν Z ((d:ℝ) * PeriodicLattice.meshSize L ((k:ℕ) : ℤ)) ≤
      C*Real.exp (-r*d) := by
  obtain ⟨φ,hφ,hl⟩ := volumeU_tendsto hL hβ hν
  choose C hc using shell_pair hL k hβ hν hr ht
  let z := Z.val
  let w (X Y : SepTuple) := ‖z X‖ * ‖z Y‖
  refine ⟨∑ X ∈ z.support, ∑ Y ∈ z.support, w X Y * C X Y,fun d => ?_⟩
  let t := (d:ℝ) * PeriodicLattice.meshSize L ((k:ℕ) : ℤ)
  apply le_of_tendsto (hl Z t)
  have he : ∀ᶠ v : ℕ in atTop, ∀ X ∈ z.support, ∀ Y ∈ z.support,
      ‖windowCovariance ν (liftedWilsonMeasure L v k β) X Y t‖ ≤ C X Y * Real.exp (-r*d) :=
    (eventually_all_finset z.support).mpr fun X _ =>
      (eventually_all_finset z.support).mpr fun Y _ => hc X Y d
  filter_upwards [hφ.tendsto_atTop he, hφ.tendsto_atTop (eventually_ge_atTop 1)] with i hi hv
  have heq : volumeU ν (liftedWilsonMeasure L (φ i) k β) Z t =
      (∑ X ∈ z.support, ∑ Y ∈ z.support, conj (z X) * z Y *
        windowCovariance ν (liftedWilsonMeasure L (φ i) k β) X Y t).re :=
    volumeU_connected_sum hL k ⟨φ i,hv⟩ hβ hν Z d
  rw [heq]
  simp only [Complex.re_sum,Finset.sum_mul]
  refine Finset.sum_le_sum fun X hX => Finset.sum_le_sum fun Y hY => ?_
  apply (Complex.re_le_norm _).trans
  rw [norm_mul,norm_mul,RingHomIsometric.norm_map,mul_assoc (w X Y)]
  exact mul_le_mul_of_nonneg_left (hi X hX Y hY) (by positivity)

variable {L M : ℕ} {g₀ : ℝ} {K v : ℕ → ℕ+} {ν : CutoffStates L K} {S : CumulantFamily}

def ShellPhysical (L M : ℕ) (g₀ : ℝ) (K : ℕ → ℕ+) (m : ℝ) (j : ℕ) :=
  ShellAt L (K j) (betaAt L M (K j) g₀) (m*mesh L K j)

theorem shell_gap (hL : Conventions.IsAdmissibleBlockingFactor L)
    (h : Inputs L M g₀ K ν S) {m : ℝ} (hm : 0 < m)
    (hp : ∃ᶠ j in atTop, ShellPhysical L M g₀ K m j) :
    HasMassGap (centredOf S) m ∧ HasUniqueVacuum (centredOf S) := by
  suffices hg : HasMassGap (centredOf S) m from ⟨hg,hg.uniqueVacuum hm⟩
  apply Stage2.massGap_of_expClusters hL h hm
  intro Z
  refine hp.mono ?_
  intro j hj
  have ha := mesh_pos (by have := hL.2; omega : 0 < L) K j
  obtain ⟨C,hC⟩ := shell_slab hL (K j) (h.beta_pos j) (h.isLimit j) (mul_pos hm ha) hj Z
  refine ⟨C,fun n => ?_⟩
  have he := hC (2*n+1)
  push_cast at he
  dsimp only
  rw [show -(m*mesh L K j)*(2*(n:ℝ)+1) = -m*((2*n+1)*mesh L K j) by ring] at he
  exact he


theorem shell_escape (hL : Conventions.IsAdmissibleBlockingFactor L)
    (h : Inputs L M g₀ K ν S) {m : ℝ} (hm : 0 < m)
    (hn : ¬ (HasMassGap (centredOf S) m ∧ HasUniqueVacuum (centredOf S))) :
    ∀ᶠ j in atTop, ∀ N : ℕ, 0 < N → ∃ᶠ w in atTop,
      ¬ ShellBlock (betaAt L M (K j) g₀) (volumeSide L (K j) w) N (m*mesh L K j) := by
  have hb : ¬∃ᶠ j in atTop, ShellPhysical L M g₀ K m j :=
    fun hp => hn (shell_gap hL h hm hp)
  filter_upwards [not_frequently.mp hb] with j hj N hN
  intro hw
  exact hj ⟨N,hN,hw.mono fun _ he => of_not_not he⟩

#print axioms shell_slab
#print axioms shell_gap
#print axioms shell_escape
end
end GapChain.Thermal
