import Phases

/-! A second, local version of the rate test. Only lags 0, 2, 4, 6
appear, with a common constant and arbitrary positive-time tests. -/

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed

namespace Excitation
noncomputable section

def FourTimes (C : ℕ → PositiveSpan → ℕ → ℝ) (m : ℝ) : Prop :=
  ∀ Z, ∀ ε : ℝ, 0 < ε → ∃ᶠ j in atTop,
    diff (C j Z) 1 ≤ Real.exp (-m)^2 * diff (C j Z) 0 + ε

variable {σ : TupleFunctional} {A : DecompositionData} {m : ℝ}
    {L M : ℕ} {g₀ : ℝ} {K v : ℕ → ℕ+} {ν : CutoffStates L K}
    {S : CumulantFamily} {X₂ : TestSpaces.SepTupleOfCard 2} {X₄ : TestSpaces.SepTupleOfCard 4}

theorem step_iterate {hp : IsPosSemidef (reflectionForm σ)} (hr : HasReconstruction σ hp)
    {r : ℝ} (hr₀ : 0 ≤ r) (h : ∀ Z, obs σ Z 1 ≤ r * obs σ Z 0) (Z : PositiveSpan) (k : ℕ) :
    obs σ Z k ≤ r^k * obs σ Z 0 := by
  let T := timeShift σ hp
  have d : Dynamics T (vacuum σ hp) := dynamics hr
  have hd : DenseRange (posClass σ hp) :=
    ReflectionPositivity.ReconstructionComplements.dense_range_posClass
      hilbertSpace_basic_facts.2.2.2.2.2.1
  have hs (x : PhysicalSpace σ hp) : ‖T 1 (move T x)‖^2 ≤ r * ‖move T x‖^2 := by
    apply hd.induction_on (p := fun y => ‖T 1 (move T y)‖^2 ≤ r * ‖move T y‖^2) x
    · exact isClosed_le (by fun_prop) (by fun_prop)
    intro Y
    have hh := h Y
    rw [readout hr, readout hr, orbit, orbit, Nat.cast_zero, Nat.cast_one, d.zero] at hh
    exact hh
  induction k with
  | zero => simp
  | succ k ih =>
    rw [pow_succ',mul_assoc]
    apply le_trans _ (mul_le_mul_of_nonneg_left ih hr₀)
    have he (y) : T k (move T y) = move T (T k y) := by
      change T k (y - T (1+1) y) = T k y - T (1+1) (T k y)
      rw [map_sub, ← d.add, add_comm, d.add]
    rw [readout hr,readout hr,orbit,orbit,advance d,he]
    exact hs _

theorem four_iff (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄)
    {hp : IsPosSemidef (reflectionForm (centredOf S))} (hr : HasReconstruction (centredOf S) hp)
    (ha : A.IsCanonical (centredOf S)) (hs : ∀ ξ, HasUniqueVacuum (A.comp ξ)) (hm : 0 < m) :
    FourTimes (values L M g₀ K v) m ↔ ∀ ξ, HasMassGap (A.comp ξ) m := by
  constructor
  · intro hf
    have hh (Z) : obs (centredOf S) Z 1 ≤ Real.exp (-m)^2 * obs (centredOf S) Z 0 := by
      apply le_of_forall_pos_le_add
      intro ε hε
      exact le_of_tendsto_of_tendsto_of_frequently (readout_limit hw Z 1)
        (((readout_limit hw Z 0).const_mul _).add_const ε) (hf Z ε hε)
    apply (all_iff ha hs hm).mp
    exact fun Z => ⟨_,(Eventually.of_forall (step_iterate hr (sq_nonneg _) hh Z)).frequently⟩
  · intro gaps Z ε hε
    have := ha.compact
    have := ha.isProb
    have hi (i) : Integrable (fun ξ => obs (A.comp ξ) Z i) A.law :=
      (average ha Z i).1.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
    have hh : obs (centredOf S) Z 1 ≤ Real.exp (-m)^2 * obs (centredOf S) Z 0 := by
      rw [← (average ha Z 1).2,← (average ha Z 0).2,← integral_const_mul]
      exact integral_mono (hi 1) ((hi 0).const_mul _) fun ξ => by
        simpa only [pow_one] using exp_readout (gaps ξ) Z 1
    have lim := (readout_limit hw Z 1).sub ((readout_limit hw Z 0).const_mul (Real.exp (-m)^2))
    exact (lim.eventually_lt_const ((sub_nonpos.mpr hh).trans_lt hε)).frequently.mono
      fun _ h => (sub_lt_iff_lt_add'.mp h).le

#print axioms step_iterate
#print axioms four_iff
end
end Excitation
