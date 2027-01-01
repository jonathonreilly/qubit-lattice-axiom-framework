import Thermal.InvariantFamily

/-! The winding tests give a uniform bound at every coupling on
the best possible contraction of all odd multipliers. -/

namespace GapChain.Thermal
open Wilson Wilson.Assembly
noncomputable section

theorem odd_price :
    ∃ C : ℝ, 0 < C ∧ ∀ L : ℕ, 3 ≤ L → ∀ β q : ℝ, 0 < β → q < 1 →
      ∀ u : C(Slice (cube L), ℝ), OddBound β q u → β * (1-q) ≤ C * (L:ℝ)^2 := by
  obtain ⟨s,d,hd,hs⟩ := odd_family
  refine ⟨1152 * (s.card:ℝ)/d + 1,by positivity,?_⟩
  intro L hL β q hb hu u hh
  let R := cube L
  let F (i : Probe × Vertex R) := lineTest i.1 i.2
  let t := s ×ˢ (Finset.univ : Finset (Vertex R))
  have hv : Fintype.card (Vertex R) = L^3 := by
    have he (i) : spatialSides R i = L := by fin_cases i <;> rfl
    unfold Vertex
    rw [Fintype.card_pi]
    simp [he,pow_succ]
  have hE : Fintype.card (Edge R) = L^3 * 3 := by simp only [Edge,Fintype.card_prod,hv,Fintype.card_fin]
  have hm (x : Slice R) : (L:ℝ)^3 * d ≤ ∑ i ∈ t, F i x ^ 2 := by
    have he := Finset.sum_le_sum (s := Finset.univ) fun y _ => hs (windingData y x)
    rw [Finset.sum_const,Finset.card_univ,hv,nsmul_eq_mul,Nat.cast_pow,Finset.sum_comm] at he
    rw [Finset.sum_product]
    exact he
  have hj (x y : Slice R) :
      ∑ i ∈ t, (F i x - F i y)^2 ≤ s.card * (192 * (L:ℝ)^2) * temporalAction (x,y) := by
    have he := Finset.sum_le_sum (s := s) fun p _ => test_cost p x y 1
    have hy : gaugeAction R (y,1) = y := by ext e : 1; simp [gaugeAction]
    rw [Finset.sum_const,nsmul_eq_mul,← mul_assoc,hy] at he
    rw [Finset.sum_product]
    exact he
  have he := invariant_price (R := R) hb hu hh (by positivity) t F
    (fun i => ⟨i.1.2,test_flip i.1 i.2⟩) (fun i => test_gauge i.1 i.2) hm hj
  rw [hE,Nat.cast_mul,Nat.cast_pow] at he
  have hp : (0:ℝ) < L := by exact_mod_cast (by omega : 0 < L)
  refine le_trans ?_ (mul_le_mul_of_nonneg_right (le_add_of_nonneg_right zero_le_one) (sq_nonneg _))
  rw [div_mul_eq_mul_div,le_div_iff₀ hd]
  apply le_of_mul_le_mul_right _ (pow_pos hp 3)
  norm_num only [Nat.cast_ofNat] at he
  linarith only [he]

theorem slow_odd :
    ∃ C : ℝ, 0 < C ∧ ∀ L : ℕ, 3 ≤ L → ∀ β q : ℝ, 0 < β → q < 1 →
      C * (L:ℝ)^2 < β * (1-q) →
      ∀ u : C(Slice (cube L), ℝ), (∀ x, 0 ≤ u x) → 0 < ‖trial u‖^2 →
      above (transferKernel β (cube L)) ‖transfer β (cube L)‖ u →
      ∃ (b : Bits) (f : C(Slice (cube L), ℝ)),
        (∀ x, f (seam (cube L) b * x) = -f x) ∧
        q * ‖transfer β (cube L)‖ * ‖trial (f*u)‖^2 < form β (f*u) (f*u) := by
  obtain ⟨C,hC,h⟩ := odd_price
  refine ⟨C,hC,?_⟩
  intro L hL β q hb hu he u hp hm ha
  by_contra! hf
  exact he.not_ge (h L hL β q hb hu u ⟨hp,hm,form_lower hp ha,fun f b => hf b f⟩)

#print axioms odd_price
#print axioms slow_odd
end
end GapChain.Thermal
