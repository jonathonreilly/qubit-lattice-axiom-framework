import RadiusOriginTests

/-! A nonzero scalar law on all physical times, with the exact positive energy bound tested on finite lattices. This constructs one two-point channel only. -/
noncomputable section
open MeasureTheory Finset Filter Topology
namespace ObliqueWilson.Time.Staple.Radius.Channel.Law.Origin

open Shear.Smear Shear.Probe Shear.Probe.LocalTime Real
variable (L : Mesh)

def full := ∃ φ, StrictMono φ ∧ ∃ S : CurlRay.Spectrum Base,
  CurlRay.heat S (log 1) = 1 ∧ all_times L φ (fun t => CurlRay.heat S (log t)) ∧
    ∃ m : ℝ, 0 < m ∧ ∀ᵐ x ∂S.μ, m ≤ S.E x

theorem sufficient (g : tests L) : full L := by
  obtain ⟨φ,i,c,⟨u,l⟩,m,q,d⟩ := pick L g
  obtain ⟨μ,z⟩ := construct L i l
  obtain ⟨a,b⟩ := construction L i l z c
  refine ⟨φ,i,law μ a,?_,?_,m,q,above L i l z c q.le d⟩
  · rw [unshifted μ a one_pos,unit_heat]
  intro t ht k x
  simp only [unshifted μ a ht]
  exact b _ ht _ x

variable {φ : ℕ → ℕ} (i : StrictMono φ) {f : ℝ → ℝ}
  (l : all_times L φ f) (live : ∀ t, 0 < t → 0 < f t)
include i l live

theorem short_pass (k : ℕ) : ∃ c, 0 < c ∧ ∀ᶠ n in atTop,
    0 < reference L (φ n) (small k) ∧ c * reference L (φ n) (small k) ≤ unit L (φ n) := by
  have y := live _ (small_pos k)
  have a := l _ (small_pos k) _ (Channel.clock L (small_pos k))
  refine ⟨(2*f (small k))⁻¹,by positivity,?_⟩
  filter_upwards [a.eventually (lt_mem_nhds y),
    a.eventually (gt_mem_nhds (show f (small k) < 2*f (small k) by linarith)),
    i.tendsto_atTop.eventually (L.fits 1 one_pos)] with n b r d
  have w : 0 ≤ unit L (φ n) := raw_nn L (le_trans (by decide) d.1) d.2
  change 0 < (unit L (φ n))⁻¹ * reference L (φ n) (small k) at b
  have h := pos_of_mul_pos_right b (inv_nonneg.mpr w)
  have v := inv_pos.mp (pos_of_mul_pos_left b h.le)
  refine ⟨h,?_⟩
  rw [← div_eq_inv_mul,div_le_iff₀ (by positivity),mul_comm]
  rw [value,← div_eq_inv_mul,div_lt_iff₀ v] at r
  exact r.le

#print axioms sufficient
#print axioms short_pass
end ObliqueWilson.Time.Staple.Radius.Channel.Law.Origin
