import RadiusOriginSupport

/-! At every rate for every controlled extraction, the unshifted law has a lower energy bound exactly when the shifted signed forms do. -/
noncomputable section
open MeasureTheory Finset Filter Topology
namespace ObliqueWilson.Time.Staple.Radius.Channel.Law.Origin

open Shear.Smear Shear.Probe Shear.Probe.LocalTime Real
variable (L : Mesh)

variable {φ : ℕ → ℕ} {u : ℝ → ℝ} {μ : Weights} (i : StrictMono φ) (l : realizes L φ u)
  (rep : produces μ u)
include i l rep

variable (c : control L φ)
include c

theorem agree {t : ℝ} (a : 1 < t) : u t = signal μ t := by
  have ht := one_pos.trans a
  have x := Channel.clock L ht
  exact tendsto_nhds_unique (l t a _ x) ((construction L i l rep c).2 t ht _ x)

theorem positive_two : 0 < u 2 := by
  rw [agree L i l rep c (by norm_num : (1:ℝ) < 2)]
  exact strict (construction L i l rep c).1 (by norm_num)

theorem threshold {m : ℝ} : (∀ᵐ x ∂original μ, m ≤ energy x) ↔ Decay u m := by
  rw [same_ae (no_loss L i l rep c)]
  exact edge_iff μ rep L i l (positive_two L i l rep c)

theorem above {m : ℝ} (a : 0 ≤ m) (d : late L m φ) :
    ∀ᵐ x ∂original μ, m ≤ energy x := by
  apply (threshold L i l rep c).mpr
  exact ⟨fun _ t => all_live L i l (by norm_num) (positive_two L i l rep c) t,
    fun _ z => regular L i l z,fun _ w _ r _ t => (quadratic L w r i l t t).1,
    fun _ w _ r _ _ t h => shift_bound L i l a (Or.inr d) w r t h⟩

#print axioms agree
#print axioms positive_two
#print axioms threshold
#print axioms above
end ObliqueWilson.Time.Staple.Radius.Channel.Law.Origin
