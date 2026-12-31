import Thermal.BoxLimit
import Thermal.SideCost

/-! A joint bound in coupling, spatial side and time period. The
constant from compactness no longer depends on the spatial side. -/

namespace GapChain.Thermal
open Wilson Wilson.Assembly
noncomputable section

theorem cube_cost {L : ℕ} (hL : 0 < L) :
    scaleCost (cube L) ≤ 1120 * (L:ℝ)^3 := by
  have hp : (1:ℝ) ≤ L := by exact_mod_cast hL
  unfold scaleCost ShortSteps.sites cube
  push_cast
  linarith only [pow_le_pow_left₀ zero_le_one hp 3]

theorem growing_trace :
    ∃ A : ℝ, 1 ≤ A ∧ ∀ L : ℕ, 3 ≤ L → ∀ β : ℝ, ∀ hb : 0 < β, 1 ≤ Real.log β →
      ∀ t : ℕ, 3 ≤ t → A * (L:ℝ)^2 * (t:ℝ)^2 * Real.log β ≤ β →
      1/42 < ((torusData β hb).spectrum (cube L)).thermal (2*t) := by
  obtain ⟨c,hc,ho⟩ := cube_floor
  refine ⟨1120/c+1,le_add_of_nonneg_left (by positivity),?_⟩
  intro L hL β hb hl t ht hw
  have hp : 0 < L := by omega
  have hβ : 1 ≤ β := by linarith [Real.log_le_sub_one_of_pos hb]
  have hx : 0 < Real.log β := by linarith
  have he : (1120/c) * (L:ℝ)^2 * (t:ℝ)^2 * Real.log β ≤ β :=
    le_trans (by linarith only [show 0 ≤ (L:ℝ)^2 * (t:ℝ)^2 * Real.log β by positivity]) hw
  refine trace_of_cost (R := cube L) ⟨hL,hL,hL⟩ (ho L hp) β hb hβ hl t ht ?_
  refine le_trans (mul_le_mul_of_nonneg_right
    (mul_le_mul_of_nonneg_right (cube_cost hp) hx.le) (sq_nonneg _)) ?_
  refine le_trans ?_ (mul_le_mul_of_nonneg_right he (show 0 ≤ c * L by positivity))
  exact le_of_eq (by field_simp)

theorem growing_gap :
    ∃ K : ℝ, 0 < K ∧ ∀ L : ℕ, 3 ≤ L → ∀ β : ℝ, ∀ hb : 0 < β, 1 ≤ Real.log β →
      ∀ r : ℝ, 0 < r → r ≤ 1 → K * (L:ℝ)^8 * (Real.log β)^3 ≤ β*r^2 →
      0 < ((torusData β hb).spectrum (cube L)).gap ∧
        ((torusData β hb).spectrum (cube L)).gap < (r : EReal) := by
  obtain ⟨A,hA,hs⟩ := growing_trace
  have ha : 0 < A := by linarith
  refine ⟨A * 1121^2,by positivity,?_⟩
  intro L hL β hb hl r hr hu h
  have hp : 0 < L := by omega
  have hv : (cube L).Valid := ⟨hL,hL,hL⟩
  have hβ : 1 ≤ β := by linarith [Real.log_le_sub_one_of_pos hb]
  have hx : 0 < Real.log β := by linarith
  let x := (L:ℝ)^3 * Real.log β
  have hx1 : 1 ≤ x := one_le_mul_of_one_le_of_one_le
    (one_le_pow₀ (by exact_mod_cast hp : (1:ℝ) ≤ L)) hl
  let t := ⌈1120*x/r⌉₊
  have htlo : 1120*x ≤ (t:ℝ)*r := (div_le_iff₀ hr).mp (Nat.le_ceil _)
  have hthi : (t:ℝ)*r ≤ 1121*x := by
    have hx0 : 0 < x := by linarith
    have hp' := Nat.ceil_lt_add_one (by positivity : 0 ≤ 1120*x/r)
    have hy : ((t:ℝ)-1)*r < 1120*x := (lt_div_iff₀ hr).mp (by unfold t; linarith)
    linarith
  have ht : 3 ≤ t := by
    have : (3:ℝ) ≤ t := by
      linarith [mul_le_of_le_one_right (Nat.cast_nonneg t : (0:ℝ) ≤ t) hu]
    exact_mod_cast this
  refine gap_of_ratio hv hb (ratio_of_trace hv hr hb hβ hl ht ?_ (hs L hL β hb hl t ht ?_))
  · refine le_trans (mul_le_mul_of_nonneg_right (cube_cost hp) hx.le) ?_
    unfold x at htlo
    linarith only [htlo]
  · apply le_of_mul_le_mul_right _ (pow_pos hr 2)
    refine le_trans ?_ h
    have hh := pow_le_pow_left₀ (by positivity) hthi 2
    unfold x at hh
    linarith only [mul_le_mul_of_nonneg_left hh
      (by positivity : 0 ≤ A*(L:ℝ)^2*Real.log β)]

#print axioms cube_cost
#print axioms growing_trace
#print axioms growing_gap
end
end GapChain.Thermal
