import RadiusTailCollect

/-! Failure of tightness for raw Euclidean Wilson sums under positive-time matching. The lower bound is uniform over deterministic centers and all weights with the stated mass, including signed weights. -/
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


theorem rescale (s : ℝ) (c : Site N → ℝ) :
    Columns.expand (fun x => s * c x) (clover N) = s • Columns.expand c (clover N) ∧
    norm2 (fun x => s * c x) = s^2 * norm2 c := by
  simp only [Columns.expand,norm2,mul_smul,smul_sum,mul_pow,mul_sum,and_self]

variable {M m r : ℝ}

theorem concentration_price {n : ℕ} {c : Site (2*(L.B n+1)) → ℝ}
    (hn : 5 ≤ 2*(L.B n+1)) (mp : 0 < m) (hp : 0 < M) (rp : 0 < r)
    (mass : carries L (n:=n) M m c) {b : ℝ}
    (small : Pin.tail (L.β n) (stressSum L (n:=n) c) b r < 1/200000000000) :
    ((Noise.floorCost/2)^2 * m^2) * (loading L n * L.a n^4) ≤
      M * (4 * Pin.totalCost * r^2) := by
  obtain ⟨e,w⟩ := rescale (L.Z n * L.β n) c
  unfold stressSum at small
  rw [← e] at small
  have d := Pin.short_interval (L.β n) hn (L.bp n) _ small (B:=L.B n+1) rfl rp
  rw [w,mul_pow (L.Z n),← pay] at d
  have a : 0 < (max 1 (L.β n))^2 := by positivity
  have q := mul_le_mul_of_nonneg_left (mass_price L mp mass)
    (show 0 ≤ (Noise.floorCost/2)^2 * loading L n * (max 1 (L.β n))^2 by
      unfold loading
      positivity)
  apply le_of_mul_le_mul_right _ a
  linarith only [q,mul_le_mul_of_nonneg_left d hp.le]

theorem spread (h : Smear.Match L K) {x : ℝ} (hx : 0 < x) (live : 0 < (p.u x).V)
    (mp : 0 < m) (hp : 0 < M) (rp : 0 < r) :
    ∀ᶠ n in atTop, ∀ c : Site (2*(L.B n+1)) → ℝ, carries L (n:=n) M m c →
      ∀ b : ℝ, 1/200000000000 ≤ (law G (2*(L.B n+1)) (L.β n)).real
        {U | r ≤ |stressSum L (n:=n) c U - b|} := by
  have t := (divergence L K h hx live).const_mul_atTop
    (by have := Noise.strictly; positivity : 0 < (Noise.floorCost/2)^2 * m^2)
  filter_upwards [t.eventually_gt_atTop (M * (4 * Pin.totalCost * r^2)),L.fits 1 one_pos]
    with n a d c mass b
  by_contra! small
  exact (not_le.mpr a) (concentration_price L (by omega) mp hp rp mass small)

#print axioms rescale
#print axioms concentration_price
#print axioms spread
end Contact
end ObliqueWilson.Time.Staple.Radius
