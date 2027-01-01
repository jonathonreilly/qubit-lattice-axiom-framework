import RadiusReach

/-! Recover every fixed integer lag on the original clock
from sparse short rows on their own clocks. The choice of order
precedes the mesh limit. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Drift

open Shear.Smear Shear.Probe Shear.Probe.LocalTime StressCharge Filter Topology
open Shear.Probe.LocalTime.Recovery Shear.Ward.Arm Shear.Ward.Arm.Distant
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α) (L : Mesh) (X : Block L)


variable {a b : ℕ → ℕ} {v : ℝ} {j k : ℕ}
variable {l : ℕ → ℕ}

variable (rev : Recovery.Symmetric L X) (g : Thin p L X) (live : 0 < (p.u 1).V)

include g live in
theorem reference : ∀ᶠ n in atTop, 0 < lag L X n 1 := by
  obtain ⟨_,_,_,h⟩ := (g 1 le_rfl).exists
  exact (normalize p L X live h).1

include rev g live in
theorem recover (k : ℕ) :
    Tendsto (fun n => Recovery.scale p L X n * lag L X n (k+1)) atTop
      (𝓝 (p.u (k+1)).V) := by
  have good := reference p L X g live
  have eq : ∀ᶠ n in atTop, Recovery.scale p L X n * lag L X n 1 = (p.u 1).V :=
    good.mono fun _ e => div_mul_cancel₀ _ e.ne'
  rcases Nat.eq_zero_or_pos k with rfl|hk
  · simpa using (tendsto_const_nhds (x:=(p.u 1).V)).congr' (eq.mono fun _ e => e.symm)
  refine Metric.tendsto_nhds.mpr fun ε ep => ?_
  obtain ⟨J,hJ,u⟩ := Recovery.allowance p k (p.u 1).V (half_pos ep)
  obtain ⟨j,⟨l,loc,grid⟩,fit,small⟩ := ((g k hk).and_eventually u).exists
  obtain ⟨x,y⟩ := limits p L X live grid hk
  have hp := zero_lt_one.trans_le hJ
  have rp := R_pos j
  let D := Recovery.data (still p) origin j
  have enough : Recovery.cost j k J * Recovery.second D + (p.u 1).V/J +
      |Recovery.estimate j k D - (p.u (k+1)).V| < ε/2 := by
    rw [abs_sub_comm,← point_value p (by positivity : 0 < (k:ℝ)+1)]
    exact lt_of_le_of_lt (add_le_add (add_le_add_left
      (mul_le_mul_of_nonneg_left (diff_bound (still p) origin j)
        (by unfold Recovery.cost; positivity)) _) (heat_bound (still p) origin fit)) small
  have a := ((x.const_mul (Recovery.cost j k J)).add_const ((p.u 1).V/J)).add
    (y.sub_const (p.u (k+1)).V).abs
  have v := units L (k+1)
  rw [Nat.cast_add,Nat.cast_one] at v
  have z := retime p L X live good rev v (placed L loc k) (by exact_mod_cast
    (show 1 < k+1 by omega)) (half_pos ep)
  filter_upwards [good,eq,z,finite L X rev loc hJ hk fit,a.eventually (gt_mem_nhds enough)]
    with n h e d w b
  rw [Real.dist_eq]
  have c := div_pos live h
  let s := Recovery.scale p L X n
  have t : 0 < s := c
  have q : |s * atHeight L X n (reach L l j k n) - (p.u (k+1)).V| < ε/2 := by
    apply lt_of_le_of_lt _ b
    apply (abs_sub_le _ (s * Recovery.estimate j k (row L X l n)) _).trans
    refine add_le_add ?_ le_rfl
    rw [← mul_sub,abs_mul,abs_of_pos t]
    change s * lag L X n 1 = _ at e
    rw [show (p.u 1).V/J = (1/J)*(p.u 1).V by ring]
    linarith only [mul_le_mul_of_nonneg_left w t.le,congrArg (fun x => (1/J)*x) e]
  apply lt_of_le_of_lt (abs_sub_le _ (s * atHeight L X n (reach L l j k n)) _)
  exact (add_lt_add d q).trans_eq (add_halves ε)

#print axioms reference
#print axioms recover
end Drift
end ObliqueWilson.Time.Staple.Radius
