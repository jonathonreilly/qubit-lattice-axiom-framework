import Thermal.CollarSieve

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {o : Fin (N 0)} {E : Finset (Site N)} {r d i : ℕ} {β w m : ℝ}
variable {f g : Config N → ℝ}

def collarPair (β : ℝ) (E : Finset (Site N)) (U : Config N) (f g : Config N → ℝ)
    (z : Config N × Config N) := collarWeight β E U f z.1 * collarWeight β E U g z.2

theorem collar_pair_integral (β : ℝ) (E : Finset (Site N)) (U : Config N)
    (f g : Config N → ℝ) :
    (∫ z, collarPair β E U f g z ∂twinHaar N) =
      ribbonIntegral β E f U * ribbonIntegral β E g U := by
  unfold collarPair twinHaar
  rw [integral_prod_mul]
  rfl

theorem collar_pair_int (β : ℝ) (E : Finset (Site N)) (U : Config N)
    (cf : Continuous f) (cg : Continuous g) : Integrable (collarPair β E U f g) (twinHaar N) :=
  ribbon_int (collar_pair_cont β E U cf cg)

def collarTop (β w : ℝ) (E : Finset (Site N)) (o : Fin (N 0)) (r d : ℕ)
    (U : Config N) (f g : Config N → ℝ) (z : Config N × Config N) :=
  let H := collarScore β o r d E
  let P := collarPair β E U
  Real.exp (-(d * ribbonRate w)) * (P (f*g) 1 z + P g f z) +
    Real.exp (-(d:ℝ)) * ((P (H*(f*g)) 1 z + P (f*g) H z) +
      (P (H*g) f z + P g (H*f) z))

theorem collar_top_int (β w : ℝ) (E : Finset (Site N)) (o : Fin (N 0)) (r d : ℕ)
    (U : Config N) (cf : Continuous f) (cg : Continuous g) :
    Integrable (collarTop β w E o r d U f g) (twinHaar N) := by
  have ch := collar_score_cont β o r d E
  have c1 : Continuous (1 : Config N → ℝ) := continuous_const
  exact (((collar_pair_int β E U (cf.mul cg) c1).add
    (collar_pair_int β E U cg cf)).const_mul _).add
    ((((collar_pair_int β E U (ch.mul (cf.mul cg)) c1).add
      (collar_pair_int β E U (cf.mul cg) ch)).add
      ((collar_pair_int β E U (ch.mul cg) cf).add
        (collar_pair_int β E U cg (ch.mul cf)))).const_mul _)

theorem collar_dominate (ha : anchored (collar o r d E))
    (hs : ((collar o r d E).card:ℝ) ≤ d*w) (hb : 0 < β)
    (pf : ∀ X, 0 < f X) (pg : ∀ X, 0 < g X) (U : Config N) (z : Config N × Config N) :
    |ribbonTest β E U f g z * ∏ j : Fin d, unpaired (β * seamRise o (r+j.val)
      (refit E U z.1) (refit E U z.2))| ≤ collarTop β w E o r d U f g z := by
  let X := refit E U z.1
  let Y := refit E U z.2
  let D (j : Fin d) := β * seamRise o (r+j.val) X Y
  have hc : ((anchorSet (collar o r d E)).card:ℝ) ≤ d*w :=
    (Nat.cast_le.mpr (Finset.card_image_le (s := collar o r d E))).trans hs
  have h := ribbon_budget hc X Y D (collar_jumps ha hb U z.1 z.2)
  have hp : 0 ≤ ∏ j, unpaired (D j) :=
    Finset.prod_nonneg fun j _ => (unpaired_range _).1
  have hx : 0 < density β X * density β Y := mul_pos (Real.exp_pos _) (Real.exp_pos _)
  have hn := abs_sub (f X) (f Y)
  rw [abs_of_pos (pf X),abs_of_pos (pf Y)] at hn
  have ht : |ribbonTest β E U f g z| ≤
      density β X * density β Y * (f X + f Y) * g X := by
    change |density β X * density β Y * (f X - f Y) * g X| ≤ _
    rw [abs_mul,abs_mul,abs_of_pos hx,abs_of_pos (pg X)]
    exact mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left hn hx.le) (pg X).le
  rw [abs_mul,abs_of_nonneg hp]
  refine (mul_le_mul ht h hp ((abs_nonneg _).trans ht)).trans_eq ?_
  simp only [collarTop,collarPair,collarWeight,collarScore,Pi.one_apply,Pi.mul_apply,X,Y]
  ring

#print axioms collar_pair_integral
#print axioms collar_pair_int
#print axioms collar_top_int
#print axioms collar_dominate
end
end GapChain.Thermal
