import RadiusMeetingMaximum

/-! A bounded exponential multiple of the scalar profile at arbitrarily late times yields the exact same shift rate for every quadratic form. -/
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
open Averages
variable {φ : ℕ → ℕ} {u : ℝ → ℝ} (inc : StrictMono φ) (lim : realizes L φ u)
include inc lim

variable {ι : Type*} [Fintype ι] (c : ι → ℝ) {s : ι → ℝ}

variable (hs : ∀ i, 1/2 < s i)
include hs

theorem form_cont (t : ℝ) (ht : 0 ≤ t) : ContinuousAt (form c u s) t := by
  change Tendsto _ _ _
  refine tendsto_finsetSum _ fun i _ => tendsto_finsetSum _ fun j _ => ?_
  have e := regular L inc lim (show 1 < s i+s j+t by linarith [hs i,hs j])
  exact (e.tendsto.comp (tendsto_id.const_add (s i+s j))).const_mul _

theorem form_late {m C : ℝ} (h : ∃ᶠ t : ℝ in atTop, exp (t*m) * u t ≤ C) :
    ∃ᶠ t : ℝ in atTop, exp (t*m) * form c u s t ≤ ∑ i, ∑ j, |c i*c j| * C := by
  refine (h.and_eventually (eventually_gt_atTop 1)).mono fun t w => ?_
  unfold form
  simp only [mul_sum]
  refine sum_le_sum fun i _ => sum_le_sum fun j _ => ?_
  have z : 1 < s i+s j+t := by linarith [hs i,hs j,w.2]
  have v := decreases L inc lim w.2 (show t ≤ s i+s j+t by linarith [hs i,hs j])
  rw [mul_left_comm]
  exact mul_le_mul (le_abs_self _)
    ((mul_le_mul_of_nonneg_left v (exp_pos _).le).trans w.1)
    (mul_nonneg (exp_pos _).le (range_limit L inc lim z).1) (abs_nonneg _)

theorem sparse_shift {m C : ℝ} (h : ∃ᶠ t : ℝ in atTop, exp (t*m) * u t ≤ C)
    {x y : ℝ} (p : 0 ≤ x) (q : 0 ≤ y) :
    exp (y*m) * form c u s (x+y) ≤ form c u s x := by
  have e := sparse_ceiling (F:=fun r => exp (r*m) * form c u s r)
    (fun t ht => (continuousAt_id.mul_const m).rexp.mul (form_cont L inc lim c hs t ht))
    (tilt_chord (F:=form c u s) m (fun _ a => (quadratic L c hs inc lim a a).1)
      (fun _ _ a b => (quadratic L c hs inc lim a b).2))
    (form_late L inc lim c hs h) p (le_add_of_nonneg_right q)
  simp only [add_mul,exp_add,mul_assoc] at e
  exact le_of_mul_le_mul_left e (exp_pos _)

#print axioms form_cont
#print axioms form_late
#print axioms sparse_shift
end Channel
end ObliqueWilson.Time.Staple.Radius
