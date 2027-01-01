import RadiusOriginStretch

/-! Rebase a Wilson mesh at any earlier physical time. No regularity of the map from times to integer positions is assumed. -/
noncomputable section
open MeasureTheory Finset Filter Topology
namespace ObliqueWilson.Time.Staple.Radius.Channel.Law.Origin

open Shear.Smear Shear.Probe Shear.Probe.LocalTime
variable (L : Mesh) {δ : ℝ} (p : 0 < δ)

def scale (p : 0 < δ) : Mesh where
  B := L.B
  β := L.β
  a n := L.a n / δ
  Z := L.Z
  t n r := L.t n (δ*r)
  bp := L.bp
  pos n := div_pos (L.pos n) p
  fine := by simpa using L.fine.div_const δ
  fits _ h := L.fits _ (mul_pos p h)
  scale r h := by
    have e := (L.scale _ (mul_pos p h)).div_const δ
    rw [mul_div_cancel_left₀ _ p.ne'] at e
    exact e.congr' (.of_forall fun n => by dsimp; ring)

def reference (n : ℕ) (δ : ℝ) := Averages.raw L n (L.t n δ)

theorem base_at (n : ℕ) : unit (scale L p) n = reference L n δ := by
  change Averages.raw L n (L.t n (δ*1)) = _
  rw [mul_one]
  rfl

theorem value_at (n d : ℕ) :
    value (scale L p) n d = (reference L n δ)⁻¹ * Averages.raw L n d := by
  rw [value,base_at]
  rfl

theorem clock_at {a : ℕ → ℕ} {t : ℝ} (q : Averages.AtTime L a t) :
    Averages.AtTime (scale L p) a (t/δ) := by
  unfold Averages.AtTime at q
  apply (q.div_const δ).congr'
  exact .of_forall fun n => by
    change L.a n * (a n:ℝ) / δ = L.a n / δ * (a n:ℝ)
    ring

def bounded (φ : ℕ → ℕ) (δ : ℝ) := ∃ c : ℝ, 0 < c ∧ ∀ᶠ n in atTop,
  0 < reference L (φ n) δ ∧ c * reference L (φ n) δ ≤ unit L (φ n)

#print axioms base_at
#print axioms value_at
#print axioms clock_at
end ObliqueWilson.Time.Staple.Radius.Channel.Law.Origin
