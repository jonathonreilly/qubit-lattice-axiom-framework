import ArmRecord

/-! Expose the constants in the continuum rotation comparison.
The band test is meaningful for every valid choice of constants. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
namespace Arm

open Smear Probe Probe.LocalTime StressCharge Filter Topology
open Probe.LocalTime.Recovery
namespace Distant.Single
open Real Polynomial
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)

open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures OneLoopNotation
open StressCharge.Wightman StressCharge.Wightman.Pulse StressCharge.Preparation

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  {hE : T.IsEnergyMomentumMeasure E} {net : VacuumNet T} {D : ℕ}
  (S : ShortDistance hE net D) (tr : S.Translations) (unique : T.UniqueVacuum) (b : Beyond T)
  {A B C K : ℝ} {P s : ℕ}

def Calibrated (P : ℕ) (B C : ℝ) : Prop :=
  ∃ (F : Corners E) (k : S.Averaged F) (Q : Thermal hE F)
    (J : Rotation (sampledAxis k tr Q unique b) P),
    J.B = B ∧ J.C = C ∧ ∀ t, 0 < t → t^2 * Q.Q t ≤ (p.u t).H

def comparison (P : ℕ) (K A : ℝ) :=
  max ((8*K*Pulse.cost P)^2 * Real.exp 1) (rotationCost P A)

theorem of_bounds {F : Corners E} (k : S.Averaged F) (Q : Thermal hE F)
    (pol : PolynomialBound F P) (hk : 0 ≤ K) (loc : LocalEstimate T F P K)
    (ha : 0 < A) (turn : S.Turn A) (fit : 2*P+1 ≤ Wightman.order D)
    (hu : 0 < B) (u : UV Q.Q P B) (bound : ∀ t, 0 < t → t^2 * Q.Q t ≤ (p.u t).H) :
    Calibrated p S tr unique b P B (comparison P K A) := by
  let Z := (8*K*Pulse.cost P)^2
  have hp : 0 ≤ Z := sq_nonneg _
  have z : Prepared T F P Z := prepared hE pol hk loc
  have f := finite_strength Q hp z hu.le u
  refine ⟨F,k,Q,{
    B := B
    C := comparison P K A
    initial := hu
    const_pos := lt_of_lt_of_le (rotationCost_pos P ha) (le_max_right _ _)
    small_time := u
    charge := fun j => R j ^ 5 * strength F P j
    nonnegative := fun j => mul_nonneg (pow_pos (R_pos _) 5).le (f j).1
    at_one := fun j => first (f j).2
    compare := fun j W hW h => (compare_strength Q hp z hW
      (show Cover Q.Q P j W from h)).trans (mul_le_mul_of_nonneg_right (le_max_left _ _) hW)
    rotation := fun j i => (Reserve.propagate hE ha.le (k.turns turn) (f j).2 fit i).trans
      (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right (le_max_right _ _)
        (by positivity)) (by positivity))
  },rfl,rfl,bound⟩

theorem calibrate (sym : S.Symmetric) (ha : 0 < A) (turn : S.Turn A)
    (bound : UpperHeat hE (S.op 0) (fun t => (p.u t).H)) :
    ∃ B C, Calibrated p S tr unique b (D+11) B C := by
  obtain ⟨F,k,a,i,l,c⟩ := (Reserve.enlarge S).averaged unique sym bound
  have k₀ : S.Averaged F := k
  let Q := thermal hE a i
  obtain ⟨K,hk,e⟩ := Preparation.estimate hE unique l
  obtain ⟨U,hu,v⟩ := short_time hE a Q
  exact ⟨U,_,of_bounds p S tr unique b k₀ Q a hk.le e ha turn
    (by unfold Wightman.order; omega) hu v c⟩

#print axioms of_bounds
#print axioms calibrate
end Distant.Single
end Arm
end ObliqueWilson.Time.Shear.Ward
