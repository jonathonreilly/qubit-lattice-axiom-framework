import RadiusResidualMass

/-! Transfer a uniform approximation by a finite trace series to the normalized boundary moments. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Seam
open LinkMirror Overlap.Two

open Local Tube
variable {B : ℕ} (per : N = 2*B) (size : 4 ≤ B)
variable {x : Site N} {a : Fin 4} {U V : Field G N}
  (bp : 0 ≤ β) (small : β ≤ 1/64000)

def series (β : ℝ) (n : ℕ) (U : Field G N) :=
  ∑ k ∈ range n, TraceApprox.coeff (-β) k * sheet U ^ k

def sampleTerm (β : ℝ) (B : ℕ) (k : ℕ) (U : Field G N) :=
  TraceApprox.coeff (-β) k * (reduced β B (marks N) U * (test k U * source U))

theorem term_integral (B : ℕ) (k : ℕ) :
    (∫ U, sampleTerm β B k U ∂base G N) / Split.Z G N β = termValue β B N k := by
  unfold sampleTerm termValue pairing moment
  rw [integral_const_mul,mul_div_assoc]

include per
theorem series_point {n : ℕ} {δ : ℝ} (U : Field G N)
    (e : |series β n U - Real.exp (-β * sheet U)| ≤ δ) :
    (∑ k ∈ range n, sampleTerm β B k U) ≤
      compensated β B U * seed U + 2 * δ * reduced β B (marks N) U := by
  have w : (∑ k ∈ range n, sampleTerm β B k U) =
      reduced β B (marks N) U * (seed U * series β n U) := by
    simp only [series,mul_sum]
    apply sum_congr rfl
    intro k _
    unfold sampleTerm test seed
    ring
  have a : |seed U * (series β n U - Real.exp (-β * sheet U))| ≤ 2 * δ := by
    rw [abs_mul]
    exact mul_le_mul (seed_bound U) e (abs_nonneg _) (by norm_num)
  have h := mul_le_mul_of_nonneg_left (abs_le.mp a).2 (reduced_nonneg β per U)
  rw [w,compensated]
  linarith only [h]

include size bp
theorem term_cont (k : ℕ) : Continuous (sampleTerm (N:=N) β B k) := by
  have c : Continuous (loopTrace (N:=N)) := ct.comp (plaquette_cont _ _ _ _)
  have a : Continuous (test (N:=N) k) := c.mul (sheet_cont.pow k)
  exact continuous_const.mul
    ((reduced_rp β per bp _).c.mul (a.mul (source_upper per size).c))

theorem series_sum {n : ℕ} {δ : ℝ}
    (e : ∀ U : Field G N, |series β n U - Real.exp (-β * sheet U)| ≤ δ) :
    (∑ k ∈ range n, termValue β B N k) ≤
      ((∫ U, compensated β B U * seed U ∂base G N) +
        2 * δ * total (reduced β B (marks N))) / Split.Z G N β := by
  have i {F : Fn N} (d : Continuous F) : Integrable F (base G N) :=
    d.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  have c := (reduced_rp β per bp (marks N)).c
  have j : Integrable (fun U => compensated β B U * seed U) (base G N) :=
    i ((compensated_cont β per bp).mul (seed_cont per size))
  have t (k : ℕ) (_ : k ∈ range n) := i (term_cont β per size bp k)
  simp_rw [← term_integral β B (N:=N)]
  rw [← Finset.sum_div,← integral_finsetSum _ t,total,← integral_const_mul,
    ← integral_add j ((i c).const_mul _)]
  exact div_le_div_of_nonneg_right (integral_mono (integrable_finsetSum _ t)
    (j.add ((i c).const_mul _)) (fun U => series_point β per U (e U)))
      (Information.Z_pos G ct N β).le


#print axioms term_integral
#print axioms series_point
#print axioms term_cont
#print axioms series_sum
end Seam
end ObliqueWilson.Time.Staple.Radius
