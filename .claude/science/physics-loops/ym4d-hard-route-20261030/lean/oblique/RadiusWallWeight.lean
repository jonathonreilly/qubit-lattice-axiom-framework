import RadiusWallPrice

/-! Only the selected crossing slots enter the comparison between the full and reduced densities. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Surface
open Overlap.Two Ward LinkMirror

open Seam
variable {B : ℕ} (per : N = 2*B) (bp : 0 ≤ β) {K : ℝ} (bk : β ≤ K)

def factor (K : ℝ) := Real.exp (1408*K)

include per bp
theorem density_cont : Continuous (fixedDensity (N:=N) β B) := by
  have r := reduced_rp β per bp (slots N)
  rw [← restored β per (slots N)]
  exact (extend_rp β _ (selected_upper per (slots N)) r bp).c

include bk
theorem density (U : Field G N) :
    fixedDensity β B U ≤ factor K * reduced β B (slots N) U ∧
    reduced β B (slots N) U ≤ factor K * fixedDensity β B U := by
  let t := -β * coupling (selected B (slots N)) U
  have a : |t| ≤ 1408*K := by
    unfold t
    rw [abs_mul,abs_neg,abs_of_nonneg bp,mul_comm]
    exact mul_le_mul ((kernel_bound B (slots N) U).trans
      (by exact_mod_cast count_slots (N:=N))) bk bp (by norm_num)
  have p : 0 ≤ fixedDensity β B U := (Real.exp_pos _).le
  rw [Seam.ratio β per]
  constructor
  · rw [← mul_assoc, factor,← Real.exp_add]
    exact le_mul_of_one_le_left p (Real.one_le_exp (by linarith only [(abs_le.mp a).1]))
  exact mul_le_mul_of_nonneg_right (Real.exp_le_exp.mpr (abs_le.mp a).2) p

theorem mass_top (size : 4 ≤ B) :
    total (reduced β B (slots N)) ≤ factor K * Split.Z G N β := by
  rw [← full_mass β per size,Seam.total,Seam.total,← integral_const_mul]
  exact integral_mono ((reduced_rp β per bp (slots N)).c.integrable_of_hasCompactSupport
    (HasCompactSupport.of_compactSpace _))
    (((density_cont β per bp).integrable_of_hasCompactSupport
      (HasCompactSupport.of_compactSpace _)).const_mul _) (fun U => (density β per bp bk U).2)

#print axioms density_cont
#print axioms density
#print axioms mass_top
end Surface
end ObliqueWilson.Time.Staple.Radius
