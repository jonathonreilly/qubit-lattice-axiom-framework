import RadiusChannelLate

/-! The finite drop gives an exponential bound on the limiting profile. Only a single pair of lags has to pass for each requested lower cutoff. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Channel
open Shear.Smear Shear.Probe Shear.Probe.LocalTime Filter Topology
variable (L : Mesh)

open Real

theorem grid_clock (j : ℕ) :
    Averages.AtTime L (fun n => grid L n j) (j+1) := by
  have a := (L.scale 1 one_pos).const_mul ((j:ℝ)+1)
  rw [mul_one] at a
  apply a.congr'
  exact .of_forall fun n => by simp only [grid,base]; push_cast; ring

open Averages
variable {φ : ℕ → ℕ} {u : ℝ → ℝ} (inc : StrictMono φ) (lim : realizes L φ u)
include inc lim

variable {m : ℝ} (pass : late L m φ)
include pass

theorem integers {j : ℕ} (p : 1 < (j:ℝ)+1) : exp (j*m) * u (j+1) ≤ 1 := by
  have w := (lim _ p _ (grid_clock L j)).const_mul (exp (j*m))
  apply le_of_tendsto_of_tendsto_of_frequently w tendsto_const_nhds
  refine ((pass j).and_eventually (inc.tendsto_atTop.eventually (L.fits 1 one_pos))).mono ?_
  rintro n ⟨⟨k,jk,h⟩,v⟩
  exact grid_bound L m (le_trans (by decide) v.1) h jk

theorem scalar_bound (mp : 0 ≤ m) {t r : ℝ} (ht : 0 ≤ t) (hr : 1+t < r) :
    exp (t*m) * u r ≤ exp m := by
  let j : ℕ := ⌊t⌋₊
  have l : (j:ℝ) ≤ t := Nat.floor_le ht
  have b : t < (j:ℝ)+1 := Nat.lt_floor_add_one t
  have h : exp (j*m) * u r ≤ 1 := by
    by_cases z : j = 0
    · simpa [z] using (range_limit L inc lim (by linarith : 1 < r)).2
    have d : 0 < (j:ℝ) := by positivity
    exact (mul_le_mul_of_nonneg_left (decreases L inc lim (show 1 < (j:ℝ)+1 by linarith)
      (show (j:ℝ)+1 ≤ r by linarith)) (exp_pos _).le).trans (integers L inc lim pass (by linarith))
  have k := mul_le_mul_of_nonneg_left h (exp_pos m).le
  rw [← mul_assoc,← exp_add,mul_one] at k
  apply le_trans _ k
  exact mul_le_mul_of_nonneg_right (exp_le_exp.mpr
    (by linarith only [mul_le_mul_of_nonneg_right b.le mp]))
    (range_limit L inc lim (by linarith : 1 < r)).1

#print axioms grid_clock
#print axioms integers
#print axioms scalar_bound
end Channel
end ObliqueWilson.Time.Staple.Radius
