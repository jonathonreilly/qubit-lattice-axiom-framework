import Thermal.TurnAction
import Thermal.OneLink

namespace GapChain.Thermal
open Wilson
noncomputable section

variable {R : Box}

theorem line_marks (S : Finset (Edge R)) (x : Vertex R) (i : Fin 3) :
    ∑ e ∈ S, edgeCharge e x i = 2 * lineMark S (x,i) := by
  by_cases he : (x,i) ∈ S <;> simp [lineMark,edgeCharge,he]

theorem turn_face (hv : R.Valid) {S : Finset (Edge R)} {d : Fin 3}
    (hs : straight S d) (g : SU2) (x : Slice R) (z : Vertex R) (p : SpatialPlane) :
    let a : Edge R := (z,p.val.1)
    let b : Edge R := (spatialStep z p.val.1,p.val.2)
    let c : Edge R := (z,p.val.2)
    let e : Edge R := (spatialStep z p.val.2,p.val.1)
    let f (y : Slice R) := loss (y a * y b) (y c * y e)
    f (turnLine S g * x) + f (turnLine S g⁻¹ * x) ≤
      2 * f x + (1-halfTrace g) * ∑ j ∈ S, faceCharge j z p := by
  intro a b c e f
  have hn : p.val.1 ≠ p.val.2 := ne_of_lt p.property
  have hx (u v : Edge R) (hu : u ∈ S) (hv' : v ∈ S) : u.2 = v.2 :=
    (hs _ hu).1.trans (hs _ hv').1.symm
  have hab : a ∈ S → b ∉ S := fun ha hb => hn (hx a b ha hb)
  have hce : c ∈ S → e ∉ S := fun hc he => hn (hx e c he hc)
  have hm : ∑ j ∈ S, faceCharge j z p =
      2 * (lineMark S a + lineMark S b + lineMark S c + lineMark S e) := by
    simp only [faceCharge,Finset.sum_add_distrib,line_marks,a,b,c,e]
    ring
  rw [hm]
  by_cases h : c ∉ S ∧ e ∉ S
  · have hh (u : SU2) : f (turnLine S u * x) =
        loss ((turnLine S u*x) a * (turnLine S u*x) b) (x c * x e) := by
      simp [f,turnLine,h.1,h.2]
    rw [hh,hh,show lineMark S c = 0 from if_neg h.1,show lineMark S e = 0 from if_neg h.2]
    unfold f
    linarith only [turn_pair_loss S g x a b hab (x c * x e)]
  push Not at h
  have ha : a ∉ S := fun ha => straight_other hv hs z _ _ hn ha
    (h (fun hc => hn (hx a c ha hc)))
  have hb : b ∉ S := fun hb => hn (hx e b (h (fun hc =>
    straight_other hv hs z _ _ hn.symm hc hb)) hb)
  have hh (u : SU2) : f (turnLine S u * x) =
      loss ((turnLine S u*x) c * (turnLine S u*x) e) (x a * x b) := by
    unfold f
    rw [loss_swap]
    simp [turnLine,ha,hb]
  rw [hh,hh,show lineMark S a = 0 from if_neg ha,show lineMark S b = 0 from if_neg hb]
  unfold f
  rw [loss_swap (x a * x b)]
  linarith only [turn_pair_loss S g x c e hce (x a * x b)]

#print axioms line_marks
#print axioms turn_face
end
end GapChain.Thermal
