import Transfer
import GapChain.Stage2

/-!
The fixed-observable SU(2) limit and reconstruction are due to
Ethan Sussman and Levent Alpoge, with Claude and Codex credited on their
release. The witness extraction and reconstruction here use the local
GapChain stages. The positive measurement hypothesis below remains open.
-/

open scoped InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer

namespace TorusRedraw.Fixed

variable {σ : TupleFunctional} {hp : IsPosSemidef (reflectionForm σ)}

theorem dynamics (hr : HasReconstruction σ hp) :
    Dynamics (timeShift σ hp) (vacuum σ hp) := by
  have sg := hr.2.1.2.2.2.1
  refine ⟨fun v => ?_, fun t s v => ?_, fun t => ?_, fun t v => ?_, ?_, hr.1.2.1⟩
  · rw [sg.map_zero, one_apply_eq_self]
  · rw [sg.map_add]
    rfl
  · exact ContinuousLinearMap.isSelfAdjoint_iff_isSymmetric.mp (hr.2.1.2.2.2.2.1 t).1
  · have hc := (hr.2.1.2.2.2.2.1 t).2.1
    first
    | exact hc v
    | exact ((timeShift σ hp t).le_opNorm v).trans (mul_le_of_le_one_left (norm_nonneg _) hc)
  · exact ReflectionPositivity.ShiftSpectralMeasure.timeShift_vacuum σ hp hr.2.1.2.1

def Criterion (σ : TupleFunctional) (hp : IsPosSemidef (reflectionForm σ)) : Prop :=
  let T := timeShift σ hp
  let Ω := vacuum σ hp
  let A : PositiveSpan → PhysicalSpace σ hp := posClass σ hp
  ∀ R : PositiveSpan → ℕ → ℝ, Measurements T Ω A R →
    (∀ m : ℝ, 0 < m → Paid T Ω A R m → HasMassGap σ m ∧ HasUniqueVacuum σ) ∧
    (∀ m : ℝ, 0 < m → HasMassGap σ m → ∀ i k,
      (1 - Real.exp (-m)^2)^3 * ‖atAge T Ω A i k‖^2 ≤ R i k)

theorem criterion (hr : HasReconstruction σ hp) : Criterion σ hp := by
  have dense : DenseRange (posClass σ hp) :=
    ReflectionPositivity.ReconstructionComplements.dense_range_posClass
      hilbertSpace_basic_facts.2.2.2.2.2.1
  intro R readings
  constructor
  · intro m hm h
    have gap : HasMassGap σ m := ⟨hp,hr, fromMeasurements (dynamics hr) dense readings hm h⟩
    exact ⟨gap,gap.uniqueVacuum hm⟩
  · rintro m hm ⟨_,_,gap⟩
    exact necessary (dynamics hr) readings hm gap

open Filter MeasureTheory
open scoped Topology
open GapChain.Stage2 PeriodicLattice

-- Linear extension of the actual finite-torus moments from the export.
noncomputable def torus (L M : ℕ) (g₀ : ℝ) (K v : ℕ → ℕ+) (j : ℕ) :
    FormalSpan →ₗ[ℂ] ℂ :=
  linearExtend fun X => su2_centeredMoment L (v j) (K j) (betaAt L M (K j) g₀)
    (TupleLists.ofList X).2

noncomputable def values (L M : ℕ) (g₀ : ℝ) (K v : ℕ → ℕ+)
    (j : ℕ) (Z : PositiveSpan) (k : ℕ) : ℝ :=
  connectedValue (torus L M g₀ K v j) Z ((k:ℝ)+k)

variable {L M : ℕ} {g₀ : ℝ} {K v : ℕ → ℕ+}
  {ν : CutoffStates L K} {S : CumulantFamily} {X₂ : TestSpaces.SepTupleOfCard 2}
  {X₄ : TestSpaces.SepTupleOfCard 4}

theorem torus_limit (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄)
    (W : FormalSpan) : Tendsto (fun j => torus L M g₀ K v j W) atTop
      (𝓝 ((centredOf S).spanExtension W)) := by
  obtain ⟨_, _, _, _, _, _, _, hmom, _⟩ := hw
  simpa only [torus, TupleFunctional.spanExtension, linearExtend, Finsupp.linearCombination_apply,
    Finsupp.sum, smul_eq_mul, centredOf, TupleLists.ofList, betaAt] using
      (tendsto_finsetSum W.support fun X _ =>
        (hmom _ (TupleLists.ofList X).2).2.const_mul (W X))

theorem values_limit (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄)
    {h : IsPosSemidef (reflectionForm (centredOf S))} (hr : HasReconstruction (centredOf S) h)
    (Z : PositiveSpan) (k : ℕ) :
    Tendsto (fun j => values L M g₀ K v j Z k) atTop
      (𝓝 (‖atAge (timeShift (centredOf S) h) (vacuum (centredOf S) h)
        (posClass (centredOf S) h) Z k‖^2)) := by
  have eq := osCovariance_posClass hr Z (t := (k:ℝ)+k) (by positivity)
  unfold osCovariance at eq
  rw [show ((k:ℝ)+k).toNNReal = (k:ℝ≥0)+k by
    ext; rw [Real.coe_toNNReal _ (by positivity), NNReal.coe_add, NNReal.coe_natCast]] at eq
  unfold atAge
  rw [centered_norm (dynamics hr), eq]
  unfold values connectedValue
  exact ((Complex.continuous_re.tendsto _).comp (torus_limit hw _)).sub
    ((torus_limit hw Z.val).norm.pow 2)

theorem finite_iff (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄)
    {h : IsPosSemidef (reflectionForm (centredOf S))} (hr : HasReconstruction (centredOf S) h)
    (m : ℝ) (hm : 0 < m) :
    HasMassGap (centredOf S) m ↔ TwoValues (values L M g₀ K v) m := by
  have dense : DenseRange (posClass (centredOf S) h) :=
    ReflectionPositivity.ReconstructionComplements.dense_range_posClass
      hilbertSpace_basic_facts.2.2.2.2.2.1
  have eq := finiteCriterion (dynamics hr) dense (values_limit hw hr) hm
  constructor
  · rintro ⟨_,_,gap⟩
    exact eq.mp gap
  · intro test
    exact ⟨h,hr,eq.mpr test⟩

def WithCriterion (L M : ℕ) (g₀ : ℝ) : Prop :=
  ∃ K v ν S X₂ X₄, FixedObservableWitnesses L M g₀ K v ν S X₂ X₄ ∧
    (∀ m : ℝ, 0 < m → (HasMassGap (centredOf S) m ↔ TwoValues (values L M g₀ K v) m)) ∧
    ∃ hσ : IsPosSemidef (reflectionForm (centredOf S)),
      HasReconstruction (centredOf S) hσ ∧ Criterion (centredOf S) hσ

theorem su2 : FixedObservableLimit WithCriterion := by
  obtain ⟨L₀, h⟩ := su2_fixed_observable_continuum_limit
  refine ⟨max L₀ 13, fun L hodd hL => ?_⟩
  obtain ⟨M, δ, hside, hδ, hall, hlim⟩ := h L hodd ((le_max_left ..).trans hL)
  have hadm : Conventions.IsAdmissibleBlockingFactor L := ⟨hodd, (le_max_right ..).trans hL⟩
  refine ⟨M, δ, hside, hδ, hall, fun g₀ hg₀ => ?_⟩
  obtain ⟨K, v, ν, S, X₂, X₄, hw⟩ := (fixedObservableContinuum_iff L M g₀).mp (hlim g₀ hg₀)
  obtain ⟨hp,hr⟩ := GapChain.Stage2.reconstruction hadm hw.inputs
  exact ⟨K,v,ν,S,X₂,X₄,hw,finite_iff hw hr,hp,hr,criterion hr⟩

#print axioms criterion
#print axioms finite_iff
#print axioms su2
end TorusRedraw.Fixed
