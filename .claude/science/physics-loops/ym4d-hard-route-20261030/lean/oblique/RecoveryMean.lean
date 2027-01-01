import RecoveryAverage
import PrepareAxis

/-! An arbitrarily small mean on arbitrarily long finite lists
suffices. Neither a uniform bound per scale nor a scalar mass
measure is required for this implication. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear Polynomial
namespace Recovery

variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)

variable (L : Mesh) (X : Block L) (g : Tables p L X) (ok : Aligned L)
  (rev : Symmetric L X)

include g ok rev
theorem lower_mean {Z : Axis} {D : ℕ} (J : Rotation Z D) (hd : 6 ≤ D)
    (r : Radial p) (u : ∀ t, 0 < t → Z.signal t ≤ (p.u t).H) (low : ¬ Gap Z) :
    ∃ c : ℝ, 0 < c ∧ ∀ᶠ N : ℕ in atTop, ∀ᶠ n in atTop,
      N * c * lag L X n 1 < sumDiff L X N n := by
  have v := (p.u 1).bounds.1
  have w : 0 < (p.u 1).V+1 := by positivity
  have c := tol_pos J
  let a := tol J / 786432
  have d : 0 < a := by unfold a; positivity
  refine ⟨a / ((p.u 1).V+1),by positivity,?_⟩
  filter_upwards [linear p J hd r u low] with N h
  by_contra b
  have m : ∃ᶠ n in atTop, sumDiff L X N n ≤ N * (a/((p.u 1).V+1)) * lag L X n 1 :=
    by simpa [Filter.Frequently] using b
  apply h.not_ge
  refine (pay_list p L X g ok rev N m).trans ?_
  change _ ≤ N * a
  rw [← mul_div_assoc,div_mul_eq_mul_div,div_le_iff₀ w]
  linarith only [mul_nonneg (Nat.cast_nonneg (α:=ℝ) N) d.le]

open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures OneLoopNotation
open StressCharge.Wightman StressCharge.Wightman.Pulse StressCharge.Preparation

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E) (unique : T.UniqueVacuum) (b : Beyond T)
variable {N : VacuumNet T} {D : ℕ} {A : ℝ} (S : ShortDistance hE N D)
  (sym : S.Symmetric) (translation : S.Translations) (ha : 0 < A) (turns : S.Turn A)
  (bound : UpperHeat hE (S.op 0) (fun t => (p.u t).H)) (hd : 6 ≤ D)

include unique b sym translation ha turns bound hd in
theorem spectral_of_mean (r : Radial p) (h : Cheap L X) : SpectralGap E := by
  obtain ⟨F,k,a,i,l,c⟩ := S.averaged unique sym bound
  let Q := thermal hE a i
  obtain ⟨J⟩ := sampled_rotation k translation Q unique b a l ha turns
  apply sampled_gap k translation Q unique b
  by_contra low
  obtain ⟨δ,d,t⟩ := lower_mean p L X g ok rev J hd r c low
  obtain ⟨M,u,v⟩ := ((h δ d).and_eventually t).exists
  obtain ⟨n,x,y⟩ := (u.and_eventually v).exists
  exact y.not_ge x

#print axioms lower_mean
#print axioms spectral_of_mean
end Recovery
end ObliqueWilson.Time.Shear.Probe.LocalTime
