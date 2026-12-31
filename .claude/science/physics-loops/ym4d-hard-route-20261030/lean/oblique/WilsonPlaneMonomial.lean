import WilsonPlaneApproximation

/-! A single coordinate word contributes a square to its degree
in the Gram expansion. The other degrees are nonnegative. -/
noncomputable section
open Finset
namespace ObliqueWilson.Time.TraceApprox
open Overlap.Two Response

def mono : List (Fin 4) → SU → ℝ
  | [], _ => 1
  | i::v, t => coord t i * mono v t

theorem mono_append (w v : List (Fin 4)) (t : SU) :
    mono (w++v) t = mono w t * mono v t := by
  induction w <;> simp_all [mono,mul_assoc]

variable (β : ℝ) {ι : Type} [Fintype ι] (x : ι → SU) (u : ι → ℝ)

theorem positive_quad (n : ℕ) : 0 ≤ quad x u n :=
  (sq_nonneg _).trans (diagonal x u n)

theorem one_degree (w : List (Fin 4)) :
    (∑ i, u i * mono w (x i))^2 ≤ quad x u w.length := by
  induction w generalizing u with
  | nil => exact (by simpa [mono,scalar] using diagonal x u 0)
  | cons j w ih =>
    rw [List.length_cons,expand]
    apply le_trans _ (single_le_sum (fun k _ => positive_quad x
      (fun i => u i * coord (x i) k) w.length) (mem_univ j))
    simpa only [mono,mul_assoc] using ih (fun i => u i * coord (x i) j)

def deviation (w : List (Fin 4)) :=
  (coeff β w.length)⁻¹ - 2*(∑ i, u i * mono w (x i)) +
    ∑ i, ∑ j, u i * u j * kernel β (x i) (x j)

theorem positive_deviation (bp : 0 < β) (w : List (Fin 4)) :
    0 ≤ deviation β x u w := by
  have a := sum_le_hasSum {w.length} (fun n _ => mul_nonneg
    (show 0 ≤ coeff β n by unfold coeff; positivity) (positive_quad x u n))
    (series_quad β x u)
  rw [sum_singleton] at a
  let z := ∑ i, u i * mono w (x i)
  let c := coeff β w.length
  have p : 0 < c := by unfold c coeff; positivity
  have s : c*z^2 ≤ ∑ i, ∑ j, u i * u j * kernel β (x i) (x j) :=
    (mul_le_mul_of_nonneg_left (one_degree x u w) p.le).trans a
  change 0 ≤ c⁻¹ - 2*z + _
  have d : 0 ≤ c⁻¹ - 2*z + c*z^2 := by
    apply nonneg_of_mul_nonneg_right _ p
    rw [mul_add,mul_sub,mul_inv_cancel₀ p.ne']
    linarith only [sq_nonneg (1-c*z)]
  exact d.trans (add_le_add le_rfl s)

#print axioms one_degree
#print axioms positive_deviation
end ObliqueWilson.Time.TraceApprox
