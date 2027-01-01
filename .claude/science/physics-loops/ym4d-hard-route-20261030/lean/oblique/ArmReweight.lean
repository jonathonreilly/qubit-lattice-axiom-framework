import ArmResample

/-! Divide Haar averages of the weighted observable by the
original positive density. The ratios telescope and each
difference is centered for a Wilson resampling of a site pair. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

variable (D : Region N)

def mass (N : ℕ) [NeZero N] : Obs G N := ⟨Fold.weight β,weight_cont ct β⟩

theorem mass_pos (U : Field G N) : 0 < mass β N U := Real.exp_pos _

def stage (S : Finset (Site N)) (f : Obs G N) : Obs G N :=
  ⟨fun U => (keep D S).avg (mass β N * f) U / mass β N U,
    ((keep D S).avg (mass β N * f)).continuous.div
      (mass β N).continuous (fun U => (mass_pos β U).ne')⟩

theorem starting (f : Obs G N) : stage β D ∅ f = f := by
  have r : (keep D ∅).reads (mass β N * f) := by
    intro U V
    have a : (keep D ∅).join U V = U := by
      funext x
      exact if_pos ((kept_at D ∅ x).mpr (Or.inr (by simp)))
    exact congrArg (mass β N * f) a
  ext U
  change (keep D ∅).avg (mass β N * f) U / mass β N U = _
  rw [haar_fixed _ _ r,ContinuousMap.mul_apply,mul_div_cancel_left₀ _ (mass_pos β U).ne']

theorem reweighted (S : Finset (Site N)) (f : Obs G N) :
    mass β N * stage β D S f = (keep D S).avg (mass β N * f) := by
  ext U
  exact mul_div_cancel₀ _ (mass_pos β U).ne'

theorem wilson_step (f : Obs G N) (S : Finset (Site N)) (x : Site N) :
    (keep D {x}).given ct β (stage β D S f - stage β D (insert x S) f) = 0 := by
  let A := keep D {x}
  have a : (keep D (insert x S)).sub A := by
    intro y h
    rw [← singleton_union] at h
    exact ((intersection D {x} S y).mp h).1
  have b : A.reads ((keep D (insert x S)).avg (mass β N * f)) :=
    Region.reads_mono _ _ a (Region.reads_avg _ _)
  rw [map_sub,sub_eq_zero]
  ext U
  change A.avg (mass β N * stage β D S f) U / A.density ct β U =
    A.avg (mass β N * stage β D (insert x S) f) U / A.density ct β U
  rw [reweighted,reweighted,haar_fixed A _ b]
  exact congrArg (fun g : Obs G N => g U / A.density ct β U) (haar_step D S x _)

theorem ending (f : Obs G N) (e : D.given ct β f = 0) : stage β D univ f = 0 := by
  have a (u : Obs G N) : (keep D univ).avg u = D.avg u := by
    have r : (keep D univ).reads (D.avg u) :=
      D.reads_mono _ (retains D univ) (D.reads_avg u)
    have v : (keep D univ).sub D := by intro x h; simpa [kept_at] using h
    rw [← (keep D univ).tower D v u,haar_fixed _ _ r]
  ext U
  have v : D.avg (mass β N * f) U / D.density ct β U = 0 :=
    congrArg (fun g : Obs G N => g U) e
  have z := (div_eq_zero_iff.mp v).resolve_right (D.pos ct β U).ne'
  change (keep D univ).avg (mass β N * f) U / mass β N U = 0
  rw [a,z,zero_div]

#print axioms starting
#print axioms wilson_step
#print axioms ending
end Arm
end ObliqueWilson.Time.Shear.Ward
