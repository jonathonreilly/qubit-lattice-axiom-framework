import Thermal.EntropyTrace

/-! Forget the first boundary. The resulting final amplitude
is a canonical reference on the same cylinder. -/

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section
variable {R : Box}
variable {k q : PairFn (Slice R)}

def marginal (k : PairFn (Slice R)) : C(Slice R, ℝ) :=
  let f := average (sliceHaar R) ⟨Prod.swap,continuous_swap⟩ (k^2)
  ⟨fun y => √(f y),f.continuous.sqrt⟩

theorem marginal_square (k : PairFn (Slice R)) (y) :
    marginal k y ^ 2 = ∫ x, k (x,y) ^ 2 ∂sliceHaar R :=
  Real.sq_sqrt (integral_nonneg fun _ => sq_nonneg _)

theorem marginal_pos (hk : StrictAmp k) (y : Slice R) : 0 < marginal k y := by
  have hc : Continuous (fun x => k (x,y)^2) := by fun_prop
  exact Real.sqrt_pos.mpr (integral_pos_of_integrable_nonneg_nonzero (x := 1) hc
    (hc.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _))
    (fun x => sq_nonneg _) (sq_pos_of_pos (hk _)).ne')

def SameEnd (k q : PairFn (Slice R)) :=
  ∀ w : PairFn (Slice R), finalOnly w → weighted k w = weighted q w

theorem marginal_end (k : PairFn (Slice R)) : SameEnd k (lastWeight (marginal k)) := by
  intro w hw
  have hi (a : PairFn (Slice R)) : Integrable (fun z => a z^2*w z) (boundaryLaw R) :=
    Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)
  rw [weighted,weighted,integral_prod_symm _ (hi k),integral_prod_symm _ (hi _)]
  refine integral_congr_ae (ae_of_all _ fun y => ?_)
  simp only [hw _ _,lastWeight,ContinuousMap.coe_mk,integral_mul_const,integral_const,
    probReal_univ,one_smul,marginal_square]

def recover (e : Edge R) (w : PairFn (Slice R)) : PairFn (Slice R) :=
  average linkHaar ⟨fun z => put e z.2⁻¹ z.1,by unfold put; fun_prop⟩ w

theorem recover_weight (e : Edge R) (w k : PairFn (Slice R)) :
    weighted (hidden e k) w = weighted k (recover e w) := by
  let A (z : Slice R × Slice R) (g : SU2) := k (put e g z)^2 * w z
  let B (z : Slice R × Slice R) (g : SU2) := k z^2 * w (put e g⁻¹ z)
  have ha : Integrable (Function.uncurry A) ((boundaryLaw R).prod linkHaar) :=
    Continuous.integrable_of_hasCompactSupport (by unfold Function.uncurry A put; fun_prop)
      (HasCompactSupport.of_compactSpace _)
  have hb : Integrable (Function.uncurry B) ((boundaryLaw R).prod linkHaar) :=
    Continuous.integrable_of_hasCompactSupport (by unfold Function.uncurry B put; fun_prop)
      (HasCompactSupport.of_compactSpace _)
  have he (g : SU2) (z) : put e g⁻¹ (put e g z) = z := by
    have h : rotateLink e 1 = 1 := by funext i; simp [rotateLink]
    simp only [put,hideAt,ContinuousMap.coe_mk,← mul_assoc,← mul_inv_rev,← rotate_mul,
      mul_inv_cancel,h,inv_one,one_mul]
  have hl : weighted (hidden e k) w = ∫ z, ∫ g, A z g ∂linkHaar ∂boundaryLaw R := by
    simp only [weighted,hidden_square,A,integral_mul_const]
  have hr : weighted k (recover e w) = ∫ z, ∫ g, B z g ∂linkHaar ∂boundaryLaw R := by
    simp only [B,integral_const_mul]; rfl
  rw [hl,hr,integral_integral_swap (f := A) ha,integral_integral_swap (f := B) hb]
  refine integral_congr_ae (ae_of_all _ fun g => ?_)
  let t : PairFn (Slice R) := ⟨fun z => B z g,by unfold B put; fun_prop⟩
  refine Eq.trans ?_ (put_integral e g t)
  exact integral_congr_ae (ae_of_all _ fun z => by simp only [A,t,ContinuousMap.coe_mk,B,he])

theorem erase_end (e : Edge R) (h : SameEnd k q) : SameEnd (hidden e k) (hidden e q) := by
  intro w hw
  rw [recover_weight,recover_weight]
  apply h
  intro x y
  exact integral_congr_ae (ae_of_all _ fun g => hw _ _)

theorem hide_end (s : List (Edge R)) (h : SameEnd k q) :
    SameEnd (hideAll s k) (hideAll s q) := by
  induction s generalizing k q with
  | nil => exact h
  | cons e s ih => exact ih (erase_end e h)

#print axioms marginal_square
#print axioms marginal_pos
#print axioms marginal_end
#print axioms recover_weight
#print axioms erase_end
#print axioms hide_end
end
end GapChain.Thermal
