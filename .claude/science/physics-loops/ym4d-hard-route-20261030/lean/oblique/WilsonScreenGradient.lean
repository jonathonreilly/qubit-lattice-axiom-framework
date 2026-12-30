import WilsonScreenCross
import WilsonScreenDiagonal

/-!
A lower bound on the cost of approximating f by any exterior
observable. Only first and mixed second differences of f enter.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Response.Screen
open Overlap.Two Fold Wave

variable {N : ℕ} [NeZero N] (β : ℝ)
attribute [local instance] countable prob
variable (D : Finset (Face N)) (I : Face N → Move) (f : Obs G N)

def vector := ∑ p ∈ D, force β p (I p) f
def firstEnergy := ∑ p ∈ D, localEnergy β p (I p) f
def secondEnergy := ∑ p ∈ D, ∑ q ∈ D.erase p, cross β p (I p) q (I q) f
def expense := ∑ p ∈ D,
  let v := force β p (I p) f
  test (law G N β) v v

theorem exact_cost (sep : spaced D) :
    test (law G N β) (vector β D I f) (vector β D I f) =
      expense β D I f + secondEnergy β D I f := by
  classical
  let μ := law G N β
  rw [vector,map_sum,expense,secondEnergy,← sum_add_distrib]
  apply sum_congr rfl
  intro p hp
  rw [symmetry,map_sum,← sum_erase_add _ _ hp,add_comm]
  congr 1
  apply sum_congr rfl
  intro q hq
  obtain ⟨ne,h⟩ := mem_erase.mp hq
  exact twice β p _ q _ (sep p hp q h ne) (sep q h p hp ne.symm) f

theorem expense_le : expense β D I f ≤ 2*firstEnergy β D I f := by
  rw [firstEnergy,mul_sum]
  apply sum_le_sum
  intro p _
  rw [← force_diagonal]
  exact le_add_of_nonneg_right ((Wave.square _).pos _)

theorem response {g : Obs G N} (out : ∀ p ∈ D, outside p g) :
    test (law G N β) (vector β D I f) (f-g) = firstEnergy β D I f := by
  rw [symmetry,vector,map_sum]
  apply sum_congr rfl
  intro p hp
  rw [symmetry,map_sub,invisible β p _ _ (out p hp),sub_zero,form]
  rfl

theorem gradient (sep : spaced D) {g : Obs G N} (out : ∀ p ∈ D, outside p g) :
    firstEnergy β D I f ^ 2 ≤ (expense β D I f + secondEnergy β D I f) *
      test (law G N β) (f-g) (f-g) := by
  have h := Orbit.cs β (vector β D I f) (f-g)
  rw [response β D I f out,exact_cost β D I f sep] at h
  exact h

#print axioms exact_cost
#print axioms expense_le
#print axioms response
#print axioms gradient
end ObliqueWilson.Response.Screen
