import RadiusContactEscape

/-! Any signed smearing with definite absolute mass in a region of bounded physical four-volume pays a fixed fraction of the diverging quantity. -/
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


def carries {n : ℕ} (M m : ℝ) (c : Site (2*(L.B n+1)) → ℝ) :=
  ∃ S : Finset (Site (2*(L.B n+1))), L.a n ^ 4 * S.card ≤ M ∧ m ≤ ∑ x ∈ S, |c x|

def stressSum {n : ℕ} (c : Site (2*(L.B n+1)) → ℝ) :=
  (L.Z n * L.β n) • Columns.expand c (clover (2*(L.B n+1)))

variable {n : ℕ} {c : Site (2*(L.B n+1)) → ℝ} {M m : ℝ}

theorem mass_price (mp : 0 < m) (h : carries L (n:=n) M m c) :
    L.a n^4 * m^2 ≤ M * norm2 c := by
  obtain ⟨s,hs,e⟩ := h
  have k := (pow_le_pow_left₀ mp.le e 2).trans
    (sq_sum_le_card_mul_sum_sq (s:=s) (f:=fun x => |c x|))
  simp only [sq_abs] at k
  have z : 0 ≤ M := (by positivity : 0 ≤ L.a n ^ 4 * s.card).trans hs
  apply (mul_le_mul_of_nonneg_left k (by positivity : 0 ≤ L.a n^4)).trans
  rw [← mul_assoc]
  exact mul_le_mul hs (sum_le_sum_of_subset_of_nonneg (subset_univ s) fun _ _ _ => sq_nonneg _)
    (sum_nonneg fun _ _ => sq_nonneg _) z

theorem read_price (hn : 5 ≤ 2*(L.B n+1)) (mp : 0 < m) (hp : 0 < M)
    (h : carries L (n:=n) M m c) :
    (Noise.floorCost/6586 * m^2) * (loading L n * L.a n^4) ≤
      M * Q (L.β n) (stressSum L (n:=n) c) := by
  have k := Pin.spacetime_floor (L.β n) c hn (L.bp n)
  have t : 0 ≤ loading L n := by unfold loading; positivity
  have a := mul_le_mul_of_nonneg_left (mass_price L mp h)
    (show 0 ≤ Noise.floorCost/6586 * loading L n by have := Noise.strictly; positivity)
  have d := mul_le_mul_of_nonneg_left k (mul_nonneg hp.le t)
  rw [stressSum,scaleQ,mul_pow,← pay]
  linarith only [a,d]

#print axioms mass_price
#print axioms read_price
end Contact
end ObliqueWilson.Time.Staple.Radius
