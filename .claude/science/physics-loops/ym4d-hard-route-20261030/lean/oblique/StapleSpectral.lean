import StapleLags

/-! A sufficient condition at one physical width for the
continuum preparation used by the charge argument. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple
open Fold Wave Information Response Columns Shear Shear.Ward Shear.Ward.Arm
attribute [local instance] Response.countable Response.prob
open Shear.Smear Shear.Probe Shear.Probe.LocalTime StressCharge Filter Topology
open Shear.Probe.LocalTime.Recovery
variable (L : Mesh)
namespace Strip
open Shear.Ward.Arm.Distant
variable {q : ℝ}

theorem of_normalized {m : ℕ → ℕ} {w : ℕ → ℝ} {x : ℝ}
    (hx : 0 < x)
    (signal : Tendsto (fun n => w n * lag L (Circle.localBlock L) n 1) atTop (𝓝 x))
    (room : ∀ᶠ n in atTop, 2*(m n * step L n) ≤ L.B n+1)
    (cost : Tendsto (fun n => w n * L.Z n ^ 2 * L.β n ^ 2 * double q ^ m n) atTop (𝓝 0))
    (loss : ∃ᶠ n in atTop, Window (L.β n) (side L n) (step L n) q) : Fits L q := by
  intro M _
  have z := cost.const_mul M
  rw [mul_zero] at z
  refine (loss.and_eventually ((z.eventually_lt signal hx).and
    ((signal.eventually (lt_mem_nhds hx)).and (room.and (room_all L 0))))).mono ?_
  rintro n ⟨v,b,a,d,l,k⟩
  have u : lag L (Circle.localBlock L) n 1 =
      L.Z n ^ 2 * (L.β n^2 * unitLag L n (step L n)) := by
    simpa only [at_step,Shear.Probe.height,pow_zero,one_mul] using Shear.Ward.Arm.sample_eq L n 0
  rw [u,← mul_assoc,← mul_assoc] at a b
  have f := k 0 le_rfl
  simp only [Shear.Probe.height,pow_zero,one_mul] at f
  have y : 0 ≤ unitLag L n (step L n) :=
    Shear.Smear.pos (N:=side L n) (B:=L.B n+1) _ rfl l (by omega) odd
  refine ⟨v,m n,d,?_⟩
  apply le_of_mul_le_mul_left _ (pos_of_mul_pos_left a y)
  linarith only [b]

open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures OneLoopNotation
open StressCharge.Wightman StressCharge.Wightman.Pulse StressCharge.Preparation
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
  (timing : Shear.Probe.LocalTime.Aligned L) (u : Tables p L (Circle.localBlock L))
variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E) (unique : T.UniqueVacuum) (b : Beyond T)
variable {net : VacuumNet T} {D : ℕ} {A : ℝ} (S : ShortDistance hE net D)
  (symm : S.Symmetric) (translation : S.Translations) (ha : 0 < A) (turns : S.Turn A)
  (bound : UpperHeat hE (S.op 0) (fun t => (p.u t).H))

include timing u unique b symm translation ha turns bound in
theorem spectral_of_window (positive : 0 < q) (strict : q < 1) (w : Fits L q) :
    SpectralGap E :=
  spectral_of_eleven p L timing u hE unique b S symm translation ha turns bound
    (relax L _ 11 (dyadic L positive strict w))

#print axioms of_normalized
#print axioms spectral_of_window
end Strip
end ObliqueWilson.Time.Staple
