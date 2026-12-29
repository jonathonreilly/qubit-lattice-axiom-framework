import Crossing

open Filter MeasureTheory
open scoped Topology

namespace Phase
noncomputable section

theorem scaled_drop {x y z q c : ℝ} (hz : 0 ≤ z) (hy : z ≤ y) (hx : y ≤ x)
    (hc : 0 < c) (hq : 0 < q) (hq' : q < 1)
    (hlog : ∀ r : ℝ, 2*r*y ≤ z + r^2*x)
    (hh : ∀ n : ℕ, c*x^n ≤ z^n - 2*q*y^n + q^2*x^n) :
    (c/2)*(x-y) ≤ x - 2*y + z := by
  rcases hx.eq_or_lt with he | hs
  · rw [he,sub_self,mul_zero]
    linarith only [hlog 1,he]
  have hn := hz.trans hy
  have hp := hn.trans_lt hs
  have hl : (y/x)^2 ≤ z/x := by
    have ht := hlog (y/x)
    field_simp at ht ⊢
    linarith only [ht]
  have hh' (n : ℕ) : c ≤ (z/x)^n - 2*q*(y/x)^n + q^2 := by
    rw [div_pow,div_pow]
    have hp' : 0 < x^n := pow_pos hp _
    field_simp
    linarith only [hh n]
  have h := drop_ratio (div_nonneg hn hp.le) ((div_lt_one hp).mpr hs)
    (div_nonneg hz hp.le) ((div_le_one hp).mpr (hy.trans hx)) hc hq hq' hl hh'
  field_simp at h
  linarith only [h]

theorem telescope_drop {a : ℕ → ℝ} {c : ℝ} (hc : 0 < c)
    (h : ∀ k, c * (a k - a (k+1)) ≤ a k - 2*a (k+1) + a (k+2))
    (hd : Antitone a) (ht : ∀ ε > 0, ∃ k, a k ≤ ε) :
    a 1 ≤ (1-c) * a 0 := by
  let f (k : ℕ) := c*a k - (a k - a (k+1))
  have hm : Monotone f := by
    apply monotone_nat_of_le_succ
    intro k
    unfold f
    linarith only [h k]
  suffices he : f 0 ≤ 0 by unfold f at he; linarith only [he]
  by_contra! hh
  obtain ⟨k,hk⟩ := ht _ (div_pos (half_pos hh) hc)
  have hx := (le_div_iff₀' hc).mp hk
  have hl : f 0 ≤ f k := hm (Nat.zero_le _)
  unfold f at hl hh hx
  linarith only [hh,hx,hl,hd (Nat.le_succ k)]

#print axioms scaled_drop
#print axioms telescope_drop
end
end Phase
