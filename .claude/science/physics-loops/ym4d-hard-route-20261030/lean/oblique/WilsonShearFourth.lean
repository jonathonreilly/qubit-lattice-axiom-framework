import WilsonShearSplit

/-! A reflection comparison for the fourth moment. The signed
square x |x| is again a valid function of the upper arm. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear
open Fold Wave Response Columns
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ)

namespace Wall
local notation "R" => Time.reflect (G:=G) (N:=N) 0
variable {B : ℕ}

theorem algebra (a b : ℝ) :
    (a-b)^4 + 32 * ((a*|a|)*(b*|b|)) ≤ 2*(a+b)^4 := by
  rw [show (a*|a|)*(b*|b|) = (a*b)*|a*b| by rw [abs_mul]; ring]
  rcases le_total 0 (a*b) with h|h
  · rw [abs_of_nonneg h]
    linarith only [sq_nonneg ((a-b)^2),mul_nonneg h (sq_nonneg (a-b))]
  rw [abs_of_nonpos h]
  linarith only [sq_nonneg ((a+b)^2 + 4*(a*b))]

omit [NeZero N] in
theorem rev_cont : Continuous R := by
  apply continuous_pi
  intro x
  apply continuous_pi
  intro i
  by_cases a : i = 2 <;> simp [Time.reflect,invert,perm,a] <;> fun_prop

theorem fourth (per : N = 2*B) {f : Field G N → ℝ} (h : reads B f) (cf : Continuous f) :
    (∫ U, (f U - f (R U))^4 ∂law G N β) ≤ 2 * ∫ U, (f U + f (R U))^4 ∂law G N β := by
  let g := fun U => f U * |f U|
  have cg : Continuous g := cf.mul cf.abs
  have k : reads B g := fun U V e => by simp only [g,h U V e]
  have v := positive β per k cg
  have ig : Integrable (fun U => g U * g (R U)) (law G N β) :=
    (cg.mul (cg.comp rev_cont)).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  have i : Integrable (fun U => (f U - f (R U))^4) (law G N β) :=
    ((cf.sub (cf.comp rev_cont)).pow 4).integrable_of_hasCompactSupport
      (HasCompactSupport.of_compactSpace _)
  have j : Integrable (fun U => (f U + f (R U))^4) (law G N β) :=
    ((cf.add (cf.comp rev_cont)).pow 4).integrable_of_hasCompactSupport
      (HasCompactSupport.of_compactSpace _)
  have e := integral_mono (i.add (ig.const_mul 32)) (j.const_mul 2)
    (show _ ≤ _ from fun U => algebra (f U) (f (R U)))
  simp only [Pi.add_apply] at e
  rw [integral_add i (ig.const_mul 32),integral_const_mul,integral_const_mul] at e
  linarith only [e,v]

#print axioms algebra
#print axioms fourth
end Wall
end ObliqueWilson.Time.Shear
