import RadiusOriginScale

/-! A finite upper ratio at an earlier separation makes the unit reading visible in every sublimit normalized at that separation. -/
noncomputable section
open MeasureTheory Finset Filter Topology
namespace ObliqueWilson.Time.Staple.Radius.Channel.Law.Origin

open Shear.Smear Shear.Probe Shear.Probe.LocalTime
variable (L : Mesh) {δ : ℝ} (p : 0 < δ)

variable {φ : ℕ → ℕ} {v : ℝ → ℝ} (r : δ < 1)
  (l : realizes (scale L p) φ v) (h : bounded L φ δ)
include r l h

theorem live : 0 < v (1/δ) := by
  obtain ⟨c,d,a⟩ := h
  apply d.trans_le
  apply ge_of_tendsto (l _ ((one_lt_div p).mpr r) _ (clock_at L p (Channel.clock L one_pos)))
  filter_upwards [a] with n b
  rw [value_at,← div_eq_inv_mul,le_div_iff₀ b.1]
  exact b.2

theorem ratio {t : ℝ} (a : δ < t) {k : ℕ → ℕ} (x : Averages.AtTime L k t) :
    Tendsto (fun n => value L (φ n) (k (φ n))) atTop (𝓝 (v (t/δ) / v (1/δ))) := by
  have e := l _ ((one_lt_div p).mpr a) _ (clock_at L p x)
  have d := l _ ((one_lt_div p).mpr r) _ (clock_at L p (Channel.clock L one_pos))
  apply (e.div d (live L p r l h).ne').congr'
  obtain ⟨_,_,b⟩ := h
  filter_upwards [b] with n u
  rw [Pi.div_apply,value_at,value_at,mul_div_mul_left _ _ (inv_ne_zero u.1.ne'),value,
    div_eq_inv_mul]
  rfl

#print axioms live
#print axioms ratio
end ObliqueWilson.Time.Staple.Radius.Channel.Law.Origin
