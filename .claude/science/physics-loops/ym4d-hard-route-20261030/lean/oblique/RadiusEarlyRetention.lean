import RadiusEarlySite

/-! Any signal at a separation from three through s+1 propagates to separation 2s. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace ReturnPath
open Local

variable {B r s : ℕ} (per : N = 2*B)

theorem ceiling_all (d : ℕ) : V β (clover N) d ≤ 4 := by
  unfold V
  linarith only [Columns.low β 2 (clover N) (d:ZMod N),Shear.moment β N]

include per

theorem keep_even (lo : 2 ≤ r) (rs : r ≤ s) (hi : s+3 ≤ B)
    {c : ℝ} (cp : 1 ≤ c) (start : 4 ≤ c * V β (clover N) (2*r)) :
    4 ≤ c^s * V β (clover N) (2*s) := by
  let u (i : ℕ) := V β (clover N) (2*i)
  have pos (i : ℕ) (l : 1 ≤ i) (k : i ≤ s) : 0 ≤ u i :=
    even_pos β per Shear.odd l (by omega)
  have cvx (i : ℕ) (l : 2 ≤ i) (k : i+1 ≤ s) : u i ^ 2 ≤ u (i-1) * u (i+1) := by
    have t := even_mid β per Shear.odd (i:=i-1) (j:=i+1) (by omega) (by omega)
      (by omega) (by omega)
    rwa [show i-1+(i+1) = 2*i by omega] at t
  have cpos : 0 < c := zero_lt_one.trans_le cp
  have run (i : ℕ) (l : r ≤ i) (k : i ≤ s) :
      4 ≤ c^i * u i ∧ u (i-1) ≤ c * u i := by
    induction i, l using Nat.le_induction with
    | base =>
      refine ⟨start.trans (mul_le_mul_of_nonneg_right ?_ (pos r (by omega) rs)),
        (ceiling_all β _).trans start⟩
      simpa only [pow_one] using pow_le_pow_right₀ cp (show 1 ≤ r by omega)
    | succ i a ih =>
      obtain ⟨v,w⟩ := ih (by omega)
      have p := pos_of_mul_pos_right (lt_of_lt_of_le (by norm_num : (0:ℝ) < 4) v)
        (by positivity)
      have z : u i ≤ c * u (i+1) := by
        apply le_of_mul_le_mul_left _ p
        rw [← sq]
        exact (cvx i (by omega) k).trans ((mul_le_mul_of_nonneg_right w
          (pos _ (by omega) k)).trans_eq (by ring))
      refine ⟨v.trans ?_,z⟩
      rw [pow_succ,mul_assoc]
      exact mul_le_mul_of_nonneg_left z (by positivity)
  exact (run s rs le_rfl).1

theorem propagate (lo : 3 ≤ r) (rs : r ≤ s+1) (hi : s+3 ≤ B)
    {c : ℝ} (cp : 1 ≤ c) (start : 4 ≤ c * |V β (clover N) r|) :
    4 ≤ (c^2)^s * V β (clover N) (2*s) := by
  have t := even_mid β per Shear.odd (i:=1) (j:=r-1) le_rfl (by omega) (by omega) (by omega)
  rw [show 1+(r-1) = r by omega] at t
  have u := t.trans (mul_le_mul_of_nonneg_right (ceiling_all β _)
    (even_pos β per Shear.odd (by omega) (by omega)))
  have a := pow_le_pow_left₀ (by norm_num) start 2
  rw [mul_pow,sq_abs] at a
  refine keep_even β per (r:=r-1) (by omega) (by omega) hi (one_le_pow₀ cp) ?_
  linarith only [a,mul_le_mul_of_nonneg_left u (sq_nonneg c)]

#print axioms ceiling_all
#print axioms keep_even
#print axioms propagate
end ReturnPath
end ObliqueWilson.Time.Staple.Radius
