import RadiusIterate
import WilsonShearUltraviolet

/-! First fix both physical distances and the tolerance. No uniform
convergence in the distances or in the error parameter is needed. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

open Shear.Smear Shear.Probe Shear.Probe.LocalTime StressCharge Filter Topology
open Shear.Probe.LocalTime.Recovery Shear.Ward.Arm Shear.Ward.Arm.Distant
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α) (L : Mesh)

def Tests (q : ℝ) : Prop :=
  ∀ ε : ℝ, 0 < ε → ∃ᶠ n in atTop, Control (L.β n) (side L n) (L.B n+1) (step L n) q ε

variable (g : Tables p L (Circle.localBlock L)) (ok : Shear.Probe.LocalTime.Aligned L)
    (live : 0 < (p.u 1).V) {q : ℝ} (pos : 0 < q) (lt : q < 1) (w : Tests L q)

def mass (L : Mesh) (n : ℕ) (j : ℕ) := lag L (Circle.localBlock L) n (2^j)

theorem scale_eq (n j : ℕ) :
    mass L n j = (L.Z n^2 * L.β n^2) * unitLag L n (height L n j) := by
  rw [mass,Shear.Ward.Arm.sample_eq,at_step,mul_assoc]

include pos lt w in
theorem compare_lags (j k : ℕ) (jk : j ≤ k) {ε : ℝ} (u : 0 < ε) :
    ∃ᶠ n in atTop, mass L n j ≤
      (q^(2^j-1 : ℕ) + ((2^j-1 : ℕ):ℝ)*ε) * mass L n 0 + mass L n k := by
  refine ((w ε u).and_eventually (room_all L k)).mono ?_
  rintro n ⟨c,s,v⟩
  have e : 2^j-1+1 = (2:ℕ)^j := Nat.sub_add_cancel (by exact Nat.one_le_pow _ _ (by decide))
  have r := v k le_rfl
  have a : 4 ≤ height L n k := s.trans (Nat.le_mul_of_pos_left _ (by positivity))
  have b : height L n j ≤ height L n k :=
    Nat.mul_le_mul_right _ (Nat.pow_le_pow_right (by decide) jk)
  have d := Radius.finite (N:=side L n) (B:=L.B n+1) (L.β n) rfl s
    (a:=height L n k) (by omega) pos.le lt.le u.le c (2^j-1)
    (by rw [e]; exact b)
  rw [e] at d
  rw [scale_eq,scale_eq,scale_eq,show height L n 0 = step L n by simp [Shear.Probe.height]]
  unfold Shear.Probe.height at d
  unfold unitLag Shear.Probe.height
  linarith only [mul_le_mul_of_nonneg_left d
    (mul_nonneg (sq_nonneg (L.Z n)) (sq_nonneg (L.β n)))]

include g ok live pos lt w in
theorem transfer (j k : ℕ) (jk : j ≤ k) {ε : ℝ} (u : 0 < ε) :
    (p.u (R j)).V ≤ (q^(2^j-1 : ℕ) + ((2^j-1 : ℕ):ℝ)*ε) * (p.u 1).V +
      (p.u (R k)).V := by
  let C := q^(2^j-1 : ℕ) + ((2^j-1 : ℕ):ℝ)*ε
  let W := Recovery.scale p L (Circle.localBlock L)
  have a := (Recovery.normalize (still p) origin L _ (point_grids p L _ g)
    (by rwa [point_value p one_pos])).1
  have t (d : ℕ) : Tendsto (fun n => W n * mass L n d) atTop (𝓝 (p.u (R d)).V) :=
    Recovery.dyadic p L _ g ok (Circle.reversal L) live d
  have z := t 0
  rw [show R 0 = 1 by simp [R]] at z
  by_contra! bad
  have f := ((z.const_mul C).add (t k)).eventually_lt (t j) bad
  obtain ⟨n,r,h,b⟩ := ((compare_lags L pos lt w j k jk u).and_eventually (a.and f)).exists
  have e : 0 ≤ W n := (div_pos live h).le
  change C * (W n * mass L n 0) + W n * mass L n k < W n * mass L n j at b
  unfold C at b
  linarith only [b,mul_le_mul_of_nonneg_left r e]

#print axioms scale_eq
#print axioms compare_lags
#print axioms transfer
end ObliqueWilson.Time.Staple.Radius
