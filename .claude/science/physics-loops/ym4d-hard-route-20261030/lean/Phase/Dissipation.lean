import Quartic
import Tail

/-! A nonlinear lower bound on the loss in one step. The powers
are tested against the scalar comparison of Excitation. -/

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Phase
noncomputable section

theorem tradeoff {a u B : ℝ} (ha : 0 ≤ a)
    (h : ∀ n : ℕ, ((n:ℝ)+1)^4 * (a - n*u) ≤ B^2) :
    a^5 ≤ 32 * B^2 * u^4 := by
  rcases ha.eq_or_lt with rfl | ha
  · rw [zero_pow (by decide : 5 ≠ 0)]
    positivity
  have hu : 0 < u := by
    by_contra! hneg
    obtain ⟨n,hn⟩ := exists_nat_gt (B^2/a)
    have ht : (n:ℝ) ≤ ((n:ℝ)+1)^4 := by
      linarith only [Nat.cast_nonneg (α := ℝ) n, sq_nonneg (n:ℝ),
        pow_nonneg (Nat.cast_nonneg (α := ℝ) n) 3, pow_nonneg (Nat.cast_nonneg (α := ℝ) n) 4]
    have hb : a ≤ a - n*u := by
      linarith only [mul_nonpos_of_nonneg_of_nonpos (Nat.cast_nonneg (α := ℝ) n) hneg]
    exact ((div_lt_iff₀ ha).mp hn).not_ge
      ((mul_le_mul ht hb ha.le (by positivity)).trans (h n))
  let n := ⌊a/(2*u)⌋₊
  have hp : 0 < 2*u := by positivity
  have hl : (n:ℝ)*(2*u) ≤ a := (le_div_iff₀ hp).mp (Nat.floor_le (div_pos ha hp).le)
  have ht : a < ((n:ℝ)+1)*(2*u) := (div_lt_iff₀ hp).mp (Nat.lt_floor_add_one _)
  have hb : ((n:ℝ)+1)^4 * (a/2) ≤ B^2 :=
    (mul_le_mul_of_nonneg_left (show a/2 ≤ a - n*u by linarith only [hl])
      (by positivity)).trans (h n)
  calc
    a^5 = a^4 * a := pow_succ a 4
    _ ≤ (((n:ℝ)+1)*(2*u))^4 * a :=
      mul_le_mul_of_nonneg_right (pow_le_pow_left₀ ha.le ht.le _) ha.le
    _ = 32 * (((n:ℝ)+1)^4 * (a/2)) * u^4 := by ring
    _ ≤ 32 * B^2 * u^4 := mul_le_mul_of_nonneg_right
      (mul_le_mul_of_nonneg_left hb (by norm_num)) (by positivity)

theorem forward_line {a : ℕ → ℝ} (h : Curvature a 1) (k n : ℕ) :
    a k - n*(a k - a (k+1)) ≤ a (k+n) := by
  induction n with
  | zero => simp
  | succ n ih =>
    have hs := increasing zero_lt_one h (Nat.le_add_right k n)
    simp only [slope,one_pow,div_one,one_mul] at hs
    rw [Nat.cast_succ,show k + (n+1) = k+n+1 by omega]
    linarith only [ih,hs]

variable {A : DecompositionData} {B : ℝ} {Z : PositiveSpan}

theorem dissipation (hs : ∀ ξ, HasUniqueVacuum (A.comp ξ)) (hw : Weighted A Z B)
    (ξ : A.space) (k : ℕ) :
    obs (A.comp ξ) Z k ^ 5 ≤ 32 * B^2 *
      (obs (A.comp ξ) Z k - obs (A.comp ξ) Z (k+1))^4 := by
  have hn (i) : 0 ≤ obs (A.comp ξ) Z i := by rw [← square (hs ξ)]; exact sq_nonneg _
  apply tradeoff (hn k)
  intro n
  have ht := obs_curved (hs ξ) Z 1
  have hl : ((n:ℝ)+1)^4 ≤ (((k+n:ℕ):ℝ)+1)^4 := by
    apply pow_le_pow_left₀ (by positivity)
    rw [Nat.cast_add]
    linarith only [Nat.cast_nonneg (α := ℝ) k]
  have hu := pow_le_pow_left₀ (show 0 ≤ (((k+n:ℕ):ℝ)+1)^2 * sizeAt (A.comp ξ) Z (k+n)
    from mul_nonneg (sq_nonneg _) (Real.sqrt_nonneg _)) (hw ξ (k+n)) 2
  rw [mul_pow,square (hs ξ),← pow_mul] at hu
  exact (mul_le_mul_of_nonneg_left (forward_line ht k n) (by positivity)).trans
    ((mul_le_mul_of_nonneg_right hl (hn (k+n))).trans hu)

theorem small_initial (hs : ∀ ξ, HasUniqueVacuum (A.comp ξ)) (hw : Weighted A Z B)
    (ξ : A.space) {r : ℝ} (he : 0 < defect (A.comp ξ) r Z 0) :
    obs (A.comp ξ) Z 0 ≤ 32 * B^2 * (1-r)^4 := by
  let a := obs (A.comp ξ) Z 0
  let b := obs (A.comp ξ) Z 1
  have hb : b ≤ a := by
    obtain ⟨_,hr,_⟩ := hs ξ
    unfold a b
    rw [readout hr,readout hr]
    exact decreasing (dynamics hr) _ (Nat.zero_le 1)
  have h : r*a < b := sub_pos.mp he
  have ha : 0 < a := lt_of_le_of_ne (by unfold a; rw [← square (hs ξ)]; exact sq_nonneg _)
    (fun e => by rw [← e,mul_zero] at h; exact h.not_ge (hb.trans_eq e.symm))
  have hl : a-b ≤ (1-r)*a := by linarith only [h]
  have hd : a^5 ≤ 32 * B^2 * (a-b)^4 := dissipation hs hw ξ 0
  apply le_of_mul_le_mul_right _ (pow_pos ha 4)
  change a * a^4 ≤ 32 * B^2 * (1-r)^4 * a^4
  rw [← pow_succ',mul_assoc (32 * B^2),← mul_pow]
  exact hd.trans (mul_le_mul_of_nonneg_left
    (pow_le_pow_left₀ (sub_nonneg.mpr hb) hl _) (by positivity))

theorem comparison_loss (k : ℕ) : 6 * (diff slow k - diff slow (k+1))^4 ≤
    256 * diff slow k ^ 5 := by
  let a := diff slow k
  have ha : 0 < a := by unfold a; rw [slow_diff]; positivity
  have he : diff slow k - diff slow (k+1) = (4/((k:ℝ)+5))*a := by
    rw [slow_ratio]
    unfold a
    field_simp
    ring
  have hl : 6 / ((k:ℝ)+5)^4 ≤ a := by
    unfold a
    rw [slow_diff,show ((k:ℝ)+5)^4 = ((k:ℝ)+5)*(k+5)*(k+5)*(k+5) by ring]
    gcongr <;> linarith
  rw [he,mul_pow,div_pow]
  change 6 * (4^4/((k:ℝ)+5)^4 * a^4) ≤ 256 * a^5
  calc
    _ = 256 * (6/((k:ℝ)+5)^4) * a^4 := by ring
    _ ≤ 256 * a * a^4 := mul_le_mul_of_nonneg_right
      (mul_le_mul_of_nonneg_left hl (by norm_num)) (by positivity)
    _ = 256 * a^5 := by ring

#print axioms tradeoff
#print axioms forward_line
#print axioms dissipation
#print axioms small_initial
#print axioms comparison_loss
end
end Phase
