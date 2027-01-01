import Mathlib

namespace GapChain.Thermal
open Real
noncomputable section

def tangentPrice (u v : ℝ) := 1 - 4 * (v^2/(u^2+v^2))^2

def triangleValue (a b : ℝ) := (a^2-b^2)^2/(a^2+b^2)

theorem price_identity {a b : ℝ} (ha : 0 < a) (hb : 0 < b) :
    a^2*tangentPrice a b + b^2*tangentPrice b a = triangleValue a b := by
  unfold tangentPrice triangleValue
  rw [add_comm (b^2) (a^2)]
  field_simp
  ring

theorem triangle_floor {a b : ℝ} (ha : 0 < a) (hb : 0 < b) :
    (a-b)^2 ≤ triangleValue a b := by
  rw [triangleValue,le_div_iff₀ (by positivity)]
  linarith only [mul_nonneg (sq_nonneg (a-b)) (mul_pos ha hb).le]

theorem triangle_excess {a b u v : ℝ} (ha : 0 < a) (hb : 0 < b) (hu : 0 < u) (hv : 0 < v) :
    triangleValue a b ≤
      a^2*tangentPrice u v + b^2*tangentPrice v u + 4*(a-u*b/v)^2 := by
  have he : triangleValue a b - (a^2*tangentPrice u v + b^2*tangentPrice v u) =
      4*(a*v-u*b)^2*(a*v+u*b)^2/((a^2+b^2)*(u^2+v^2)^2) := by
    unfold triangleValue tangentPrice
    rw [add_comm (v^2) (u^2)]
    field_simp
    ring
  rw [← sub_le_iff_le_add',he]
  have hs : (a*v+u*b)^2 ≤ (a^2+b^2)*(u^2+v^2) := by
    linarith only [sq_nonneg (a*u-b*v)]
  calc
    _ ≤ 4*(a*v-u*b)^2*((a^2+b^2)*(u^2+v^2))/((a^2+b^2)*(u^2+v^2)^2) :=
      div_le_div_of_nonneg_right (mul_le_mul_of_nonneg_left hs (by positivity)) (by positivity)
    _ = 4*(a*v-u*b)^2/(u^2+v^2) := by field_simp
    _ ≤ 4*(a*v-u*b)^2/v^2 := by gcongr; exact le_add_of_nonneg_left (sq_nonneg _)
    _ = _ := by field_simp

#print axioms price_identity
#print axioms triangle_floor
#print axioms triangle_excess
end
end GapChain.Thermal
