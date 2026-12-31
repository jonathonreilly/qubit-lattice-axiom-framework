import WilsonSliceContrastRing

/-!
The two endpoint losses can be nearly the entire signal,
even when the signal at the two cuts is identical.
-/
noncomputable section
open Matrix
namespace ObliqueWilson.Time.Contrast

def retained (x y : ℝ) := (1-4*x*y)/(1-4*y^2)

theorem sum_entries (x y : ℝ) :
    (∑ i, ∑ j, (Q i j * mark i)^2 * T x j i / T y i j) =
      (1/4+x*(1/2))/(1/4+y*(1/2)) + (1/4+x*(-(1/2)))/(1/4+y*(-(1/2))) := by
  simp [Fintype.sum_prod_type,Q,T,mark]
  ring

theorem denom {y : ℝ} (p : 0 < y) (h : y < 1/2) : 0 < 1-4*y^2 := by
  linarith only [mul_self_lt_mul_self p.le h]

theorem evaluate (x y : ℝ) (p : 0 < y) (h : y < 1/2) :
    (∑ i, ∑ j, (Q i j * mark i)^2 * T x j i / T y i j) = 2 * retained x y := by
  rw [sum_entries,retained]
  have a : 0 < 1/4+y*(1/2) := by linarith
  have b : 0 < 1/4+y*(-(1/2)) := by linarith
  have c := denom p h
  rw [div_add_div _ _ a.ne' b.ne',← mul_div_assoc (2:ℝ),div_eq_div_iff (mul_pos a b).ne' c.ne']
  ring

variable {r : ℝ} (p : 0 < r) (h : r < 1/2) {H b s : ℕ} (pb : 0 < b) (bh : b < H)
  (sh : s < H)
include p h pb bh sh

theorem formula :
    keep r H b s = r^(2*s) * signal r H b * retained (r^(H-s)) (r^(H+s)) := by
  let a := r^(H-s)
  let c := r^(H+s)
  have f (x y : State) : weight r H s x y * predict r H b s x y ^ 2 =
      c^2 * ((Q x y * mark x)^2 * T a y x / T c x y) := by
    rw [sq,← mul_assoc,conditional p h (by omega),predict,moment_eq r pb (by omega),
      power r (by omega : 0 < H-s),power r (by omega : 0 < H+s)]
    unfold c a
    ring
  simp only [keep,f,← Finset.mul_sum]
  rw [evaluate _ c (by unfold c; positivity) (small p h (by omega)),
    signal_eq r pb bh,show c^2 = r^(2*H)*r^(2*s) by
      unfold c
      rw [← pow_mul,← pow_add,show (H+s)*2=2*H+2*s by omega]]
  unfold a c
  ring

theorem loss_floor (ps : 0 < s) :
    (1-r^(2*s))*signal r H b < loss r H b s := by
  have u : 0 < signal r H b := by
    rw [signal_eq r pb bh,norm_eq r (by omega)]
    positivity
  have t : retained (r^(H-s)) (r^(H+s)) < 1 := by
    have a : r^(H+s) < r^(H-s) := by
      rw [show H+s=H-s+2*s by omega,pow_add]
      exact mul_lt_of_lt_one_right (by positivity) (pow_lt_one₀ p.le (by linarith) (by omega))
    rw [retained,div_lt_one (denom (by positivity) (small p h (by omega)))]
    linarith only [mul_lt_mul_of_pos_right a (by positivity : 0 < r^(H+s))]
  rw [loss,formula p h pb bh sh]
  linarith only [mul_lt_mul_of_pos_left t (by positivity : 0 < r^(2*s)*signal r H b)]

#print axioms evaluate
#print axioms formula
#print axioms loss_floor
end ObliqueWilson.Time.Contrast
