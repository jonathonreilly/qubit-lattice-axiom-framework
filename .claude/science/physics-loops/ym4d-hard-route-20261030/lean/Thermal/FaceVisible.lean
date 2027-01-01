import Thermal.FaceLoss
import Thermal.DirectCharge

namespace GapChain.Thermal
open Wilson
noncomputable section

variable {R : Box}

variable {hv : R.Valid} {u v : List (Edge R)} {e : Edge R}

theorem face_visible (h : faceOrder hv = u ++ e :: v) {x y : Slice R}
    (he : ∀ j, j ∉ u → x j = y j) : faceError hv e x = faceError hv e y := by
  by_cases hx : e.1 = highSite hv
  · simp only [faceError,if_pos hx]
  have hn : e ∉ u := by
    have hh := face_nodup hv
    rw [h] at hh
    exact fun hu => (List.pairwise_append.mp (show (u ++ e :: v).Pairwise (· ≠ ·) from hh)).2.2
      e hu e (List.mem_cons_self ..) rfl
  have ht := face_path_same (face_detour h hx) (x := x) (y := y)
    (fun j hj => he j fun hm => hj (List.mem_cons_of_mem _ hm))
  simp only [faceError,if_neg hx,he e hn,ht]

theorem face_fixed (h : faceOrder hv = u ++ e :: v) {j : Edge R} (hj : j ∈ u)
    (x : Slice R) (g : SU2) :
    faceError hv e ((rotateLink j g)⁻¹ * x) = faceError hv e x := by
  apply face_visible h
  intro i hi
  have hn : i ≠ j := fun he => hi (he.symm ▸ hj)
  simp [rotateLink,hn]

theorem face_motion (h : faceOrder hv = u ++ e :: v) (x : Slice R) (g t : SU2) :
    loss (((rotateLink e g)⁻¹ * x) e) (((rotateLink e t)⁻¹ * x) e) ^ 2 ≤
      8 * (faceError hv e ((rotateLink e g)⁻¹*x)^2 +
           faceError hv e ((rotateLink e t)⁻¹*x)^2) := by
  refine face_square h (x := (rotateLink e g)⁻¹*x) (y := (rotateLink e t)⁻¹*x) ?_
  intro i hi
  have hn : i ≠ e := fun hi' => hi (List.mem_cons.mpr (Or.inl hi'))
  simp [rotateLink,hn]

#print axioms face_visible
#print axioms face_fixed
#print axioms face_motion
end
end GapChain.Thermal
