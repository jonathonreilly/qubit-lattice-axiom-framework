import Thermal.MarkedLoss
import Thermal.MarkedLayer

namespace GapChain.Thermal
open Wilson Wilson.Periodic Kernel MeasureTheory
noncomputable section

variable {R : Box}

variable {N : Sides}

def faceSecond (β : ℝ) (x : Site N) (i j : Dir) (U : Config N) :=
  (β * (1 - halfTrace (transport U x i j)))^2

theorem face_second_cont (β : ℝ) (x : Site N) {i j : Dir} (h : i ≠ j) :
    Continuous (faceSecond β x i j) :=
  (continuous_const.mul (continuous_const.sub
    (continuous_faceTrace (x,⟨(i,j),h⟩)))).pow 2

theorem site_time (a : ℕ) (t : Fin a) (x : Vertex R) :
    step (site a R (t,x)) 0 = site a R (finRotate a t,x) := by
  funext k
  cases k using Fin.cases with
  | zero =>
    change (if (0 : Dir) = 0 then finRotate a t else t) = finRotate a t
    exact if_pos rfl
  | succ j =>
    change (if j.succ = 0 then finRotate (spatialSides R j) (x j) else x j) = x j
    exact if_neg (Fin.succ_ne_zero j)

theorem site_space (a : ℕ) (t : Fin a) (x : Vertex R) (i : Fin 3) :
    step (site a R (t,x)) i.succ = site a R (t,spatialStep x i) := by
  funext k
  cases k using Fin.cases with
  | zero =>
    change (if (0 : Dir) = i.succ then finRotate a t else t) = t
    exact if_neg (Fin.succ_ne_zero i).symm
  | succ j =>
    change (if j.succ = i.succ then finRotate (spatialSides R j) (x j) else x j) =
      (if j = i then finRotate (spatialSides R j) (x j) else x j)
    simp only [Fin.succ_inj]

theorem closing_face (β : ℝ) (n : ℕ) (e : Edge R) (U : Config (sides (n+2) R)) :
    faceSecond β (site (n+2) R (Fin.last _,e.1)) 0 e.2.succ U =
      markedLoss β e (((layers (n+2) R U).1 (Fin.last _)),
        gaugeAction R ((layers (n+2) R U).1 0,(layers (n+2) R U).2 (Fin.last _))) := by
  rw [faceSecond,transport,site_time,site_space,finRotate_last]
  rfl

theorem closing_weight (β : ℝ) (e : Edge R) (x y : Slice R) :
    (∫ g, layerWeight β x y g * markedLoss β e (x,gaugeAction R (y,g)) ∂gaugeHaar R) =
    sandwich (gaugeHaar R) (gaugeAction R) (halfWeight β R) (markedLoss β e * temporal β R)
      (x,y) := by
  rw [marked_invariant β _ (marked_loss_fixed β e),← integral_const_mul]
  have he : gram (halfWeight β R) (x,y) =
      Real.exp (-β * (spatialAction x + spatialAction y) / 2) := by
    change Real.exp _ * Real.exp _ = _
    rw [← Real.exp_add]
    congr 1
    ring
  rw [he]
  refine integral_congr_ae (ae_of_all _ fun g => ?_)
  simp only [layerWeight,ContinuousMap.mul_apply]
  ring

theorem closing_bound {β : ℝ} (hb : 0 ≤ β) (n : ℕ) (x : Vertex R) (i : Fin 3) :
    (∫ U, density β U * faceSecond β (site (n+2) R (Fin.last _,x)) 0 i.succ U
      ∂haar (sides (n+2) R)) ≤ 32 * Real.exp 2 * Z β (n+2) R := by
  refine le_trans (le_of_eq ?_) (marked_loss_bound hb (x,i) n)
  exact layer_mark β n _ (face_second_cont _ _ (Fin.succ_ne_zero i).symm)
    (fun u v g => markedLoss β (x,i) (u,gaugeAction R (v,g))) _
    (closing_face β n (x,i)) (closing_weight β (x,i))

#print axioms face_second_cont
#print axioms site_time
#print axioms site_space
#print axioms closing_face
#print axioms closing_weight
#print axioms closing_bound
end
end GapChain.Thermal
