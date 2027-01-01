import Thermal.MarkedSlice
import Thermal.MarkedSpace

namespace GapChain.Thermal
open Wilson Wilson.Periodic MeasureTheory
noncomputable section

variable {R : Box}

theorem spatial_entry (a : ℕ) (t : Fin a) (x : Vertex R) (i j : Fin 3)
    (U : Config (sides a R)) :
    1 - halfTrace (transport U (site a R (t,x)) i.succ j.succ) =
      let q := (layers a R U).1 t
      loss (q (x,i) * q (spatialStep x i,j)) (q (x,j) * q (spatialStep x j,i)) := by
  rw [transport,site_space,site_space]
  simp only [loss,mul_inv_rev,← mul_assoc]
  rfl

theorem spatial_insert {β : ℝ} (hb : 0 ≤ β) (t : ℕ) (p : C(Slice R,ℝ))
    (w : Config (sides (t+t+2) R) → ℝ) (hw : Continuous w)
    (he : ∀ U, w U = p ((layers (t+t+2) R U).1 0)) :
    weighted (cylinder β R t) (firstWeight p) =
      ∫ U, density β U * w U ∂haar (sides (t+t+2) R) := by
  rw [← marked_slice hb t p]
  refine (layer_mark β (t+t) w hw (fun _ y _ => p y) _ he ?_).symm
  intro x y
  rw [integral_mul_const,integral_layerWeight]
  rfl

theorem spatial_period (hv : R.Valid) (t : ℕ) (i : Dir) : 2 ≤ sides (t+t+2) R i := by
  obtain ⟨hx,hy,hz⟩ := hv
  fin_cases i <;> simp [sides] <;> omega

theorem spatial_second {β : ℝ} (hb : 0 ≤ β) (hv : R.Valid)
    (t : ℕ) (x : Vertex R) (i j : Fin 3) (hn : i ≠ j) (p : C(Slice R,ℝ))
    (hp : ∀ q, p q =
      (β * loss (q (x,i) * q (spatialStep x i,j)) (q (x,j) * q (spatialStep x j,i)))^2) :
    weighted (cylinder β R t) (firstWeight p) ≤ 32 * Real.exp 2 * Z β (2*(t+1)) R := by
  have he : i.succ ≠ j.succ := fun h => hn (Fin.succ_inj.mp h)
  rw [show 2*(t+1) = t+t+2 by omega]
  let z := site (t+t+2) R (0,x)
  refine le_trans (le_of_eq ?_) (wilson_face_second hb (spatial_period hv t) z he)
  apply spatial_insert hb t p _ (face_second_cont _ _ he)
  intro U
  rw [hp,faceSecond]
  unfold z
  rw [spatial_entry]

#print axioms spatial_entry
#print axioms spatial_insert
#print axioms spatial_period
#print axioms spatial_second
end
end GapChain.Thermal
