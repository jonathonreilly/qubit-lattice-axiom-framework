import Thermal.EntropyScale

/-! Split a cylinder at an intermediate time. The two lengths
can differ. Each marginal is taken on the corresponding piece. -/

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section
variable {R : Box}
variable {k q : PairFn (Slice R)}

theorem marginal_norm (k : PairFn (Slice R)) :
    ‖trial (marginal k)‖^2 = costMass k := by
  rw [trial_norm,costMass,mass2,integral_prod_symm _ (Continuous.integrable_of_hasCompactSupport
    (by fun_prop) (HasCompactSupport.of_compactSpace _))]
  simp_rw [marginal_square]

theorem product_norm (k q : PairFn (Slice R)) :
    weighted (lastWeight (marginal q)) ((firstWeight (marginal (reverseEnds k)))^2) =
      costMass k * costMass q := by
  rw [weighted_split,marginal_norm,marginal_norm]
  have he : costMass (reverseEnds k) = costMass k := integral_prod_swap (fun z => k z ^ 2)
  rw [he]

theorem convolve_bound (hk : StrictAmp k) (hq : StrictAmp q) (x y : Slice R) :
    convolve k q (x,y) ≤ marginal (reverseEnds k) x * marginal q y := by
  let a := marginal (reverseEnds k) x
  let b := marginal q y
  have ha : 0 < a := marginal_pos (reverse_pos hk) _
  have hb : 0 < b := marginal_pos hq _
  have hi : Integrable (fun z => k (x,z)^2) (sliceHaar R) :=
    Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)
  have hj : Integrable (fun z => q (z,y)^2) (sliceHaar R) :=
    Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)
  have hl : Integrable (fun z => k (x,z)*q (z,y)) (sliceHaar R) :=
    Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)
  have hh := integral_mono (hl.const_mul (2*a*b)) ((hi.const_mul (b^2)).add (hj.const_mul (a^2)))
    (fun z => show 2*a*b * (k (x,z)*q (z,y)) ≤ b^2*k (x,z)^2 + a^2*q (z,y)^2 by
      linarith only [sq_nonneg (b*k (x,z)-a*q (z,y))])
  have he : (∫ z, k (x,z)^2 ∂sliceHaar R) = a^2 := (marginal_square (reverseEnds k) x).symm
  have hf : (∫ z, q (z,y)^2 ∂sliceHaar R) = b^2 := (marginal_square q y).symm
  simp only [Pi.add_apply] at hh
  rw [integral_add (hi.const_mul _) (hj.const_mul _),integral_const_mul,integral_const_mul,
    integral_const_mul,he,hf] at hh
  change (∫ z, k (x,z)*q (z,y) ∂sliceHaar R) ≤ a*b
  apply le_of_mul_le_mul_left _ (by positivity : 0 < 2*a*b)
  linarith only [hh]

theorem split_cylinder (β : ℝ) (R : Box) (t u : ℕ) :
    cylinder β R (t+u+1) = convolve (cylinder β R t) (cylinder β R u) := by
  induction u with
  | zero => rfl
  | succ u ih =>
    let k := cylinder β R t
    let q := cylinder β R u
    let p := transferKernel β R
    ext ⟨x,y⟩
    let f (z w) := k (x,w)*q (w,z)*p (z,y)
    have hi : Integrable (Function.uncurry f) ((sliceHaar R).prod (sliceHaar R)) :=
      Continuous.integrable_of_hasCompactSupport (by unfold f Function.uncurry; fun_prop)
        (HasCompactSupport.of_compactSpace _)
    rw [show t+u.succ+1 = t+u+1+1 by omega,cylinder_succ,ih]
    change (∫ z, (∫ w, k (x,w)*q (w,z) ∂sliceHaar R) * p (z,y) ∂sliceHaar R) =
      ∫ w, k (x,w) * (∫ z, q (w,z)*p (z,y) ∂sliceHaar R) ∂sliceHaar R
    simp_rw [← integral_mul_const,← integral_const_mul]
    simpa only [f,mul_assoc] using
      integral_integral_swap (f := f) hi

#print axioms marginal_norm
#print axioms product_norm
#print axioms convolve_bound
#print axioms split_cylinder
end
end GapChain.Thermal
