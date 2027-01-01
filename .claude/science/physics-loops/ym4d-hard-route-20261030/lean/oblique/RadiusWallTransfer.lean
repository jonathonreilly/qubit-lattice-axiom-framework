import RadiusWallHeight

/-! A seam lower bound at the corrected insertion gives a lag-three lower bound for the original Wilson observable. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Surface
open Overlap.Two Ward LinkMirror

variable {B : ℕ} (per : N = 2*B) (size : 4 ≤ B)
  (bp : 0 ≤ β) {K : ℝ} (bk : β ≤ K)
include per size bp

theorem site_step :
    firstCost β N ^ 2 ≤ Q β (H β N) *
      (4 * β * bil β (rho (advance (clover N))) (H β N)) := by
  have w := site_cs β per (H_reads β per size) (H_advance β per size)
  rw [mixed β per size bp,theta_advance] at w
  have k : 0 ≤ 4 * β * bil β (rho (advance (clover N))) (H β N) := by
    rw [← mixed β per size bp]
    apply Wall.positive β per _ (advance (H β N)).continuous
    intro U V h
    exact H_advance β per size U V (fun x i a => h x i (Or.inl a.1))
  have z : bil β (theta 0 (H β N)) (H β N) ≤ Q β (H β N) := by
    rw [Columns.sym]
    exact (le_abs_self _).trans (Time.bound ct (su_symm 2 (by decide))
      (su_cyclic 2 (by decide)) β 0 _)
  exact w.trans (mul_le_mul_of_nonneg_right z k)

theorem link_step :
    bil β (rho (advance (clover N))) (H β N) ^ 2 ≤ firstCost β N * V β (clover N) 3 := by
  have e : bil β (rho (advance (clover N))) (advance (clover N)) = V β (clover N) 3 := by
    simpa only [advance,Nat.cast_one] using LinkMirror.entry β (Shear.odd (N:=N)) 1 1
  rw [← e]
  have h : reads B (advance (clover N)) := by
    simpa only [advance,Nat.cast_one] using moved_reads per (Shear.odd (N:=N)).1 (t:=1) le_rfl size
  exact link_cs β per size bp (project_gauge _) (moved_gauge Shear.gauge_invariant _)
    (H_reads β per size) h

include bk in
theorem transfer (p : 0 < firstCost β N) :
    firstCost β N ^ 3 ≤ cap K ^ 4 * (4*K)^2 * V β (clover N) 3 := by
  have k := site_step β per size bp
  have e := pow_le_pow_left₀ (sq_nonneg _) k 2
  rw [mul_pow,mul_pow] at e
  have r := e.trans (mul_le_mul_of_nonneg_left
    (mul_le_mul_of_nonneg_left (link_step β per size bp) (sq_nonneg _)) (sq_nonneg _))
  have u := pow_le_pow_left₀ (Columns.nonneg β (H β N)) (bounded β (by omega) bp bk) 2
  have v := pow_le_pow_left₀ (by positivity : 0 ≤ 4*β)
    (mul_le_mul_of_nonneg_left bk (by norm_num : (0:ℝ) ≤ 4)) 2
  have l : 0 ≤ V β (clover N) 3 :=
    odd_sign β per bp Shear.gauge_invariant Shear.odd (i:=1) le_rfl size
  have t := mul_le_mul u (mul_le_mul_of_nonneg_right v (mul_nonneg p.le l))
    (mul_nonneg (sq_nonneg _) (mul_nonneg p.le l)) (sq_nonneg _)
  apply le_of_mul_le_mul_right _ p
  linarith only [r.trans t]

#print axioms site_step
#print axioms link_step
#print axioms transfer
end Surface
end ObliqueWilson.Time.Staple.Radius
