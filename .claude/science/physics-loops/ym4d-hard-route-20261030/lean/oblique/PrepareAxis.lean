import PrepareDisplacement
import PrepareRecurrence

/-! Use the translation tests just for the threshold, and the
rotation tests for the scale recurrence. The energy set is that
of the original translation representation. -/
noncomputable section
open Filter Topology MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Preparation
open StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
open StressCharge.Wightman.Pulse
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E) {F : Corners E}
  {u V r : ℝ} {D : ℕ} {x w : H} {B : Op H}
variable {hE} {N : VacuumNet T} (S : ShortDistance hE N D)
variable {v : ℝ} {y : ℕ → Fin 3 → Op H}

variable {S} (k : S.Averaged F) (a : S.Translations) (Q : Thermal hE F)
  (unique : T.UniqueVacuum) (b : Beyond T)

def sampledAxis (k : S.Averaged F) (a : S.Translations)
    (Q : Thermal hE F) (unique : T.UniqueVacuum) (b : Beyond T) : Axis where
  energy := energies hE
  excited := has_energy hE (moves_of_beyond hE unique b)
  Q := Q.Q
  signal t := t^2 * Q.Q t
  realize _ _ := rfl
  pos := Q.pos
  decay := Q.decay
  N := F.N
  norm _ _ := norm_nonneg _
  compression := increasing hE F
  threshold v hv z e he p := (half_le_self hv.le).trans
    ((clear_iff hE v).mp (k.exclusion a hv z) e he p)

theorem sampled_gap (g : Gap (sampledAxis k a Q unique b)) : SpectralGap E := by
  obtain ⟨_,d,hd,h⟩ := g
  exact ⟨⟨d,hd,(clear_iff hE d).mpr h⟩,excited_band hE (moves_of_beyond hE unique b)⟩

variable {A : ℝ}

theorem sampled_rotation (p : PolynomialBound F D) (l : LocalColumns T F D)
    (ha : 0 < A) (turn : S.Turn A) : Nonempty (Rotation (sampledAxis k a Q unique b) D) := by
  obtain ⟨C,hc,e⟩ := estimate hE unique l
  obtain ⟨U,hu,s⟩ := short_time hE p Q
  let P := (8*C*Pulse.cost D)^2
  have hp : 0 ≤ P := sq_nonneg _
  have z : Prepared T F D P := prepared hE p hc.le e
  have f := finite_strength Q hp z hu.le s
  exact ⟨{
    B := U
    C := max (P * Real.exp 1) (rotationCost D A)
    initial := hu
    const_pos := lt_of_lt_of_le (rotationCost_pos D ha) (le_max_right _ _)
    small_time := s
    charge := fun j => R j ^ 5 * strength F D j
    nonnegative := fun j => mul_nonneg (pow_pos (R_pos _) 5).le (f j).1
    at_one := fun j => first (f j).2
    compare := fun j W hW h => (compare_strength Q hp z hW
      (show Cover Q.Q D j W from h)).trans (mul_le_mul_of_nonneg_right (le_max_left _ _) hW)
    rotation := fun j i => (mixed_recurrence hE ha.le (k.turns turn) (f j).2 i).trans
      (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right (le_max_right _ _)
        (by positivity)) (by positivity))
  }⟩

#print axioms sampledAxis
#print axioms sampled_gap
#print axioms sampled_rotation
end StressCharge.Preparation
