import ArmVolume

/-! On a sufficiently large sequence of boxes, the normalized
clover and spatial score have exactly the same finite limits at
all even separations away from the two boundaries. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

open Smear Probe Probe.LocalTime StressCharge Filter
open Probe.LocalTime.Recovery
variable (L : Mesh)
open Topology
variable (q : ℕ → ℕ) (w : Wide L q) (bp : ∀ᶠ n in atTop, 1 ≤ L.β n)

def shearValue (n d : ℕ) :=
  L.Z n ^ 2 * V (L.β n) (stress (L.β n) (side L n)) (2*d)

def planeValue (n d : ℕ) :=
  L.Z n ^ 2 * Columns.time (L.β n) (wallScore (L.β n) (2*q n+3) (side L n)) d

def Interior (d : ℕ → ℕ) : Prop :=
  ∀ᶠ n in atTop, 4 ≤ d n ∧ 4*d n ≤ L.B n + 1

theorem same_limit {x y e : ℕ → ℝ} {v : ℝ}
    (z : Tendsto e atTop (𝓝 0)) (h : ∀ᶠ n in atTop, 0 ≤ x n ∧ 0 ≤ y n ∧
       |Real.sqrt (x n) - Real.sqrt (y n)| ≤ e n) :
    Tendsto x atTop (𝓝 v) ↔ Tendsto y atTop (𝓝 v) := by
  have a : Tendsto (fun n => Real.sqrt (x n) - Real.sqrt (y n)) atTop (𝓝 0) := by
    have b := z.neg
    rw [neg_zero] at b
    exact tendsto_of_tendsto_of_tendsto_of_le_of_le' b z
      (h.mono fun _ k => (abs_le.mp k.2.2).1) (h.mono fun _ k => (abs_le.mp k.2.2).2)
  constructor
  · intro hx
    have p := ge_of_tendsto hx (h.mono fun _ k => k.1)
    have b := (hx.sqrt.sub a).pow 2
    rw [sub_zero,Real.sq_sqrt p] at b
    apply b.congr'
    filter_upwards [h] with n k
    simp only [sub_sub_cancel,Real.sq_sqrt k.2.1]
  intro hy
  have p := ge_of_tendsto hy (h.mono fun _ k => k.2.1)
  have b := (a.add hy.sqrt).pow 2
  rw [zero_add,Real.sq_sqrt p] at b
  apply b.congr'
  filter_upwards [h] with n k
  simp only [sub_add_cancel,Real.sq_sqrt k.1]

include w bp in
theorem limits {d : ℕ → ℕ} (t : Interior L d) (v : ℝ) :
    Tendsto (fun n => shearValue L n (d n)) atTop (𝓝 v) ↔
    Tendsto (fun n => planeValue L q n (d n)) atTop (𝓝 v) := by
  have b := w.2.sqrt.const_mul 3
  rw [Real.sqrt_zero,mul_zero] at b
  apply same_limit b
  filter_upwards [t,budgets L w bp] with n a k
  have p := positive_pair (L.β n) (B:=L.B n+1) (N:=side L n) rfl a.1 a.2 (2*q n+3)
  refine ⟨mul_nonneg (sq_nonneg _) p.1,mul_nonneg (sq_nonneg _) p.2,?_⟩
  have r := compare_at (L.β n) (B:=L.B n+1) (N:=side L n) rfl a.1 a.2 (L.bp n) k
  simp only [shearValue,planeValue,Real.sqrt_mul (sq_nonneg (L.Z n)),← mul_sub,abs_mul,
    abs_of_nonneg (Real.sqrt_nonneg _)]
  rw [mul_left_comm (3:ℝ)]
  exact mul_le_mul_of_nonneg_left r (Real.sqrt_nonneg _)

#print axioms same_limit
#print axioms limits
end Arm
end ObliqueWilson.Time.Shear.Ward
