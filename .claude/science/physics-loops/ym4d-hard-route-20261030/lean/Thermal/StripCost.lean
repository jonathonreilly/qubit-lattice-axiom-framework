import Thermal.ElectricRows
import Thermal.SlabIntegral

namespace GapChain.Thermal
open Wilson
noncomputable section

variable {R : Box}

def stripCost (β r : ℝ) (c : Edge R → Edge R → ℝ) : StripIndex R → StripIndex R → ℝ
  | .inl i, .inl j => c i j + β * sharedFaces i j
  | .inl i, .inr (.inl j) => if i = j then β else 0
  | .inr (.inl j), .inl i => if i = j then β else 0
  | .inl _, .inr (.inr _) => r
  | .inr (.inr _), .inl _ => r
  | _,_ => 0

attribute [local fun_prop] continuous_spatialAction

def stripLog (β : ℝ) (F : C(Slice R × Slice R,ℝ)) : C(StripState R,ℝ) :=
  ⟨fun z => F (z.1,z.2.1) - β * spatialAction z.2.1 + electricLog β R z.2, by
    fun_prop⟩

theorem strip_pos {β r : ℝ} (hb : 0 ≤ β) (hr : 0 ≤ r)
    {c : Edge R → Edge R → ℝ} (hc : ∀ i j, 0 ≤ c i j) :
    ∀ i j, 0 ≤ stripCost β r c i j := by
  rintro (i|i|_) (j|j|_) <;> simp only [stripCost]
  · exact add_nonneg (hc i j) (mul_nonneg hb (shared_pos ..))
  all_goals first | exact hr | exact le_rfl | (split <;> first | exact hb | exact le_rfl)

theorem strip_mixed {β r : ℝ} (hb : 0 ≤ β) {F : C(Slice R × Slice R,ℝ)}
    {c : Edge R → Edge R → ℝ} (hc : horizontal F c) (hr : through F r) :
    mixed (slabChanges R) (stripLog β F) (stripCost β r c) := by
  rintro (i|i|_) (j|j|_) hij g l ⟨x,w,y⟩ <;>
    simp only [slabChanges,slabMove,stripLog,ContinuousMap.coe_mk,stripCost]
  · have he : i ≠ j := by simpa using hij
    linarith only [hc i j he g l x w,electric_first β i j he g l w y,
      mul_le_mul_of_nonneg_left (magnetic_cross i j he g l w) hb]
  · linarith only [electric_two hb i j g l w y]
  · linarith only [hr i g (l⁻¹*x) x w]
  · linarith only [electric_two hb j i l g w y]
  · have he : i ≠ j := by simpa using hij
    linarith only [electric_horiz β R i j he g l w y]
  · linarith
  · linarith only [hr j l (g⁻¹*x) x w]
  · linarith
  · exact False.elim (hij (by simp))

#print axioms strip_pos
#print axioms strip_mixed
end
end GapChain.Thermal
