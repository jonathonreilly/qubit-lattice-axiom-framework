import Thermal.CollarMajorant

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {o : Fin (N 0)} {E : Finset (Site N)} {r d i : ℕ} {β w m : ℝ}
variable {f g : Config N → ℝ}

theorem collar_top_integral (β w : ℝ) (E : Finset (Site N)) (o : Fin (N 0)) (r d : ℕ)
    (U : Config N) (cf : Continuous f) (cg : Continuous g) :
    let H := collarScore β o r d E
    let P (t : Config N → ℝ) := ribbonIntegral β E t U
    let Z := ribbonMass β E U
    (∫ z, collarTop β w E o r d U f g z ∂twinHaar N) =
      Real.exp (-(d * ribbonRate w)) * (P (f*g)*Z + P g*P f) +
        Real.exp (-(d:ℝ)) * ((P (H*(f*g))*Z + P (f*g)*P H) +
          (P (H*g)*P f + P g*P (H*f))) := by
  have ch := collar_score_cont β o r d E
  have c1 : Continuous (1 : Config N → ℝ) := continuous_const
  have a := collar_pair_int β E U (cf.mul cg) c1
  have b := collar_pair_int β E U cg cf
  have c := collar_pair_int β E U (ch.mul (cf.mul cg)) c1
  have e := collar_pair_int β E U (cf.mul cg) ch
  have h := collar_pair_int β E U (ch.mul cg) cf
  have j := collar_pair_int β E U cg (ch.mul cf)
  unfold collarTop
  dsimp only
  rw [integral_add,integral_const_mul,integral_const_mul,integral_add a b,
    integral_add,integral_add c e,integral_add h j]
  · simp only [collar_pair_integral,collar_integral_one]
  · exact c.add e
  · exact h.add j
  · exact (a.add b).const_mul _
  · exact ((c.add e).add (h.add j)).const_mul _

theorem collar_defect (ha : anchored (collar o r d E))
    (hs : ((collar o r d E).card:ℝ) ≤ d*w) (hb : 0 < β)
    (hf : ribbonReads E (fun x => ribbonHeight o x ≤ r) f)
    (hg : ribbonReads E (fun x => r+d ≤ ribbonHeight o x) g)
    (cf : Continuous f) (cg : Continuous g) (pf : ∀ X, 0 < f X) (pg : ∀ X, 0 < g X)
    (U : Config N) :
    let H := collarScore β o r d E
    let P (t : Config N → ℝ) := ribbonIntegral β E t U
    let Z := ribbonMass β E U
    |P (f*g)*Z - P g*P f| ≤
      Real.exp (-(d * ribbonRate w)) * (P (f*g)*Z + P g*P f) +
        Real.exp (-(d:ℝ)) * ((P (H*(f*g))*Z + P (f*g)*P H) +
          (P (H*g)*P f + P g*P (H*f))) := by
  refine le_trans ?_ (collar_top_integral β w E o r d U cf cg).le
  change |ribbonIntegral β E (fun Y => f Y * g Y) U * ribbonMass β E U -
    ribbonIntegral β E g U * ribbonIntegral β E f U| ≤ _
  rw [← ribbon_pair_integral β E U cf cg,collar_sieve β U hf hg cf cg]
  refine abs_integral_le_integral_abs.trans (integral_mono ?_
    (collar_top_int β w E o r d U cf cg) (collar_dominate ha hs hb pf pg U))
  let ι (j : Fin d) : Fin (r+d) := ⟨r+j.val, by omega⟩
  exact ribbon_int ((ribbon_test_cont β E U cf cg).mul (continuous_finsetProd _ fun j _ =>
    unpaired_cont.comp (ribbon_jump_cont β E U o (ι j)))).abs

#print axioms collar_top_integral
#print axioms collar_defect
end
end GapChain.Thermal
