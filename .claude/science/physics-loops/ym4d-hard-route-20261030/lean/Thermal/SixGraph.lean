import Thermal.GaugeMatch
import Thermal.Alternating

/-! The spatial graph of the side-six cube is simple and bipartite. -/

namespace GapChain.Thermal
open Wilson
noncomputable section

abbrev sixBox := cube 6
abbrev EndSix := Vertex sixBox
abbrev LinkSix := Edge sixBox

def dest (e : LinkSix) := spatialStep e.1 e.2
def endpoints (e : LinkSix) : Finset EndSix := {e.1,dest e}

theorem side_six (i) : spatialSides sixBox i = 6 := by fin_cases i <;> rfl

theorem moved_six (x : EndSix) (i : Fin 3) : spatialStep x i i ≠ x i := by
  intro h
  have hh := spatial_parity x i (by rw [side_six]; decide) (by rw [side_six]; decide)
  exact hh (by rw [h])

theorem dest_ne (e : LinkSix) : dest e ≠ e.1 :=
  fun h => moved_six e.1 e.2 (congrFun h e.2)

theorem twice_moved (x : EndSix) (i j : Fin 3) :
    spatialStep (spatialStep x i) j ≠ x := by
  intro h
  have hh := congrFun h i
  by_cases hi : i = j
  · subst j
    have he : ∀ k : Fin (spatialSides sixBox i),
        finRotate _ (finRotate _ k) ≠ k := by rw [side_six]; decide +kernel
    exact he (x i) (by simpa [spatialStep] using hh)
  · apply moved_six x i
    simpa [spatialStep,hi] using hh

theorem endpoints_inj : Function.Injective endpoints := by
  rintro ⟨x,i⟩ ⟨y,j⟩ h
  have hx : x ∈ endpoints (y,j) := by rw [← h]; simp [endpoints]
  have hy : y ∈ endpoints (x,i) := by rw [h]; simp [endpoints]
  simp only [endpoints,dest,Finset.mem_insert,Finset.mem_singleton] at hx hy
  by_cases he : x = y
  · subst y
    have hd : spatialStep x i ∈ endpoints (x,j) := by rw [← h]; simp [endpoints,dest]
    have he : spatialStep x i = spatialStep x j := by
      simpa [endpoints,dest,show spatialStep x i ≠ x from dest_ne (x,i)] using hd
    have hij : i = j := by
      by_contra hn
      apply moved_six x i
      rw [he]
      simp [spatialStep,hn]
    rw [hij]
  · have hz := hx.resolve_left he
    rw [hy.resolve_left (Ne.symm he)] at hz
    exact (twice_moved x i j hz.symm).elim

def evenSite (x : EndSix) : Prop := (∑ j, (x j).val) % 2 = 0

theorem opposite (x : EndSix) (i : Fin 3) : evenSite (spatialStep x i) ↔ ¬evenSite x := by
  have hh := spatial_parity x i (by rw [side_six]; decide) (by rw [side_six]; decide)
  have hr : ∑ j ∈ Finset.univ.erase i, (spatialStep x i j).val =
      ∑ j ∈ Finset.univ.erase i, (x j).val := by
    refine Finset.sum_congr rfl fun j hj => ?_
    simp [spatialStep,(Finset.mem_erase.mp hj).1]
  unfold evenSite
  rw [← Finset.add_sum_erase _ _ (Finset.mem_univ i),← Finset.add_sum_erase Finset.univ
    (fun j => (x j).val) (Finset.mem_univ i),hr]
  omega

#print axioms side_six
#print axioms moved_six
#print axioms dest_ne
#print axioms twice_moved
#print axioms endpoints_inj
#print axioms opposite
end
end GapChain.Thermal
