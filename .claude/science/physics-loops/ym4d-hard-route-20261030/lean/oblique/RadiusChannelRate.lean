import RadiusChannelConvex

/-! An exact shift bound for every signed test of the limiting clover channel. Rate zero needs no additional hypothesis. -/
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

variable {m : ℝ} (mp : 0 ≤ m) (pass : m = 0 ∨ late L m φ)
include mp pass
variable {ι : Type*} [Fintype ι] (c : ι → ℝ) {s : ι → ℝ}

variable (hs : ∀ i, 1/2 < s i)
include hs

theorem form_bound {t : ℝ} (ht : 0 ≤ t) :
    exp (t*m) * form c u s t ≤ ∑ i, ∑ j, |c i * c j| * exp m := by
  unfold form
  rw [mul_sum]
  refine sum_le_sum fun i _ => ?_
  rw [mul_sum]
  refine sum_le_sum fun j _ => ?_
  have a : 1+t < s i+s j+t := by linarith only [hs i,hs j]
  have e := range_limit L inc lim (show 1 < s i+s j+t by linarith)
  have z : exp (t*m) * u (s i+s j+t) ≤ exp m := by
    rcases pass with h|h
    · simpa [h] using e.2
    exact scalar_bound L inc lim h mp ht a
  rw [mul_left_comm]
  exact mul_le_mul (le_abs_self _) z (mul_nonneg (exp_pos _).le e.1) (abs_nonneg _)

theorem shift_bound {t h : ℝ} (ht : 0 ≤ t) (hh : 0 ≤ h) :
    exp (h*m) * form c u s (t+h) ≤ form c u s t := by
  have e := no_growth (fun r => exp (r*m) * form c u s r) _
    (fun _ p => form_bound L inc lim mp pass c hs p)
    (tilt_chord (F:=form c u s) m (fun _ a => (quadratic L c hs inc lim a a).1)
      (fun _ _ x y => (quadratic L c hs inc lim x y).2)) ht (le_add_of_nonneg_right hh)
  simp only [add_mul,exp_add,mul_assoc] at e
  exact le_of_mul_le_mul_left e (exp_pos (t*m))

omit hs in
theorem scalar_shift {t h : ℝ} (ht : 1 < t) (hh : 0 ≤ h) :
    exp (h*m) * u (t+h) ≤ u t := by
  have a := shift_bound L inc lim mp pass (fun _ : Fin 1 => 1) (s:=fun _ => t/2)
    (fun _ => by linarith) le_rfl hh
  simpa only [form,Fin.sum_univ_one,one_mul,zero_add,add_zero,add_halves] using a

#print axioms form_bound
#print axioms shift_bound
#print axioms scalar_shift
end Channel
end ObliqueWilson.Time.Staple.Radius
