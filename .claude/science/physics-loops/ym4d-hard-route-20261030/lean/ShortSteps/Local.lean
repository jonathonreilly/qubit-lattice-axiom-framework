import Ladder

namespace GapChain.ShortSteps
noncomputable section

/-- Couplings can cross either endpoint repeatedly. Work backwards
from any high value. The total rise required across r successive
sizes is at most the response bound times the interval length. -/
theorem time_cost {a b M : ℝ} (ha : 0 < a) (hab : a ≤ b) (hM : 0 ≤ M)
    {i : ℕ} (hi : pressure (size i) a ≤ high) (r : ℕ)
    (hend : high ≤ pressure (size (i+r)) b)
    (hbound : ∀ k, i < k → k ≤ i+r → ∀ x, a < x → x < b →
      low < pressure (size k) x → pressure (size k) x < high → excess (size k) x ≤ M) :
    (r:ℝ)*(high-low) ≤ M*(b-a) := by
  have hs (k : ℕ) (h : pressure (size k) a ≤ high) : pressure (size (k+1)) a ≤ low :=
    band_step ha (sizes k).1 (sizes k).2.1 (sizes k).2.2 h
  have h0 (j : ℕ) : pressure (size (i+j)) a ≤ high := by
    induction j with
    | zero => exact hi
    | succ j ih => exact (hs _ ih).trans (by linarith [spread])
  have hc (k : ℕ) : Continuous (pressure (size k)) :=
    continuous_iff_continuousAt.mpr fun x => (pressure_deriv _ _).continuousAt
  induction r generalizing b with
  | zero =>
    rw [Nat.cast_zero, zero_mul]
    exact mul_nonneg hM (sub_nonneg.mpr hab)
  | succ r ih =>
    let k := i+r
    change high ≤ pressure (size (k+1)) b at hend
    have hk : high ≤ pressure (size k) b := by
      by_contra! he
      have hl := band_step (ha.trans_le hab) (sizes k).1 (sizes k).2.1 (sizes k).2.2 he.le
      linarith [spread]
    obtain ⟨t,⟨hat,htb⟩,ht⟩ := intermediate_value_Icc hab (hc k).continuousOn
      (show high ∈ Set.Icc (pressure (size k) a) (pressure (size k) b) from ⟨h0 r,hk⟩)
    have prev := ih hat ht.ge fun j hj hj' x hx hx' =>
      hbound j hj (by omega) x hx (hx'.trans_le htb)
    have hlow := band_step (ha.trans_le hat) (sizes k).1 (sizes k).2.1 (sizes k).2.2 ht.le
    obtain ⟨u,htu,hu,hprev⟩ := first_hit (hc (k+1)) htb (hlow.trans_lt
      (by linarith [spread] : low < high)) hend
    have hub : u ≤ b := le_of_not_gt fun h => hend.not_gt (hprev b htb h)
    obtain ⟨x,htx,hxu,hlo,hhi,hp,hd⟩ := band_point (pressure_deriv _) htu
      (by linarith [spread] : low < high) hlow hu hprev
    have he := hbound (k+1) (by omega) le_rfl x (hat.trans_lt htx) (hxu.trans_le hub) hlo hhi
    have hcost : high-low ≤ (b-t)*M := ((div_le_iff₀ hp).mp hd).trans
      (mul_le_mul (sub_le_sub hub le_rfl) he hp.le (sub_nonneg.mpr htb))
    rw [Nat.cast_succ]
    linarith only [prev,hcost]

theorem large_response {a b M : ℝ} (ha : 0 < a) (hab : a ≤ b) (hM : 0 ≤ M)
    {i r : ℕ} (hi : pressure (size i) a ≤ high)
    (hend : high ≤ pressure (size (i+r)) b)
    (hshort : M*(b-a) < (r:ℝ)*(3/1235)) :
    ∃ k, i < k ∧ k ≤ i+r ∧ ∃ x, a < x ∧ x < b ∧
      low < pressure (size k) x ∧ pressure (size k) x < high ∧ M < excess (size k) x := by
  by_contra! h
  have hcost := time_cost ha hab hM hi r hend h
  exact hshort.not_ge ((mul_le_mul_of_nonneg_left spread (Nat.cast_nonneg r)).trans hcost)

#print axioms time_cost
#print axioms large_response
end
end GapChain.ShortSteps
