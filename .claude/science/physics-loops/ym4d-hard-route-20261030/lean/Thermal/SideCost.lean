import Thermal.Holonomy

/-! A single, volume independent constant in the cost of twisting
a cube. Sum over the eight signs before choosing the sign. -/

namespace GapChain.Thermal
open Wilson
noncomputable section

theorem cube_floor :
    ∃ c : ℝ, 0 < c ∧ ∀ L : ℕ, 0 < L → ∀ u v : Slice (cube L), ∀ g : Bits → Gauges (cube L),
      ∃ b, c * L ≤ temporalAction (seam (cube L) b * u,gaugeAction (cube L) (v,g b)) := by
  obtain ⟨d,hd,hu⟩ := triple_cost
  refine ⟨d/8,by positivity,?_⟩
  intro L hL u v g
  have hs (i : Fin 3) : spatialSides (cube L) i = L := by fin_cases i <;> rfl
  let U (b : Bits) := seam (cube L) b * u
  let V (b : Bits) := gaugeAction (cube L) (v,g b)
  let D (b : Bits) (x : Vertex (cube L)) :=
    ∑ i, loss (line (V b) x i L) (line (U b) x i L)
  have hv (x : Vertex (cube L)) : d ≤ ∑ b, D b x := by
    have hc := hu (fun i => line u x i L) (fun i => line v x i L) (fun b => g b x)
    refine hc.trans (le_of_eq (Finset.sum_congr rfl fun b _ =>
      Finset.sum_congr rfl fun i _ => ?_))
    have hg := line_gauge v (g b) x i (spatialSides (cube L) i)
    rw [walk_loop,hs] at hg
    have hh := line_loop u b x i
    rw [hs] at hh
    unfold V U
    rw [hg,hh]
  have hc : Fintype.card (Vertex (cube L)) = L^3 := by
    unfold Vertex
    rw [Fintype.card_pi]
    simp [hs,pow_succ]
  have h := Finset.sum_le_sum (s := Finset.univ) (fun x _ => hv x)
  rw [Finset.sum_const,Finset.card_univ,hc,nsmul_eq_mul,Nat.cast_pow,Finset.sum_comm] at h
  by_contra! hf
  have hp : (0:ℝ) < L := by exact_mod_cast hL
  have hh : ∑ b, ∑ x, D b x < ∑ _ : Bits, (L:ℝ)^2 * (d/8 * L) :=
    Finset.sum_lt_sum_of_nonempty Finset.univ_nonempty (fun b _ =>
      lt_of_le_of_lt (all_lines (U b) (V b) L)
        (mul_lt_mul_of_pos_left (hf b) (by positivity)))
  rw [Finset.sum_const,Finset.card_univ,nsmul_eq_mul,
    show Fintype.card Bits = 8 by simp [Bits]] at hh
  push_cast at hh
  linarith only [h,hh]

#print axioms cube_floor
end
end GapChain.Thermal
