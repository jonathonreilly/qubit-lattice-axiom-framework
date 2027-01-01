import Thermal.FamilyBound
import Thermal.LineTests

/-! An estimate on an individual excited ratio. The number of
winding tests per vertex is fixed once for the group. -/

namespace GapChain.Thermal
open MeasureTheory Wilson Wilson.Assembly
noncomputable section

theorem family_price {R : Box} {β q a c d : ℝ} (hb : 0 < β) (hR : R.Valid)
    (hq : 0 ≤ q) (hu : q < 1) (h : ∀ i, ((torusData β hb).spectrum R).ratio i ≤ q)
    (ha : 0 ≤ a) (hc : 0 ≤ c) (ht : Real.exp (-c) ≤ ‖transfer β R‖)
    {I : Type*} (s : Finset I) (F : I → C(Slice R, ℝ))
    (hs : ∀ i, ∃ b, ∀ x, F i (seam R b * x) = -F i x)
    (hd : ∀ x, d ≤ ∑ i ∈ s, F i x ^ 2)
    (hj : ∀ x y : Slice R, ∀ g, ∑ i ∈ s, (F i x - F i y)^2 ≤
        a * temporalAction (x,gaugeAction R (y,g))) :
    2 * β * (1-q) * d ≤ a * (c+1) := by
  obtain ⟨u,hbnd⟩ := odd_bound hb hR hq hu h
  have he := (mul_le_mul_of_nonneg_left (family_lower hb.le hu hbnd s F hs hd) hb.le).trans
    (family_upper hb.le ha hc ht u hbnd.nonneg s F hj)
  apply le_of_mul_le_mul_right _ hbnd.mass
  apply le_of_mul_le_mul_right _ (norm_pos_iff.mpr (transfer_ne_zero β R))
  linarith only [he]

theorem winding_price :
    ∃ C : ℝ, 0 < C ∧ ∀ L : ℕ, 3 ≤ L → ∀ β : ℝ, ∀ hb : 0 < β, ∀ q c : ℝ,
      0 ≤ q → q < 1 → (∀ i, ((torusData β hb).spectrum (cube L)).ratio i ≤ q) →
      0 ≤ c → Real.exp (-c) ≤ ‖transfer β (cube L)‖ →
      β * (1-q) * (L:ℝ) ≤ C * (c+1) := by
  obtain ⟨s,d,hd,hs⟩ := odd_family
  refine ⟨96 * (s.card:ℝ)/d + 1,by positivity,?_⟩
  intro L hL β hb q c hq hu hh hc ht
  let R := cube L
  let F (i : Probe × Vertex R) := lineTest i.1 i.2
  let t := s ×ˢ (Finset.univ : Finset (Vertex R))
  have hv : Fintype.card (Vertex R) = L^3 := by
    have he (i) : spatialSides R i = L := by fin_cases i <;> rfl
    unfold Vertex
    rw [Fintype.card_pi]
    simp [he,pow_succ]
  have hm (x : Slice R) : (L:ℝ)^3 * d ≤ ∑ i ∈ t, F i x ^ 2 := by
    have he := Finset.sum_le_sum (s := Finset.univ) fun y _ => hs (windingData y x)
    rw [Finset.sum_const,Finset.card_univ,hv,nsmul_eq_mul,Nat.cast_pow,Finset.sum_comm] at he
    rw [Finset.sum_product]
    exact he
  have hj (x y : Slice R) (g : Gauges R) :
      ∑ i ∈ t, (F i x - F i y)^2 ≤
        s.card * (192 * (L:ℝ)^2) * temporalAction (x,gaugeAction R (y,g)) := by
    have he := Finset.sum_le_sum (s := s) fun p _ => test_cost p x y g
    rw [Finset.sum_const,nsmul_eq_mul,← mul_assoc] at he
    rw [Finset.sum_product]
    exact he
  have he := family_price hb (show R.Valid from ⟨hL,hL,hL⟩) hq hu hh
    (by positivity) hc ht t F (fun i => ⟨i.1.2,test_flip i.1 i.2⟩) hm hj
  have hp : (0:ℝ) < L := by exact_mod_cast (by omega : 0 < L)
  refine le_trans ?_ (mul_le_mul_of_nonneg_right
    (le_add_of_nonneg_right zero_le_one) (by positivity : 0 ≤ c+1))
  rw [div_mul_eq_mul_div,le_div_iff₀ hd]
  apply le_of_mul_le_mul_right _ (pow_pos hp 2)
  linarith only [he]

#print axioms family_price
#print axioms winding_price
end
end GapChain.Thermal
