import WilsonResponseResidual
import WilsonResponseStep

/-! The remote single-visit hypothesis fails for the mark itself. -/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Response
open Overlap.Two Fold Wave

variable {N : ℕ} [NeZero N] (β : ℝ) (d : Step) (p : Face N)
attribute [local instance] countable prob

theorem floor (hn : 2 ≤ N) :
    loss β ≤ pair G β (0 : Site N) := by
  have h := two_points β hn (0 : Site N) 0 0
  simpa only [self β hn,zero_mul,zero_pow (show 2 ≠ 0 by decide),add_zero,sub_nonneg] using h

theorem remote_mark (D : Depth N) (h : 2 < D.r p.val.1) :
    outside p (stress 0) := by
  intro U V e
  rw [stress_eval,stress_eval]
  apply local_mark D
  intro y _ k
  rw [D.origin] at k
  apply e
  rintro rfl
  omega

theorem no_remote (hn : 2 ≤ N) (D : Depth N) (h : 2 < D.r p.val.1) :
    ¬ harmonic (choose β) p (stress 0) := by
  intro a
  have k := remote_mark p D h
  have w : test (law G N β) (stress 0) (deviation β (choose β) p (stress 0)) = 0 := by
    rw [test_deviation β _ p k,a,sub_self,map_zero]
  rw [mean_deviation β _ p k,stress_pair,sub_zero] at w
  have b : 0 < 1-(choose β).x := sub_pos.mpr (by
    change 1-1/scale β < 1
    exact sub_lt_self 1 (one_div_pos.mpr (scale_pos _)))
  have v : 0 < pair G β (0 : Site N) := (loss_pos β).trans_le (floor β hn)
  exact (mul_pos (mul_pos (by norm_num) b) v).ne' w

#print axioms floor
#print axioms remote_mark
#print axioms no_remote
end ObliqueWilson.Response
