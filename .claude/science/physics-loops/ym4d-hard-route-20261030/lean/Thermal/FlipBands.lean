import Thermal.FlatFlip

namespace GapChain.Thermal
open Wilson
noncomputable section

variable {R : Box}

/-- One parallel link, one transverse link at each end of the given link. -/
def edgeBand (i j : Edge R) : Fin 3 :=
  if j.2 = i.2 then 0 else if j.1 i.2 = i.1 i.2 then 1 else 2

def bandSigns (i : Edge R) (k : Fin 3) : Slice R := fun j =>
  if j = i then 1 else if edgeBand i j = k then centerMinus else 1

theorem step_coord_ne (hv : R.Valid) (x : Vertex R) (i : Fin 3) :
    spatialStep x i i ≠ x i := by
  intro h
  apply step_distinct hv x i
  funext j
  by_cases he : j = i
  · subst j; exact h
  simp [spatialStep,he]

#print axioms step_coord_ne
end
end GapChain.Thermal
