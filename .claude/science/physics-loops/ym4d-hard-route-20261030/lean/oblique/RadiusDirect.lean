import RadiusOrbit

/-! Use the deterministic ratio bound to remove the density
weight without any additive error or bound on the number
of sites. The same estimate applies to unbounded families
of continuous observables. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Spatial
open Response.Screen
variable (p : Face N) (i : Move)

variable (A : Region N) (v : Obs G N) (hn : 2 ≤ N)
include hn

theorem direct :
    Q β (responseAt β p i A v) ≤ (1+limitAt β) * charge β p i A v := by
  let μ := law G N β
  let g := responseAt β p i A v
  let y := damped β p i A v
  have t : (∫ U, g U * g U ∂μ) ≤ ∫ U, (1+limitAt β)*(g U * y U) ∂μ := by
    apply integral_mono (mul_int μ g g) ((mul_int μ g y).const_mul _)
    intro U
    have r : densityAt β p i A U ≤ limitAt β :=
      Information.Junction.le_given ct β _ _ (Spatial.ceiling β p i hn) _
    change g U * g U ≤ (1+limitAt β) * (g U * (g U / (1+densityAt β p i A U)))
    rw [← mul_div_assoc,← mul_div_assoc,le_div_iff₀ (den_pos β p i A U),mul_comm _ (1+_)]
    exact mul_le_mul_of_nonneg_right (by linarith only [r]) (mul_self_nonneg _)
  rw [integral_const_mul] at t
  exact t

theorem Schedule.cost {j : ℕ} (s : Schedule N j) :
    s.energy β v ≤ 4*(1+limitAt β) * Sweep.innovation β j v := by
  have t := sum_le_sum (s:=s.D) fun p _ => direct β p (s.move p) (s.A p) v hn
  rw [← mul_sum] at t
  have u : 0 < 1+limitAt β := by unfold limitAt; positivity
  refine t.trans ?_
  change (1+limitAt β)*s.weighted β v ≤ _
  linarith only [mul_le_mul_of_nonneg_left (s.exposure β v hn) u.le]

theorem Quiet.energy {a j : ℕ} {r δ : ℝ} (h : Quiet β a j r δ v) (s : Schedule N j) :
    s.energy β v < 4*(1+limitAt β)*r * (Sweep.spread β a v-δ) := by
  rw [mul_assoc _ r]
  exact (s.cost β v hn).trans_lt (mul_lt_mul_of_pos_left h.2.2.2.2
    (by unfold limitAt; positivity))

#print axioms direct
#print axioms Schedule.cost
#print axioms Quiet.energy
end Spatial
end ObliqueWilson.Time.Staple.Radius
