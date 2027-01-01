import RadiusOriginControl

/-! The earlier normalization rules out lost mass. The finite-energy part and the unshifted measure then have the same null sets. -/
noncomputable section
open MeasureTheory Finset Filter Topology
namespace ObliqueWilson.Time.Staple.Radius.Channel.Law.Origin

open Shear.Smear Shear.Probe Shear.Probe.LocalTime Real
variable (L : Mesh)

theorem retained {μ ν : Weights} {C b : ℝ} (q : 0 < C) (p : 0 < b)
    (e : ∀ t, 0 ≤ t → moments μ t = C * moments ν (b+t)) :
    ∀ᵐ x ∂(μ : Measure Base), x ∈ kept := by
  rw [density q p e,weight,ae_withDensity_iff (measurable_test C b).ennreal_ofReal]
  refine Eventually.of_forall fun x w => ?_
  rcases x.property.1.eq_or_lt with z|z
  · apply False.elim
    apply w
    rw [test,kernel_at p.le,← z,zero_rpow p.ne',mul_zero,ENNReal.ofReal_zero]
  exact z

theorem same_ae {μ : Weights} (z : ∀ᵐ x ∂(μ : Measure Base), x ∈ kept) (P : Base → Prop) :
    (∀ᵐ x ∂original μ, P x) ↔ ∀ᵐ x ∂mass μ, P x := by
  have k : MeasurableSet kept := measurableSet_lt measurable_const measurable_subtype_coe
  rw [original,weight,ae_withDensity_iff measurable_energy.exp.ennreal_ofReal,
    mass,ae_restrict_iff' k]
  constructor
  · intro e
    exact e.mono fun x h _ => h (ENNReal.ofReal_pos.mpr (exp_pos _)).ne'
  intro e
  exact (z.and e).mono fun x b _ => b.2 b.1

variable {φ : ℕ → ℕ} {u : ℝ → ℝ} {μ : Weights} (i : StrictMono φ) (l : realizes L φ u)
  (rep : produces μ u)
include i l rep

variable (c : control L φ)
include c

theorem no_loss : ∀ᵐ x ∂(μ : Measure Base), x ∈ kept := by
  obtain ⟨δ,p,r,_,h⟩ := c 1 one_pos
  obtain ⟨ρ,d,v,e⟩ := along (scale L p) φ i
  obtain ⟨ν,g⟩ := stretch p (scale L p) (i.comp d) e
  have b := along_bound L h d
  exact retained (inv_pos.mpr (live L p r e b)) (sub_pos.mpr r)
    (overlap L p r e b (along_limit L l d) rep g)

#print axioms retained
#print axioms same_ae
#print axioms no_loss
end ObliqueWilson.Time.Staple.Radius.Channel.Law.Origin
