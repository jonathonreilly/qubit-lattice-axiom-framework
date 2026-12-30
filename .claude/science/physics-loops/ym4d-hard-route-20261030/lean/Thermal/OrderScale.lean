import Thermal.Exclusion

/-! The physical length per unit of the lowest tested order. -/

namespace GapChain.Thermal
open ShortSteps Filter
open YangMills YangMills.Construction SeparatedTuples LimitTheorem
noncomputable section

def Full (β : ℝ) (p q : ℕ) : Prop :=
  2 * missing (pressure (lengthAt p q)) β p q < q

def unitLength (a : ℝ) (q : ℕ) : ℝ := a * (24 * (4:ℝ)^q)

theorem unit_length (a : ℝ) (p q : ℕ) :
    a * (lengthAt p q : ℝ) = unitLength a q * ((4^p : ℕ):ℝ) := by
  rw [length_eq]
  unfold unitLength
  push_cast
  rw [pow_add]
  ring

theorem full_of_level {p q : ℕ} (hq : 448 ≤ q) {β : ℝ} (hβ : 0 < β)
    (hu : β ≤ 3/2 * (q:ℝ)) (hp : level (4^p) ≤ pressure (lengthAt p q) β) :
    Full β p q := by
  have hm := many_of_level (p := p) (q := q) hβ hp
  have hq' : (448:ℝ) ≤ q := by exact_mod_cast hq
  unfold Full
  exact_mod_cast (show 2 * (missing (pressure (lengthAt p q)) β p q : ℝ) < q by linarith)

theorem level_exp {k : ℕ} (hk : 16 ≤ k) :
    10082 * level k ≤ Real.exp (-(k:ℝ)) := by
  have he : (2:ℝ) ≤ Real.exp 1 := by linarith [Real.add_one_le_exp 1]
  have hb : 10082 ≤ Real.exp (k:ℝ) := by
    rw [← mul_one (k:ℝ), Real.exp_nat_mul]
    exact le_trans (by norm_num : (10082:ℝ) ≤ 2^16)
      ((pow_le_pow_right₀ (by norm_num : (1:ℝ) ≤ 2) hk).trans
        (pow_le_pow_left₀ (by norm_num) he k))
  have hl : 2 ≤ Real.log 16 := by
    rw [show (16:ℝ) = 2^4 by norm_num,Real.log_pow]
    push_cast
    linarith [Real.one_sub_inv_le_log_of_pos (by norm_num : (0:ℝ) < 2)]
  refine (mul_le_mul_of_nonneg_right hb (level_pos k).le).trans ?_
  rw [← Real.exp_log (level_pos k),← Real.exp_add,Real.exp_le_exp]
  unfold level
  rw [Real.log_pow,one_div,Real.log_inv]
  linarith [mul_le_mul_of_nonneg_left hl (Nat.cast_nonneg k)]

theorem order_upper {β a m : ℝ} {p q : ℕ} (hβ : 0 < β)
    (hp : 2 ≤ p) (hq : 448 ≤ q) (hu : β ≤ 3/2 * (q:ℝ))
    (hfit : m * unitLength a q ≤ 1) (hs : ¬ Full β p q) :
    10082 * pressure (lengthAt p q) β ≤ Real.exp (-(m*a)*lengthAt p q) := by
  have hl : pressure (lengthAt p q) β < level (4^p) :=
    lt_of_not_ge fun he => hs (full_of_level hq hβ hu he)
  have hk : 16 ≤ (4:ℕ)^p := Nat.pow_le_pow_right (by decide : 0 < 4) hp
  refine (mul_le_mul_of_nonneg_left hl.le (by norm_num : (0:ℝ) ≤ 10082)).trans
    ((level_exp hk).trans (Real.exp_le_exp.mpr ?_))
  rw [neg_mul,mul_assoc,unit_length]
  linarith [mul_le_mul_of_nonneg_right hfit (Nat.cast_nonneg (4^p))]

variable {L M : ℕ} {g₀ : ℝ} {K : ℕ → ℕ+} {ν : CutoffStates L K} {S : CumulantFamily}

def Loss (L M : ℕ) (g₀ : ℝ) (K : ℕ → ℕ+) (m : ℝ) : Prop :=
  ∃ᶠ j in atTop, ∃ p q : ℕ, 2 ≤ p ∧ 448 ≤ q ∧
    betaAt L M (K j) g₀ ≤ 3/2 * (q:ℝ) ∧ m * unitLength (mesh L K j) q ≤ 1 ∧
    ¬ Full (betaAt L M (K j) g₀) p q

theorem loss_gap (hL : Conventions.IsAdmissibleBlockingFactor L)
    (h : Inputs L M g₀ K ν S) {m : ℝ} (hm : 0 < m) (hs : Loss L M g₀ K m) :
    HasMassGap (centredOf S) m ∧ HasUniqueVacuum (centredOf S) := by
  apply upper_gap hL h hm
  unfold Loss at hs
  refine hs.mono ?_
  rintro j ⟨p,q,hp,hq,hu,hfit,hn⟩
  exact ⟨_,length_lower (by omega : 1 ≤ p) (by omega : 2 ≤ q),
    order_upper (h.beta_pos j) hp hq hu hfit hn⟩

theorem all_orders (hL : Conventions.IsAdmissibleBlockingFactor L)
    (h : Inputs L M g₀ K ν S) (hr : Excitation.Rich S) :
    ∃ D : ℝ, 0 < D ∧ ∀ᶠ j in atTop, ∀ p q : ℕ, 2 ≤ p → 448 ≤ q →
      betaAt L M (K j) g₀ ≤ 3/2 * (q:ℝ) → D * unitLength (mesh L K j) q ≤ 1 →
      Full (betaAt L M (K j) g₀) p q := by
  obtain ⟨D,hd,hl⟩ := lower_pressure hL h hr
  refine ⟨D,hd,?_⟩
  filter_upwards [hl] with j hj p q hp hq hu hfit
  by_contra hs
  have hn := length_lower (by omega : 1 ≤ p) (by omega : 2 ≤ q)
  exact (hj _ hn).not_ge (order_upper (h.beta_pos j) hp hq hu hfit hs)

#print axioms loss_gap
#print axioms all_orders
#print axioms unit_length
#print axioms full_of_level
#print axioms level_exp
#print axioms order_upper
end
end GapChain.Thermal
