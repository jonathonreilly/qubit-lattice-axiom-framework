import RadiusLawThermal

/-! All positive delays coincide once the positive integer delays do. This identifies any extracted law with the normalized physical heat law under local matching. -/
noncomputable section
open MeasureTheory Finset Filter Topology
namespace ObliqueWilson.Time.Staple.Radius.Channel.Law

theorem moment_nat (μ : Weights) (n : ℕ) :
    moments μ n = ∫ x, power n x ∂(μ : Measure Base) := by
  apply integral_congr_ae
  refine Eventually.of_forall fun x => ?_
  rw [kernel_at (Nat.cast_nonneg n),Real.rpow_natCast,power]

theorem by_integer {μ ν : Weights} (e : ∀ n : ℕ, 0 < n → moments μ n = moments ν n) :
    μ = ν := by
  apply unique
  intro n a
  rw [← moment_nat,← moment_nat]
  exact e n a

theorem moments_of {μ : Weights} {u : ℝ → ℝ} (h : produces μ u) {t : ℝ} (a : 0 < t) :
    moments μ t = u (1+t) := by
  rw [h _ a,heat μ a]
  apply integral_congr_ae
  exact Eventually.of_forall (kernel_at a.le)

theorem produces_unique {μ ν : Weights} {u : ℝ → ℝ} (h : produces μ u) (k : produces ν u) :
    μ = ν := by
  apply by_integer
  intro n a
  have p : (0:ℝ) < n := by positivity
  rw [moments_of h p,moments_of k p]

open Real
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)

open Shear.Smear Shear.Probe Shear.Probe.LocalTime
variable (L : Mesh) (g : Averages.Local p L) (v : 0 < (p.u 1).V)
  {φ : ℕ → ℕ} {u : ℝ → ℝ} (i : StrictMono φ) (l : realizes L φ u)
include g v i l

theorem identify {μ : Weights} (a : produces μ u) :
    moments μ = ((p.u 1).V)⁻¹ • shifted p := by
  obtain ⟨ν,h⟩ := represented (thermal_family p v)
  suffices μ = ν by rw [this,h]
  apply by_integer
  intro n b
  rw [moments_of a (show (0:ℝ) < n by positivity),h,Pi.smul_apply,smul_eq_mul,
    shifted,if_pos (Nat.cast_nonneg _),← div_eq_inv_mul]
  exact at_integer p L g v i l n b

theorem match_all {t : ℝ} (a : 1 < t) : u t = (p.u t).V / (p.u 1).V := by
  obtain ⟨μ,h⟩ := construct L i l
  have e := moments_of h (sub_pos.mpr a)
  rw [identify p L g v i l h,Pi.smul_apply,smul_eq_mul,shifted,if_pos (sub_nonneg.mpr a.le),
    add_sub_cancel,← div_eq_inv_mul] at e
  exact e.symm

#print axioms moment_nat
#print axioms by_integer
#print axioms moments_of
#print axioms produces_unique
#print axioms identify
#print axioms match_all
end ObliqueWilson.Time.Staple.Radius.Channel.Law
