import Thermal.SlabMoves

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section

variable {R : Box}

def middleList (R : Box) : List (StripIndex R) :=
  (Finset.univ : Finset (Edge R)).toList.map Sum.inl

def middleAverage (f : C(StripState R,ℝ)) :=
  collapse (sliceHaar R) (slabChanges R) (middleList R) f

theorem middle_fixed (f : C(StripState R,ℝ)) (x y w : Slice R) :
    middleAverage f (x,w,y) = middleAverage f (x,1,y) := by
  suffices h : ∀ s : Finset (Edge R), ∀ z : Slice R, (∀ e, e ∉ s → z e = 1) →
      middleAverage f (x,z,y) = middleAverage f (x,1,y) from h Finset.univ w (by simp)
  intro s
  induction s using Finset.induction_on with
  | empty =>
    intro z hz
    rw [show z = 1 by funext i; exact hz i (by simp)]
  | @insert i s hi ih =>
    intro z hz
    have he : middleAverage f (x,turn i z z,y) = middleAverage f (x,z,y) :=
      collapse_keeps (sliceHaar R) (slabChanges R) (middleList R) (.inl i) f
        (Or.inl (by simp [middleList])) z (x,z,y)
    refine he.symm.trans (ih _ ?_)
    intro j hj
    by_cases h : j = i
    · subst j; simp [turn,rotateLink]
    · rw [turn_other _ _ _ h,hz j (by simp [h,hj])]

theorem middle_mass (s : List (Edge R)) (f : C(StripState R,ℝ)) (x y : Slice R) :
    (∫ w, Real.exp (collapse (sliceHaar R) (slabChanges R) (s.map Sum.inl) f (x,w,y))
      ∂sliceHaar R) = ∫ w, Real.exp (f (x,w,y)) ∂sliceHaar R := by
  induction s generalizing f with
  | nil => rfl
  | cons i s ih =>
    rw [List.map_cons,collapse,ih]
    simp_rw [average_exp]
    let J (w g : Slice R) := Real.exp (f (x,turn i g w,y))
    have hi : Integrable (Function.uncurry J) ((sliceHaar R).prod (sliceHaar R)) := by
      have := rotate_continuous i
      exact Continuous.integrable_of_hasCompactSupport
        (by unfold Function.uncurry J turn; fun_prop) (HasCompactSupport.of_compactSpace _)
    change (∫ w, ∫ g, J w g ∂sliceHaar R ∂sliceHaar R) = _
    rw [integral_integral_swap (f := J) hi]
    have he (g) : (∫ w, J w g ∂sliceHaar R) =
        ∫ w, Real.exp (f (x,w,y)) ∂sliceHaar R :=
      integral_mul_left_eq_self (fun w => Real.exp (f (x,w,y))) (rotateLink i (g i))⁻¹
    simp only [he,integral_const,probReal_univ,one_smul]

theorem middle_formula (f : C(StripState R,ℝ)) (x y w : Slice R) :
    Real.exp (middleAverage f (x,w,y)) = ∫ v, Real.exp (f (x,v,y)) ∂sliceHaar R := by
  have h := middle_mass (Finset.univ : Finset (Edge R)).toList f x y
  change (∫ v, Real.exp (middleAverage f (x,v,y)) ∂sliceHaar R) = _ at h
  simp only [middle_fixed,integral_const,probReal_univ,one_smul] at h
  rw [middle_fixed]
  exact h

#print axioms middle_fixed
#print axioms middle_mass
#print axioms middle_formula
end
end GapChain.Thermal
