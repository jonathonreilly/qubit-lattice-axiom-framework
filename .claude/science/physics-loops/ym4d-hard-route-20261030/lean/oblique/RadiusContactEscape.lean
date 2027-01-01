import RadiusContactUniform

/-! Nonzero matching of the spatially averaged positive-time readings forces a divergence even after compensating for the full coupling dependence of the noise. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Contact
open Columns Smear

open Filter Topology StressCharge
variable {α : Type*} [MeasurableSpace α] {p : FaceRay.Data α}
    (L : Mesh) (K : Momentum p)


def loading (n : ℕ) := L.Z n ^ 2 * L.β n ^ 2 / (max 1 (L.β n))^2

theorem pay (n : ℕ) :
    loading L n * (max 1 (L.β n))^2 = L.Z n ^ 2 * L.β n ^ 2 := by
  have h : 0 < max 1 (L.β n) := one_pos.trans_le (le_max_left _ _)
  exact div_mul_cancel₀ _ (by positivity)

theorem paid_upper {r : ℝ} (hr : 0 < r) :
    ∀ᶠ n in atTop, (L.a n * L.t n r)^4 * observed L n r ≤
      A * (loading L n * L.a n^4) := by
  filter_upwards [L.fits r hr] with n h
  have d := scaled_upper (L.β n) (B:=L.B n+1) rfl (L.bp n) h.1 h.2
  have w := mul_le_mul_of_nonneg_left d
    (show 0 ≤ L.a n^4 * loading L n by unfold loading; positivity)
  change (L.a n * L.t n r)^4 * (L.Z n^2 * (L.β n^2 * signal (L.β n)
    (2*(L.B n+1)) (L.t n r))) ≤ _
  rw [← mul_assoc (L.Z n^2),← pay]
  linarith only [w]

theorem divergence (h : Smear.Match L K) {x : ℝ} (hx : 0 < x) (live : 0 < (p.u x).V) :
    Tendsto (fun n => loading L n * L.a n ^ 4) atTop atTop := by
  refine tendsto_atTop.2 fun C => ?_
  obtain ⟨r,hr,_,big⟩ := arbitrarily_large K hx live (A*C)
  have b := ((L.scale r hr).pow 4).mul (h r hr)
  filter_upwards [b.eventually (lt_mem_nhds big),paid_upper L hr] with n u v
  exact le_of_mul_le_mul_left (u.le.trans v) (by unfold A; positivity)

#print axioms pay
#print axioms paid_upper
#print axioms divergence
end Contact
end ObliqueWilson.Time.Staple.Radius
