import Thermal.BridgeRows
import Thermal.StripGauge

namespace GapChain.Thermal
open Wilson
noncomputable section

variable {R : Box}

/-- The background with the chosen link omitted from the vertex flip. -/
def pinVertex (v : Vertex R) : Gauges R := fun x => if x = v then centerMinus else 1

def otherSpokes (i : Edge R) : Slice R :=
  turn i (dark R) (gaugeAction R (1,pinVertex (spatialStep i.1 i.2)))

theorem star_move (i : Edge R) (g : Gauges R) :
    turn i (dark R) (gaugeAction R (1,g)) = gaugeAction R (turn i (dark R) 1,g) := by
  funext j
  by_cases h : j = i
  · subst j
    simp [turn,dark,rotateLink,gaugeAction,flip_inv,← mul_assoc,flip_comm]
  simp [turn,dark,rotateLink,gaugeAction,h]

theorem star_cost (hv : R.Valid) (i : Edge R) :
    spatialAction (turn i (dark R) 1) - spatialAction (1 : Slice R) +
    (spatialAction (otherSpokes i) - spatialAction (turn i (dark R) (otherSpokes i))) = 16 := by
  have hh : halfTrace 1 = 1 := by simpa using align_self 1
  have hm : halfTrace centerMinus = -1 := by simpa [hh] using halfTrace_centerMinus 1
  have he : turn i (dark R) 1 = rotateLink i centerMinus * 1 := by
    funext j
    by_cases hj : j = i <;> simp [turn,rotateLink,dark,hj,flip_inv]
  unfold otherSpokes
  rw [center_twice,star_move,magnetic_gauge,magnetic_gauge,he]
  have ha := (band_trace hv i 0 centerMinus).1
  rw [hm] at ha
  linarith only [ha]

def touches (v : Vertex R) (j : Edge R) := j.1 = v ∨ spatialStep j.1 j.2 = v

theorem spokes_support (hv : R.Valid) (i j : Edge R) (h : otherSpokes i j ≠ 1) :
    j ≠ i ∧ touches (spatialStep i.1 i.2) j := by
  have hj : j ≠ i := by
    rintro rfl
    have hc : centerMinus * centerMinus = 1 := by
      simpa only [flip_inv] using mul_inv_cancel centerMinus
    exact h (by simp [flip_inv,hc,otherSpokes,turn,rotateLink,dark,pinVertex,gaugeAction,
      (step_distinct hv j.1 j.2).symm])
  refine ⟨hj,?_⟩
  by_contra! hn
  simp only [touches,not_or] at hn
  apply h
  rw [otherSpokes,turn_other _ _ _ hj]
  simp [gaugeAction,pinVertex,hn.1,hn.2]

#print axioms star_move
#print axioms star_cost
#print axioms spokes_support
end
end GapChain.Thermal
