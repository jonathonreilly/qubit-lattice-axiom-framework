import RadiusFaceExponential

/-! An exponential moment class closed under signed averages. Extract a tail bound with a fixed shift. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Board
open Columns
variable {B : ℕ}

def ExpBound (f : Field G N → ℝ) :=
  Continuous f ∧ (∫ U, Real.exp |f U| ∂law G N β) ≤ Real.exp 3500

theorem exp_midpoint (x y : ℝ) :
    Real.exp |(x+y)/2| ≤ (Real.exp |x| + Real.exp |y|)/2 := by
  have p : |(x+y)/2| ≤ |x|/2 + |y|/2 := by
    rw [abs_div,abs_of_pos (by norm_num : (0:ℝ) < 2)]
    linarith only [abs_add_le x y]
  refine (Real.exp_le_exp.mpr p).trans ?_
  have h := sq_nonneg (Real.exp (|x|/2) - Real.exp (|y|/2))
  rw [sub_sq,sq,sq,← Real.exp_add,← Real.exp_add,add_halves,add_halves] at h
  rw [Real.exp_add]
  linarith only [h]

variable {β} {f g : Field G N → ℝ}

theorem ExpBound.integrable (a : ExpBound β f) :
    Integrable (fun U => Real.exp |f U|) (law G N β) :=
  (Real.continuous_exp.comp a.1.abs).integrable_of_hasCompactSupport
    (HasCompactSupport.of_compactSpace _)

theorem ExpBound.neg (a : ExpBound β f) : ExpBound β (fun U => - f U) :=
  ⟨a.1.neg,by simpa only [abs_neg] using a.2⟩

theorem ExpBound.mid (a : ExpBound β f) (b : ExpBound β g) :
    ExpBound β (fun U => (f U + g U)/2) := by
  have c := (a.1.add b.1).div_const (2:ℝ)
  refine ⟨c,?_⟩
  have h := integral_mono
    ((Real.continuous_exp.comp c.abs).integrable_of_hasCompactSupport
      (HasCompactSupport.of_compactSpace _))
    ((a.integrable.add b.integrable).div_const 2)
    (fun U => exp_midpoint (f U) (g U))
  simp only [Pi.add_apply] at h
  rw [integral_div,integral_add a.integrable b.integrable] at h
  exact h.trans (by linarith only [a.2,b.2])

theorem ExpBound.tail (a : ExpBound β f) (t : ℝ) :
    (law G N β).real {U | t ≤ |f U|} ≤ Real.exp (3500-t) := by
  have k := mul_meas_ge_le_integral_of_nonneg (ae_of_all _ (fun _ => (Real.exp_pos _).le))
    a.integrable (Real.exp t)
  simp only [Real.exp_le_exp] at k
  rw [Real.exp_sub,le_div_iff₀ (Real.exp_pos _),mul_comm]
  exact k.trans a.2

#print axioms exp_midpoint
#print axioms ExpBound.integrable
#print axioms ExpBound.neg
#print axioms ExpBound.mid
#print axioms ExpBound.tail
end Board
end ObliqueWilson.Time.Staple.Radius
