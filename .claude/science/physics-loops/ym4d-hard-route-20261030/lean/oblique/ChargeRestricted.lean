import ChargeLocal
import ChargeDynamics

/-! The rotation fields can now be restricted to their own subspace,
extended by zero on its orthogonal complement. Only the vacuum column
must match the physical charges. The full-space vacuum orbit in each
Window and LocalColumn is still required. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

open StressCharge.Annulus
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E)

variable {x y : H} {z : ℂ} {s b a M t : ℝ}

structure VacuumCharges (T : HermitianScalarTheory H) (E : FourBorelSet → BddOp H)
    (F : Corners E) where
  W : ∀ b : ℝ, 0 < b → Window T E b
  locality : ∀ b (hb : 0 < b) n, LocalColumn T E b ((W b hb).charge n)
  smear : ∀ b (hb : 0 < b) n, ∃ f : Fin 3 → RealVec4 → ℂ,
    (∀ i, Integrable (f i)) ∧ ∀ a, b < a →
    E (low a) ((W b hb).charge n T.vacuum) =
      ∑ i, ∫ z : RealVec4, f i z • T.rep (pureTranslation z)
        (F.field a i T.vacuum)

variable {F : Corners E} (I : VacuumCharges T E F)

include hE I in
theorem vacuum_exclusion (hm : 0 < M)
    (z : ∀ i, F.field M i T.vacuum = 0) : E (band (M/1024)) = 0 := by
  apply exhaust hE
  intro u hu d
  apply window_exclude hE (I.W u hu) hu d
  intro n y hy
  refine local_corner hE hm hu.le d.le (I.locality u hu n) ?_ hy
  obtain ⟨f,_,g⟩ := I.smear u hu n
  rw [g M (by linarith)]
  simp [z]

include hE I in
theorem restricted_exclusion (hm : 0 < M) (z : F.N M = 0) :
    E (band (M/1024)) = 0 := by
  have e : F.field M = 0 := norm_eq_zero.mp z
  exact vacuum_exclusion hE I hm (fun _ => by simp [e])

variable {hE} (q : Thermal hE F) (unique : T.UniqueVacuum) (beyond : Beyond T)

/-- Rescale only the energy set fed to the numerical threshold interface.
Its v/2 test is equivalent to a v/1024 test for actual energies. -/
def restrictedAxis : Axis where
  energy := (fun e => 512 * e) '' energies hE
  excited := by
    obtain ⟨e,ep,p⟩ := has_energy hE (moves_of_beyond hE unique beyond)
    exact ⟨_,⟨e,ep,rfl⟩,by positivity⟩
  Q := q.Q
  signal t := t^2 * q.Q t
  realize _ _ := rfl
  pos := q.pos
  decay := q.decay
  N := F.N
  norm _ _ := norm_nonneg _
  compression := increasing hE F
  threshold := by
    rintro v hv z _ ⟨e,he,rfl⟩ p
    have r := (clear_iff hE _).mp (restricted_exclusion hE I hv z) e he (by linarith)
    linarith

theorem unscale (h : Gap (restrictedAxis I q unique beyond)) : SpectralGap E := by
  obtain ⟨_,m,hm,d⟩ := h
  refine ⟨⟨m/512,by positivity,(clear_iff hE _).mpr ?_⟩,
    excited_band hE (moves_of_beyond hE unique beyond)⟩
  intro e he p
  have a := d (512*e) ⟨e,he,rfl⟩ (by positivity)
  linarith

#print axioms vacuum_exclusion
#print axioms restricted_exclusion
#print axioms restrictedAxis
#print axioms unscale
end StressCharge.Wightman
