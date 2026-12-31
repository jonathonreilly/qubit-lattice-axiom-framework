import WilsonPlaneWindows

/-! A fixed vector of face energies reads every term of a
periodized smear. Repeated slots are permitted. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Filter
namespace ObliqueWilson.Time.Smeared
open Fold Wave
open Information Cylinder Response
attribute [local instance] Response.countable Response.prob
attribute [local instance] Cylinder.suCompact
open scoped Classical

variable {N : ℕ} [NeZero N] {n : ℕ} {up : Bool} {v : Cell}

theorem slot_allowed (h : v ∈ cells n up) :
    allowed n up (v.1 2) ∧ allowed n up (v.1 2+1) := by
  obtain ⟨b,a⟩ := mem_filter.mp h
  have t := (mem_cubes.mp b) 2
  cases up <;> simp only [allowed,Bool.false_eq_true,↓reduceIte] at * <;> omega

def readAt (N : ℕ) (v : Cell) := Time.point 5 + (torus N v).val.1

theorem slot_use (h : v ∈ cells n up) :
    plaquette.uses (links N n up)
      (fun U => YangMills.Wilson.energy G (move (Time.point 5) U) (torus N v)) := by
  let x := readAt N v
  have t : x 2 = 5+(v.1 2:ZMod N) := by simp [x,readAt,Time.point,torus]
  have w := slot_allowed h
  have a (i : Fin 4) : (x,i) ∈ links N n up :=
    mem_filter.mpr ⟨mem_univ _,v.1 2,w.1,t⟩
  have b (i j : Fin 4) : (x+Pi.single i 1,j) ∈ links N n up := by
    apply mem_filter.mpr
    refine ⟨mem_univ _,?_⟩
    by_cases k : 2 = i
    · refine ⟨v.1 2+1,w.2,?_⟩
      simp [← k,t,add_assoc]
    exact ⟨v.1 2,w.1,by simp [k,t]⟩
  have e : (fun U => YangMills.Wilson.energy G (move (Time.point 5) U) (torus N v)) =
      fun U => YangMills.Wilson.energy G U (⟨(x,v.2.val),v.2.property⟩ : Face N) := by
    funext U
    simp only [YangMills.Wilson.energy,Fold.move,x,readAt,torus,add_assoc]
  rw [e]
  exact see _ ⟨a _,b _ _,b _ _,a _⟩

#print axioms slot_allowed
#print axioms slot_use
end ObliqueWilson.Time.Smeared
