import Thermal.RotatePoincare

namespace GapChain.Thermal
open Wilson
noncomputable section
open Function
variable {I : Type}

def rotateWord (x : I → SU2) : List (I × Bool) → SU2
  | [] => 1
  | (i,q) :: w => (if q then x i else (x i)⁻¹) * rotateWord x w

theorem rotate_word_read (x y : I → SU2) (w : List (I × Bool))
    (h : ∀ i ∈ w.map Prod.fst, x i = y i) : rotateWord x w = rotateWord y w := by
  induction w with
  | nil => rfl
  | cons a w ih =>
    obtain ⟨i,q⟩ := a
    simp only [List.map_cons,List.mem_cons] at h
    rw [rotateWord,rotateWord,h i (.inl rfl),ih fun j hj => h j (.inr hj)]

theorem rotate_factor (a b c : SU2) (q : Bool) :
    RotateAffine (fun v => halfTrace (a*((if q then v*b else (v*b)⁻¹)*c))) := by
  have hr (u v : SU2) : halfTrace (u*v) = halfTrace (v*u) :=
    congrArg (fun z : ℂ => z.re/2) (Matrix.trace_mul_comm u.val v.val)
  have hf (u v : SU2) : RotateAffine (fun x => halfTrace (u*(x*b*v))) := by
    refine ⟨0,fun x y => ?_⟩
    have he (z : SU2) : halfTrace (u*(z*b*v)) = halfTrace (z*(b*(v*u))) := by
      rw [hr u]
      simp only [mul_assoc]
    simp only [he,sub_zero,mul_zero,zero_add]
    rw [mul_assoc x y,mul_assoc x⁻¹ y,trace_midpoint]
  cases q
  · convert hf c⁻¹ a⁻¹ using 1
    funext x
    simp only [Bool.false_eq_true,↓reduceIte]
    rw [← halfTrace_inv (a*_)]
    simp only [mul_inv_rev,inv_inv,mul_assoc]
  exact hf a c

theorem rotate_word_linear [DecidableEq I] (y : I → SU2) (w : List (I × Bool))
    (hn : (w.map Prod.fst).Nodup) (a : SU2) :
    RotateLinear (fun x => halfTrace (a * rotateWord (fun j => x j * y j) w)) := by
  intro x i
  induction w generalizing a with
  | nil =>
    exact ⟨halfTrace (a*1),fun u v => by simp only [rotateWord]; ring⟩
  | cons h w ih =>
    obtain ⟨j,q⟩ := h
    rw [List.map_cons,List.nodup_cons] at hn
    by_cases hj : j = i
    · subst j
      have he (v : SU2) : rotateWord (fun k => update x i v k * y k) w =
          rotateWord (fun k => x k * y k) w := by
        apply rotate_word_read
        intro k hk
        rw [update_of_ne (show k ≠ i from fun e => hn.1 (e ▸ hk))]
      simp only [rotateWord,he,update_self]
      exact rotate_factor ..
    simp only [rotateWord,update_of_ne hj,← mul_assoc a]
    exact ih hn.2 _

#print axioms rotate_word_read
#print axioms rotate_factor
#print axioms rotate_word_linear
end
end GapChain.Thermal
