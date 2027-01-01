import Thermal.EraseAll

/-! Marginalization preserves the integral of the squared amplitude
times any weight independent of the link being averaged. -/

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section
variable {R : Box}
abbrev boundaryLaw (R : Box) := (sliceHaar R).prod (sliceHaar R)

def weighted (k w : PairFn (Slice R)) :=
  ∫ z, k z^2 * w z ∂boundaryLaw R

theorem put_integral (e : Edge R) (h : SU2) (w : PairFn (Slice R)) :
    (∫ z, w (put e h z) ∂boundaryLaw R) = ∫ z, w z ∂boundaryLaw R := by
  have hi : Integrable (fun z => w (put e h z)) (boundaryLaw R) :=
    Continuous.integrable_of_hasCompactSupport (by unfold put; fun_prop)
      (HasCompactSupport.of_compactSpace _)
  rw [integral_prod _ hi,integral_prod _ (w.continuous.integrable_of_hasCompactSupport
    (HasCompactSupport.of_compactSpace _))]
  apply integral_congr_ae
  exact ae_of_all _ fun x => integral_mul_left_eq_self (fun y => w (x,y)) (rotateLink e h)⁻¹

theorem weighted_erase (e : Edge R) (k : PairFn (Slice R)) {w : PairFn (Slice R)}
    (hw : FixedAt e w) : weighted (hidden e k) w = weighted k w := by
  let J (z : Slice R × Slice R) (h : SU2) := k (put e h z)^2 * w z
  have hi : Integrable (Function.uncurry J) ((boundaryLaw R).prod linkHaar) :=
    Continuous.integrable_of_hasCompactSupport (by unfold Function.uncurry J put; fun_prop)
      (HasCompactSupport.of_compactSpace _)
  have he (h : SU2) : (∫ z, J z h ∂boundaryLaw R) = weighted k w := by
    refine Eq.trans ?_ (put_integral e h (k^2*w))
    exact integral_congr_ae (ae_of_all _ fun z => by
      simp only [J,ContinuousMap.mul_apply,ContinuousMap.pow_apply,hw _ _])
  have ht : weighted (hidden e k) w = ∫ z, ∫ h, J z h ∂linkHaar ∂boundaryLaw R := by
    simp only [weighted,hidden_square,J,integral_mul_const]
  rw [ht,integral_integral_swap (f := J) hi]
  simp only [he,integral_const,probReal_univ,one_smul]

def firstWeight (w : C(Slice R, ℝ)) : PairFn (Slice R) := ⟨fun z => w z.1,by fun_prop⟩

def lastWeight (w : C(Slice R, ℝ)) : PairFn (Slice R) := ⟨fun z => w z.2,by fun_prop⟩

theorem weighted_all (s : List (Edge R)) (k : PairFn (Slice R)) (w : C(Slice R, ℝ)) :
    weighted (hideAll s k) (firstWeight w) = weighted k (firstWeight w) := by
  induction s generalizing k with
  | nil => rfl
  | cons e s ih =>
    rw [hideAll,ih]
    exact weighted_erase _ _ (fun _ _ => rfl)

#print axioms put_integral
#print axioms weighted_erase
#print axioms weighted_all
end
end GapChain.Thermal
