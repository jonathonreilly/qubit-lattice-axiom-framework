import RadiusWallWeight

/-! Restoring the seam on the corrected product and on spatial even moments. -/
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
variable {B : ℕ} (per : N = 2*B) (size : 4 ≤ B)
include per size

theorem charge_H :
    Seam.energy (fixedDensity β B) (H β N) = firstCost β N * Split.Z G N β := by
  have e : (∫ U, H β N U * H β N (LinkMirror.J U) ∂law G N β) = firstCost β N := rfl
  rw [law_int ct,density_fix (f:=H β N) β per (by omega) (project_gauge _) (H_reads β per size)] at e
  exact (div_eq_iff (Information.Z_pos G ct N β).ne').mp e

theorem even_weight (k : ℕ) :
    Seam.moment (fixedDensity β B) (fun U : Field G N => (contrast U ^ k)^2) =
      Q β (power N k) * Split.Z G N β := by
  have c := (contrast_cont (N:=N)).pow k
  have r := fix_int (F:=fun U : Field G N => weight β U * (contrast U ^ k)^2)
    per (by omega) ((weight_cont ct β).mul (c.pow 2))
    (by intro g U; simp only [weight,action,gauge_face (su_cyclic 2 (by decide)),gauge_contrast])
  have e : (∫ U : Field G N, (contrast U ^ k)^2 ∂law G N β) = Q β (power N k) := by
    simp only [sq]; rfl
  have h := (charged per size 1).upper.h
  have m (U : Field G N) : contrast (fixLinks B U) = contrast U := by
    simpa only [pow_one] using ignored per h U
  rw [law_int ct,r] at e
  simp_rw [m] at e
  exact (div_eq_iff (Information.Z_pos G ct N β).ne').mp e

def signalMoment (β : ℝ) (B N k : ℕ) [NeZero N] :=
  Seam.moment (reduced β B (slots N)) (fun U => contrast U ^ (2*k+1) * H β N U)

theorem price_bound (bp : 0 ≤ β) {K : ℝ} (bk : β ≤ K) (k : ℕ) :
    TraceApprox.coeff β (4*(2*k+1)) * signalMoment β B N k ^ 2 ≤
      (factor K * Split.Z G N β * fee ^ (2*k+1)) * (firstCost β N * Split.Z G N β) := by
  have a : Upper B (H β N) := ⟨(H β N).continuous,H_reads β per size⟩
  have r := Price.reflected β (selected_upper per (slots N)) (charged per size (2*k+1))
    (reduced_rp β per bp (slots N)) bp a
  rw [restored β per,charge_H β per size] at r
  have l : 0 ≤ firstCost β N :=
    LinkMirror.positive β per (by omega) bp (project_gauge _) (H_reads β per size)
  exact r.trans (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right
    (mass_top β per bp bk size) (pow_nonneg fee_pos.le _))
    (mul_nonneg l (Information.Z_pos G ct N β).le))

#print axioms charge_H
#print axioms even_weight
#print axioms price_bound
end Surface
end ObliqueWilson.Time.Staple.Radius
