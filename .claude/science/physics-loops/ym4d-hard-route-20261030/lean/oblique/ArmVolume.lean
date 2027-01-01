import ArmMean

/-! At each fixed coupling the score allowance tends to zero
with the spatial radius. Choose larger boxes before asserting
anything about matching on the resulting new Wilson measures. -/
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

theorem vanishes (b : ℝ) :
    Tendsto (fun q : ℕ => cost b q) atTop (𝓝 0) := by
  have a : Tendsto (fun q : ℕ => 110592 * b / (q:ℝ)) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop tendsto_natCast_atTop_atTop
  simpa only [cost,Tangent.price,Real.sqrt_zero,mul_zero,zero_mul] using
    (((a.sqrt.const_mul 51360).const_mul 32).mul_const (b^2))

def enlarge (q : ℕ → ℕ) : Mesh where
  B n := L.B n + 2*q n + 10
  β := L.β
  a := L.a
  Z := L.Z
  t := L.t
  bp := L.bp
  pos := L.pos
  fine := L.fine
  scale := L.scale
  fits r h := by
    filter_upwards [L.fits r h] with n k
    exact ⟨k.1,by have := k.2; omega⟩

theorem aligned_enlarge (q : ℕ → ℕ) (h : Probe.LocalTime.Aligned L) :
    Probe.LocalTime.Aligned (enlarge L q) := h

def Wide (q : ℕ → ℕ) : Prop :=
  (∀ n, 3 ≤ q n ∧ 2*q n+3 < side L n) ∧
  Tendsto (fun n => L.Z n ^ 2 * cost (L.β n) (q n)) atTop (𝓝 0)

theorem exists_wide : ∃ q, Wide (enlarge L q) q := by
  let ε := fun n : ℕ => 1 / ((n:ℝ) + 1)
  have a (n : ℕ) : ∃ q : ℕ, 3 ≤ q ∧ L.Z n ^ 2 * cost (L.β n) q < ε n := by
    have b := (vanishes (L.β n)).const_mul (L.Z n ^ 2)
    rw [mul_zero] at b
    exact ((eventually_ge_atTop 3).and
      (b.eventually (gt_mem_nhds (show 0 < ε n by unfold ε; positivity)))).exists
  choose q h using a
  refine ⟨q,fun n => ⟨(h n).1,?_⟩,?_⟩
  · change 2*q n+3 < 2*(L.B n + 2*q n + 10 + 1)
    omega
  have z : Tendsto ε atTop (𝓝 0) :=
    tendsto_one_div_add_atTop_nhds_zero_nat
  exact tendsto_of_tendsto_of_tendsto_of_le_of_le tendsto_const_nhds z
    (fun n => mul_nonneg (sq_nonneg _) (paid _ _)) (fun n => (h n).2.le)

variable {q : ℕ → ℕ} (w : Wide L q) (bp : ∀ᶠ n in atTop, 1 ≤ L.β n)
include w bp in
theorem budgets : ∀ᶠ n in atTop,
    Budget (L.β n) (side L n) (2*q n+3) (cost (L.β n) (q n)) := by
  filter_upwards [bp,L.fits 1 one_pos] with n b t
  exact explicit_budget (L.β n) (B:=L.B n+1) rfl (by omega) b (w.1 n).1 (w.1 n).2

#print axioms vanishes
#print axioms aligned_enlarge
#print axioms exists_wide
#print axioms budgets
end Arm
end ObliqueWilson.Time.Shear.Ward
