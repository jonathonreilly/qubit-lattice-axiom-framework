import ArmTorque

/-! The same physical axis admits a larger numerical degree.
The translation and rotation inputs concern the original data. -/
noncomputable section
open Filter Topology MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Preparation.Reserve
open StressCharge.Wightman
local notation "cut" => StressCharge.band

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E) {F : Corners E} {D P j : ℕ} {C V : ℝ}

open StressCharge.Wightman.Pulse
variable {hE} {N : VacuumNet T} {S : ShortDistance hE N D}
  (k : S.Averaged F) (a : S.Translations) (Q : Thermal hE F)
  (unique : T.UniqueVacuum) (b : Beyond T)

theorem rotation (p : PolynomialBound F P) (l : LocalColumns T F P)
    (hc : 0 < C) (turn : S.Turn C) (fit : 2*P+1 ≤ order D) :
    Nonempty (Rotation (sampledAxis k a Q unique b) P) := by
  obtain ⟨K,hk,e⟩ := estimate hE unique l
  obtain ⟨U,hu,s⟩ := short_time hE p Q
  let Z := (8*K*Pulse.cost P)^2
  have hp : 0 ≤ Z := sq_nonneg _
  have z : Prepared T F P Z := prepared hE p hk.le e
  have f := finite_strength Q hp z hu.le s
  exact ⟨{
    B := U
    C := max (Z * Real.exp 1) (rotationCost P C)
    initial := hu
    const_pos := lt_of_lt_of_le (rotationCost_pos P hc) (le_max_right _ _)
    small_time := s
    charge := fun j => R j ^ 5 * strength F P j
    nonnegative := fun j => mul_nonneg (pow_pos (R_pos _) 5).le (f j).1
    at_one := fun j => first (f j).2
    compare := fun j W hW h => (compare_strength Q hp z hW
      (show Cover Q.Q P j W from h)).trans (mul_le_mul_of_nonneg_right (le_max_left _ _) hW)
    rotation := fun j i => (propagate hE hc.le (k.turns turn) (f j).2 fit i).trans
      (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right (le_max_right _ _)
        (by positivity)) (by positivity))
  }⟩

def enlarge (S : ShortDistance hE N D) : ShortDistance hE N (D+11) where
  op := S.op
  herm := S.herm
  scale := S.scale
  pos := S.pos
  grows := S.grows
  localized := S.localized
  C := S.C
  nonneg := S.nonneg
  price i n := (S.price i n).trans (mul_le_mul_of_nonneg_left
    (pow_le_pow_right₀ (le_add_of_nonneg_right (mul_nonneg (R_pos 0).le (S.pos n).le))
      (Nat.le_add_right D 11)) S.nonneg)
  two i n v hv := (S.two i n v hv).trans
    (mul_le_mul_of_nonneg_left (pow_le_pow_right₀ hv (by omega)) S.nonneg)

#print axioms rotation
#print axioms enlarge
end StressCharge.Preparation.Reserve
