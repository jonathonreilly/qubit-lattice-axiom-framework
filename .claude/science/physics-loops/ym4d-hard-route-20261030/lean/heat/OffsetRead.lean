import OffsetAngle

/-!
The ratio of two fixed transverse offsets reads the spectral edge.
All limits here are in the normal displacement, after the physical
pair readings at fixed displacements have been identified.
-/
noncomputable section
open Filter Topology MeasureTheory Real FaceRay FaceEdge
namespace Offset

variable {d m : ℝ} {α : Type*} [MeasurableSpace α] (p : Data α)

def quotient (d j : ℝ) := V p d 2 j / V p d 1 j

theorem step (d : ℝ) :
    Tendsto (fun j => j * (rad d 2 j - rad d 1 j)) atTop (𝓝 (9/2*d)) := by
  have b := (tendsto_const_nhds (x := 9*d)).div
    ((relative 1 2).add (relative 1 1)) (by norm_num)
  rw [show 9*d/(1+1) = 9/2*d by ring] at b
  apply b.congr'
  filter_upwards [eventually_gt_atTop 0] with j hj
  have u := sq_sqrt (show 0 ≤ j^2+3*(2:ℝ)^2 by positivity)
  have v := sq_sqrt (show 0 ≤ j^2+3*(1:ℝ)^2 by positivity)
  unfold rad
  rw [Pi.div_apply, div_eq_iff (by positivity)]
  field_simp
  simp only [one_pow,mul_one] at v
  linarith only [congrArg (fun x => d*x) u,congrArg (fun x => d*x) v]

theorem ratio (h : Live p) (hd : 0 < d) (lim : Tendsto (mean p) atTop (𝓝 m)) :
    Tendsto (quotient p d) atTop (𝓝 1) ∧
    Tendsto (fun j => j * (1-quotient p d j)) atTop (𝓝 (9/2*d*m)) := by
  have up := (step d).mul (lim.comp (grow hd 1))
  have lo := (step d).mul (lim.comp (grow hd 2))
  have e : ∀ᶠ j : ℝ in atTop,
      j*(rad d 2 j-rad d 1 j)*mean p (rad d 2 j)*quotient p d j ≤ j*(1-quotient p d j) ∧
      j*(1-quotient p d j) ≤ j*(rad d 2 j-rad d 1 j)*mean p (rad d 1 j) ∧
      quotient p d j ≤ 1 := by
    filter_upwards [eventually_gt_atTop 0] with j hj
    have a := rad_pos hd 1 hj
    have b := rad_pos hd 2 hj
    obtain ⟨x,y⟩ := secant p h a b
    have mn : 0 ≤ mean p (rad d 2 j) :=
      edge_le p h b (ae_of_all _ p.law.positive)
    have r : rad d 1 j ≤ rad d 2 j := by unfold rad; gcongr; norm_num
    have non := mul_nonneg (mul_nonneg (sub_nonneg.mpr r) mn)
      (div_nonneg (h _ b).le (h _ a).le)
    unfold quotient V
    refine ⟨?_,?_,sub_nonneg.mp (non.trans x)⟩
    · linarith only [mul_le_mul_of_nonneg_left x hj.le]
    · linarith only [mul_le_mul_of_nonneg_left y hj.le]
  have conv : Tendsto (quotient p d) atTop (𝓝 1) := by
    have bot := ((tendsto_inv_atTop_zero (𝕜 := ℝ)).mul up).const_sub 1
    rw [zero_mul,sub_zero] at bot
    apply tendsto_of_tendsto_of_tendsto_of_le_of_le' bot tendsto_const_nhds _
      (e.mono fun _ a => a.2.2)
    filter_upwards [e,eventually_gt_atTop 0] with j hj pos
    have t := mul_le_mul_of_nonneg_left hj.2.1 (inv_nonneg.mpr pos.le)
    rw [inv_mul_cancel_left₀ pos.ne'] at t
    exact sub_le_comm.mp t
  have bot := lo.mul conv
  rw [mul_one] at bot
  exact ⟨conv,tendsto_of_tendsto_of_tendsto_of_le_of_le' bot up
    (e.mono fun _ a => a.1) (e.mono fun _ a => a.2.1)⟩

def read (d j : ℝ) := j * (corr p d 2 j - corr p d 1 j) / (-corr p d 1 j)

theorem offset_limit (h : Live p) (hd : 0 < d) (lim : Tendsto (mean p) atTop (𝓝 m)) :
    (∀ᶠ j in atTop, corr p d 1 j < 0) ∧
    Tendsto (read p d) atTop (𝓝 (15/2*d*m)) := by
  obtain ⟨r,v⟩ := ratio p h hd lim
  have one := angular p h hd (a := 1) (by norm_num) lim
  have two := angular p h hd (a := 2) (by norm_num) lim
  have den := ((tendsto_inv_atTop_zero (𝕜 := ℝ)).mul one).const_sub 1
  rw [zero_mul,sub_zero] at den
  have e : ∀ᶠ j in atTop, corr p d 1 j < 0 := by
    filter_upwards [den.eventually (lt_mem_nhds one_pos),eventually_gt_atTop 0] with j hj pos
    have v1 : 0 < V p d 1 j := h _ (rad_pos hd 1 pos)
    change 0 < 1 - j⁻¹ * (j * (1+corr p d 1 j/V p d 1 j)) at hj
    rw [inv_mul_cancel_left₀ pos.ne'] at hj
    have l := (div_lt_iff₀ v1).mp (show corr p d 1 j/V p d 1 j < 0 by linarith)
    simpa using l
  have result := ((v.add (r.mul two)).sub one).div den one_ne_zero
  rw [show (9/2*d*m + 1*(2^2*d*m) - 1^2*d*m)/1 = 15/2*d*m by ring] at result
  refine ⟨e,result.congr' ?_⟩
  filter_upwards [e,eventually_gt_atTop 0] with j hj pos
  have v1 : 0 < V p d 1 j := h _ (rad_pos hd 1 pos)
  have v2 : 0 < V p d 2 j := h _ (rad_pos hd 2 pos)
  unfold read quotient change
  rw [Pi.div_apply,inv_mul_cancel_left₀ pos.ne',show 1-(1+corr p d 1 j/V p d 1 j) =
      -corr p d 1 j/V p d 1 j by ring]
  field_simp
  ring

#print axioms step
#print axioms ratio
#print axioms offset_limit
end Offset
