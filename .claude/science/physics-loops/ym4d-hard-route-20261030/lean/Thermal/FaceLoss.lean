import Thermal.FaceCount
import Thermal.Travel

namespace GapChain.Thermal
open Wilson
noncomputable section

variable {R : Box}

def facePath (e : Edge R) (i : Fin 3) (x : Slice R) :=
  x (e.1,i) * x (spatialStep e.1 i,e.2) * (x (spatialStep e.1 e.2,i))⁻¹

theorem face_path_loss (e : Edge R) (i : Fin 3) (x : Slice R) :
    loss (x e) (facePath e i x) =
    loss (x e * x (spatialStep e.1 e.2,i)) (x (e.1,i) * x (spatialStep e.1 i,e.2)) := by
  simp [loss,facePath,mul_assoc]

theorem face_path_same {e : Edge R} {i : Fin 3} {u : List (Edge R)}
    (h : openFace u e i) {x y : Slice R}
    (he : ∀ j, j ∉ e :: u → x j = y j) : facePath e i x = facePath e i y := by
  rw [facePath,facePath,he _ h.2.1,he _ h.2.2.1,he _ h.2.2.2]

theorem chord_square (a b c : SU2) :
    loss a c ^ 2 ≤ 8 * (loss a b ^ 2 + loss c b ^ 2) := by
  have h := loss_path 1 a b c
  rw [loss_swap b c] at h
  have hh : loss a c ≤ 2 * (loss a b + loss c b) := by linarith only [h]
  have hp : 0 ≤ loss a c := sub_nonneg.mpr (halfTrace_le_one _)
  linarith only [pow_le_pow_left₀ hp hh 2,sq_nonneg (loss a b - loss c b)]

/-- For a seam at the top there is no plaquette prediction here. -/
def faceError (hv : R.Valid) (e : Edge R) (x : Slice R) :=
  if e.1 = highSite hv then (1:ℝ) else loss (x e) (facePath e (rise e.1) x)

theorem face_path_cont (e : Edge R) (i : Fin 3) : Continuous (facePath e i) := by
  unfold facePath
  fun_prop

theorem face_error_cont (hv : R.Valid) (e : Edge R) : Continuous (faceError hv e) := by
  have hp (i : Fin 3) (w : SU2 × SU2 → ℝ) (hw : Continuous w) :
      Continuous (fun x : Slice R => w (x e,facePath e i x)) := by
    have ha : Continuous (fun x : Slice R => x e) := continuous_apply e
    simpa only [Function.comp_def] using hw.comp (ha.prodMk (face_path_cont e i))
  by_cases h : e.1 = highSite hv
  · rw [show faceError hv e = fun _ => (1:ℝ) from funext fun _ => if_pos h]
    exact continuous_const
  rw [show faceError hv e = fun x => loss (x e) (facePath e (rise e.1) x)
    from funext fun _ => if_neg h]
  simpa only using hp (rise e.1) _ loss_cont

theorem face_square {hv : R.Valid} {u v : List (Edge R)} {e : Edge R}
    (h : faceOrder hv = u ++ e :: v) {x y : Slice R}
    (he : ∀ j, j ∉ e :: u → x j = y j) :
    loss (x e) (y e) ^ 2 ≤ 8 * (faceError hv e x ^ 2 + faceError hv e y ^ 2) := by
  by_cases hx : e.1 = highSite hv
  · have ha := halfTrace_le_one (x e*(y e)⁻¹)
    have hb := halfTrace_le_one (centerMinus*(x e*(y e)⁻¹))
    rw [halfTrace_centerMinus] at hb
    simp only [faceError,if_pos hx,loss]
    nlinarith
  simp only [faceError,if_neg hx,face_path_same (face_detour h hx) he]
  exact chord_square _ _ _

#print axioms face_path_loss
#print axioms face_path_same
#print axioms chord_square
#print axioms face_path_cont
#print axioms face_error_cont
#print axioms face_square
end
end GapChain.Thermal
