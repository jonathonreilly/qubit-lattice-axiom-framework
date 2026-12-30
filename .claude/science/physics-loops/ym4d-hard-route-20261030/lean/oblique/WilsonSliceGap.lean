import WilsonSliceTails

/-!
Conditional continuum implication. In addition to the field and
charge hypotheses and matching, all three lattice estimates below
are hypotheses. They are not proved by the finite inequalities.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Filter Topology StressCharge
namespace ObliqueWilson.Time.Dyadic
open Fold Wave Wave.Band.Transverse Response
attribute [local instance] Response.countable Response.prob

variable {ι : Type*} (u : ι → Cutoff) (l : Filter ι) (w : ι → ℝ)

def relaxation (k : ℕ) :=
  ∃ᶠ i in l, ∃ h : room (u i) (k+1), (slide (u i) h).effective (u i).beta

variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
  (matchAxis : matched p G u l w)

include matchAxis

theorem improved_of_error {k : ℕ} (localSteps : relaxation u l k)
    (error : ∀ ε : ℝ, 0 < ε → ∀ᶠ i in l, ∀ h : room (u i) (k+1),
      w i ^ 2 * (slide (u i) h).far ct (u i).beta ≤ ε) :
    257 * Z p (k+1) ≤ Z p k := by
  by_contra! bad
  let ε := (257 * Z p (k+1) - Z p k) / 258
  have ep : 0 < ε := by unfold ε; linarith only [bad]
  have lim : Tendsto (fun i => 257 * (w i^2 * pair G (u i).beta (location (u i) (k+1))) -
      w i^2 * pair G (u i).beta (location (u i) k)) l (𝓝 (257 * Z p (k+1) - Z p k)) :=
    ((matchAxis (k+1)).const_mul 257).sub (matchAxis k)
  have e : 257*ε < 257 * Z p (k+1) - Z p k := by unfold ε; linarith only [bad]
  obtain ⟨i,⟨ok,h⟩,hi,smallError⟩ := (localSteps.and_eventually
    ((lim.eventually (lt_mem_nhds e)).and (error ε ep))).exists
  have d := (slide (u i) ok).signal _ h
  change 257 * (pair G (u i).beta (location (u i) (k+1)) -
    (slide (u i) ok).far ct (u i).beta) ≤ pair G (u i).beta (location (u i) k) at d
  linarith only [mul_le_mul_of_nonneg_left d (sq_nonneg (w i)),hi,smallError ok]

theorem improved {k : ℕ} (localSteps : relaxation u l k)
    (integrability : tails u l w k) (information : unmarked u l k) :
    257 * Z p (k+1) ≤ Z p k :=
  improved_of_error u l w p matchAxis localSteps
    (fun _ => negligible u l w k integrability information)

variable {A : Axis} {d : ℕ} (P : Rotation A d) (hd : 6 ≤ d)
  (curl : ∀ t, 0 < t → A.signal t = (p.u t).H)
include P hd curl

omit matchAxis in
theorem gap_of_improved (h : ∀ᶠ k : ℕ in atTop, 257 * Z p (k+1) ≤ Z p k) : Gap A := by
  apply Regular.threshold P hd p curl
  have fp := factor_pos 8
  filter_upwards [Angular.geometric _ h (div_pos (floor_pos P) fp)] with k hk
  exact (le_div_iff₀' fp).mp hk

theorem gap_of_sweeps
    (localSteps : ∀ᶠ k : ℕ in atTop, relaxation u l k)
    (integrability : ∀ᶠ k : ℕ in atTop, tails u l w k)
    (information : ∀ᶠ k : ℕ in atTop, unmarked u l k) : Gap A := by
  apply gap_of_improved p P hd curl
  filter_upwards [localSteps,integrability,information] with k hk a b
  exact improved u l w p matchAxis hk a b

theorem obstruction_to_sweeps (low : ¬Gap A)
    (integrability : ∀ᶠ k : ℕ in atTop, tails u l w k)
    (information : ∀ᶠ k : ℕ in atTop, unmarked u l k) :
    ∃ᶠ k : ℕ in atTop, ∀ᶠ i in l, ∀ h : room (u i) (k+1),
      ∀ (j : ℕ → (slide (u i) h).Sweep) (n : ℕ),
        257 * (slide (u i) h).saved (u i).beta j n <
          256 * pair G (u i).beta (location (u i) k) := by
  by_contra! bad
  apply low
  apply gap_of_sweeps u l w p matchAxis P hd curl _ integrability information
  exact bad

#print axioms improved_of_error
#print axioms improved
#print axioms gap_of_improved
#print axioms gap_of_sweeps
#print axioms obstruction_to_sweeps
end ObliqueWilson.Time.Dyadic
