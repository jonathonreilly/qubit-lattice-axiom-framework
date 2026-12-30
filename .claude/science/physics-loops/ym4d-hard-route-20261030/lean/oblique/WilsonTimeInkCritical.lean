import WilsonTimeInkTail

/-!
There is a fixed mixture, with no dependence on the ring size,
for which the critical weighted local cost is bounded below
at every dyadic index where the stencil fits.
-/
noncomputable section
namespace ObliqueWilson.Time.Ink
open Regular

theorem share (k : ℕ) : (4:ℝ)^k ≤ 2*256^k*fraction k := by
  rw [fraction,show (2:ℝ)*256^k*(63/64*(1/64)^k) =
      2*(63/64)*(256*(1/64))^k by rw [mul_pow]; ring]
  norm_num

theorem floor {b N k : ℕ} (bp : 1 ≤ b) (fit : 2*(scale b k+8) < N) :
    signal b N b ≤ (16*4^8) * (256^k * localCost (signal b N) (scale b k)) := by
  have p : 1 ≤ scale b k := bp.trans (above k)
  have q : 0 < rate b k := by linarith only [(valid bp k).1]
  have v := lower p fit
  change 1 ≤ 1024 * 4^8 * (scale b k : ℝ)^2 * localCost (read (rate b k) N) (scale b k) at v
  have t : (scale b k : ℝ)^2 = (b:ℝ)^2 * 4^k := by
    rw [scale,Nat.cast_mul,Nat.cast_pow,Nat.cast_ofNat,mul_pow,← pow_mul,
      Nat.mul_comm k,pow_mul]
    norm_num
  rw [t] at v
  have w := mul_le_mul_of_nonneg_right (share k) (cost_pos q p fit)
  have z : (0:ℝ) < b := by exact_mod_cast bp
  apply le_trans _ (mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left
    (component bp N k _ p fit) (by positivity : (0:ℝ) ≤ 256^k)) (by positivity : (0:ℝ) ≤ 16*4^8))
  apply le_of_mul_le_mul_left _ (by positivity : 0 < 128*(b:ℝ)^2)
  linarith only [(reference bp N).2,v,mul_le_mul_of_nonneg_left w (sq_nonneg (b:ℝ))]

theorem heavy {b N k : ℕ} (bp : 1 ≤ b) (fit : 2*(scale b k+8) < N) :
    (1/(32*4^8)) * signal b N b < 256^k * localCost (signal b N) (scale b k) := by
  linarith only [(reference bp N).1,floor bp fit]

#print axioms share
#print axioms floor
#print axioms heavy
end ObliqueWilson.Time.Ink
