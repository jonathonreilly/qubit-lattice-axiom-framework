import RadiusWallThird
import RadiusEarlyRetention

/-! Uniform positive lower bound on the ratio between neighboring lattice times, up to the other contact region. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Surface
open Overlap.Two Ward LinkMirror

open ReturnPath
variable {B : ℕ} (per : N = 2*B) (bp : 0 ≤ β)
include per bp in
theorem retain {d : ℕ} (lo : 2 ≤ d) (hi : d+8 ≤ N) :
    V β (clover N) (d+1) ^ 2 ≤ V β (clover N) d * V β (clover N) (d+2) ∧
    0 ≤ V β (clover N) (d+2) := by
  let i := d/2
  have l : 1 ≤ i := by unfold i; omega
  have m : i+1+3 ≤ B := by unfold i; omega
  rcases (show d = 2*i ∨ d = 2*i+1 by unfold i; omega) with a|a
  · have h := even_mid β per Shear.odd l (by omega) (j:=i+1) (by omega) m
    rw [show i+(i+1)=d+1 by omega,show 2*i=d by omega,show 2*(i+1)=d+2 by omega] at h
    exact ⟨h,by rw [show d+2=2*(i+1) by omega]; exact even_pos β per Shear.odd (by omega) m⟩
  have h := LinkMirror.link_mid β per bp Shear.gauge_invariant Shear.odd
    l (by omega) (j:=i+1) (by omega) m
  rw [show i+(i+1)+1=d+1 by omega,show 2*i+1=d by omega,show 2*(i+1)+1=d+2 by omega] at h
  exact ⟨h,by rw [show d+2=2*(i+1)+1 by omega]
              exact odd_sign β per bp Shear.gauge_invariant Shear.odd (by omega) m⟩

theorem lattice_floor {l K : ℝ} (lp : 0 < l) (kp : 0 < K) :
    ∃ r : ℝ, 0 < r ∧ r ≤ 1 ∧ ∀ {N : ℕ} [NeZero N] {B : ℕ} {β : ℝ}, N = 2*B →
      l ≤ β → β ≤ K → ∀ d : ℕ, 3 ≤ d → d+6 ≤ N →
      4 * r^(d-2) ≤ V β (clover N) d ∧
        r * V β (clover N) (d-1) ≤ V β (clover N) d := by
  obtain ⟨c,p,h⟩ := third lp kp
  let r := min 1 (c/4)
  have rp : 0 < r := by unfold r; positivity
  refine ⟨r,rp,min_le_left _ _,?_⟩
  intro N n B β per bl bk d a b
  induction d,a using Nat.le_induction with
  | base =>
    have k := h per (by omega) bl bk
    have g : 4*r ≤ c := by linarith only [show r ≤ c/4 from min_le_right _ _]
    exact ⟨by simpa using g.trans k,(mul_le_mul_of_nonneg_left
      (ceiling_all β (N:=N) _) rp.le).trans ((mul_comm r 4).le.trans (g.trans k))⟩
  | succ d lo ih =>
    obtain ⟨e,w⟩ := ih (by omega)
    have a : 0 < V β (clover N) d := lt_of_lt_of_le (by positivity) e
    obtain ⟨t,v⟩ := retain β per (lp.le.trans bl) (d:=d-1) (by omega) (by omega)
    rw [show d-1+1=d by omega,show d-1+2=d+1 by omega] at t
    rw [show d-1+2=d+1 by omega] at v
    have z : r * V β (clover N) d ≤ V β (clover N) (d+1) := by
      apply le_of_mul_le_mul_right _ a
      linarith only [mul_le_mul_of_nonneg_right w v,mul_le_mul_of_nonneg_left t rp.le]
    refine ⟨le_trans ?_ z,z⟩
    rw [show d+1-2=d-2+1 by omega,pow_succ,← mul_assoc,mul_comm _ r]
    exact mul_le_mul_of_nonneg_left e rp.le

#print axioms retain
#print axioms lattice_floor
end Surface
end ObliqueWilson.Time.Staple.Radius
