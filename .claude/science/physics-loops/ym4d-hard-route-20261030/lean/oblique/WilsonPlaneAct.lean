import WilsonPlaneCarry

/-! Rotate one site and insert the corresponding forward weight
ratio. This induces the isometric action at a boundary site and
the identity on both predictions at an interior site. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Cylinder
open Fold Wave Information Information.Junction Overlap.Two
open Response
attribute [local instance] Response.countable Response.prob
open Temporal
attribute [local instance] suCompact

open Split
variable {N : ℕ} [NeZero N] (L : Slab N) (β : ℝ)
  (r : Fin 4 → G.Carrier) (x : Site N) (f : Obs G N)

def sendUp := halfRatio ct β r x L true * moved r x f

theorem send_marked (U : Field G N) :
    marked L β (sendUp L β r x f) U = marked L β f (changeLinks r x U) := by
  let W := (both L).join (changeLinks r x U)
  rw [marked,marked,← change_int r x
    (fun V => piece L.depth β true (W V) * f (W V))]
  apply integral_congr_ae
  filter_upwards with V
  let Z := (both L).join U V
  have e : W (changeLinks r x V) = changeLinks r x Z := by
    funext y i
    by_cases a : (both L).has y <;> unfold Region.has at a <;>
      simp only [W,Z,Region.join,sew,a,changeLinks,if_true,Bool.false_eq_true,if_false]
  change piece L.depth β true Z * (piece L.depth β true (changeLinks r x Z) /
    piece L.depth β true Z * f (changeLinks r x Z)) = piece L.depth β true (W _) * f (W _)
  rw [e,← mul_assoc,mul_div_cancel₀ _ (show 0 < piece L.depth β true Z from Real.exp_pos _).ne']

theorem send_forward (h : forward L f) : forward L (sendUp L β r x f) := by
  intro U V e
  have b (y) (hy : side true (L.depth.r y)) :
      changeLinks r x U y = changeLinks r x V y := by
    funext i
    simp only [changeLinks,e y hy]
  simp only [sendUp,halfRatio,moved,ContinuousMap.mul_apply,ContinuousMap.coe_mk,
    localize L.depth β b,localize L.depth β e,h _ _ b]

theorem send_predict (h : forward L f) :
    (both L).given ct β (sendUp L β r x f) = act ct β L r x ((both L).given ct β f) := by
  ext U
  rw [predicted L β _ (send_forward L β r x f h),send_marked,
    act,ContinuousMap.mul_apply]
  change _ = path L.depth β ct true (changeLinks r x U) / path L.depth β ct true U *
    (both L).given ct β f (changeLinks r x U)
  rw [predicted L β f h]
  have a := path_pos L.depth β ct true (changeLinks r x U)
  have b := path_pos L.depth β ct true U
  field_simp

#print axioms send_marked
#print axioms send_forward
#print axioms send_predict
end ObliqueWilson.Time.Cylinder
