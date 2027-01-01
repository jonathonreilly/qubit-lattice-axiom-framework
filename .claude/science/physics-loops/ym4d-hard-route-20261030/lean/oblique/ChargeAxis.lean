import ChargeHeat
import StressCharge

/-! Realize the numerical axis by scalar energy supports and compressed
operators of one representation. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  {hE : T.IsEnergyMomentumMeasure E} {F : Corners E}
  (q : Thermal hE F) (I : Implements T E F) (unique : T.UniqueVacuum) (b : Beyond T)

def axis : Axis where
  energy := energies hE
  excited := has_energy hE (moves_of_beyond hE unique b)
  Q := q.Q
  signal t := t^2 * q.Q t
  realize _ _ := rfl
  pos := q.pos
  decay := q.decay
  N := F.N
  norm _ _ := norm_nonneg _
  compression := increasing hE F
  threshold _ hv z e he p := (half_le_self hv.le).trans (energy_bound hE I z e he p)

theorem spectral_iff :
    Gap (axis q I unique b) ↔ SpectralGap E := by
  constructor
  · rintro ⟨_,d,hd,h⟩
    exact ⟨⟨d,hd,(clear_iff hE d).mpr h⟩,excited_band hE (moves_of_beyond hE unique b)⟩
  · rintro ⟨⟨d,hd,h⟩,_⟩
    exact ⟨(axis q I unique b).excited,d,hd,(clear_iff hE d).mp h⟩

theorem sharp {D : ℕ} (P : Rotation (axis q I unique b) D) (j : ℕ)
    (small : P.charge j ≤ budget P) :
    E (band (1 / (2 * R j))) = 0 :=
  exclude hE I (vanish P j small)

#print axioms axis
#print axioms spectral_iff
#print axioms sharp
end StressCharge.Wightman
