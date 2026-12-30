import WilsonTimeInkRate

/-!
Sample a rate first, then a ring at that rate. The weights
sum to one independently of the period and the marked sites.
The test functions can depend on every label in the ring.
-/
noncomputable section
open Finset
namespace ObliqueWilson.Time.Ink

def fraction (k : ℕ) : ℝ := (63/64)*(1/64)^k

theorem fp (k : ℕ) : 0 < fraction k := by unfold fraction; positivity

theorem finite : Summable fraction :=
  (summable_geometric_of_lt_one (by norm_num : (0:ℝ) ≤ 1/64) (by norm_num)).mul_left _

theorem unit : ∑' k, fraction k = 1 := by
  unfold fraction
  rw [tsum_mul_left,tsum_geometric_of_lt_one (by norm_num) (by norm_num)]
  norm_num

def scale (b k : ℕ) := b * 2^k
def rate (b k : ℕ) := speed (scale b k)

variable {b m n : ℕ} (bp : 1 ≤ b)

def mix (b m n : ℕ) (F : Letter → Word m → Letter → Word n → ℝ) :=
  ∑' k, fraction k * avg (rate b k) m n F

include bp

omit bp in
theorem above (k : ℕ) : b ≤ scale b k := by
  exact Nat.le_mul_of_pos_right _ (by positivity)

theorem valid (k : ℕ) : 1/2 ≤ rate b k ∧ rate b k < 1 := range (bp.trans (above k))

omit bp in
theorem positive_avg {r : ℝ} (lo : 1/2 ≤ r) (hi : r ≤ 1)
    {F G : Letter → Word m → Letter → Word n → ℝ} (h : ∀ a x d y, F a x d y ≤ G a x d y) :
    avg r m n F ≤ avg r m n G :=
  sum_le_sum fun a _ => sum_le_sum fun x _ => sum_le_sum fun d _ => sum_le_sum fun y _ =>
    mul_le_mul_of_nonneg_right (h a x d y) (prob lo hi m n a d x y)

theorem exists_avg (F : Letter → Word m → Letter → Word n → ℝ) :
    Summable (fun k => fraction k * avg (rate b k) m n F) := by
  obtain ⟨B,h⟩ := Finite.exists_le (fun p : Letter × Word m × Letter × Word n =>
    |F p.1 p.2.1 p.2.2.1 p.2.2.2|)
  apply Summable.of_norm
  refine Summable.of_nonneg_of_le (fun _ => norm_nonneg _) ?_ (finite.mul_right B)
  intro k
  rw [Real.norm_eq_abs,abs_mul,abs_of_pos (fp _)]
  apply mul_le_mul_of_nonneg_left _ (fp _).le
  have e (c : ℝ) : avg (rate b k) m n (fun _ _ _ _ => c) = c := by
    have a := congrArg (c * ·) (probability (valid bp k).1 m n)
    simpa only [avg,mul_sum,one_mul,mul_one] using a
  have v := valid bp k
  exact abs_le.mpr ⟨(e (-B)).symm.le.trans (positive_avg v.1 v.2.le
    (fun a x d y => (abs_le.mp (h (a,x,d,y))).1)),
    (positive_avg v.1 v.2.le (fun a x d y => (abs_le.mp (h (a,x,d,y))).2)).trans (e B).le⟩

theorem mixture (m n : ℕ) (z : ℝ) :
    mix b m n (fun a x d y => z^(a.val + degree x + d.val + degree y)) =
      scalar z ^ (m+n+2) := by
  unfold mix
  simp_rw [fun k => pgf (valid bp k).1 m n z]
  rw [tsum_mul_right,unit,one_mul]

theorem rp (n : ℕ) (F : Letter → Letter → Word n → ℝ) :
    0 ≤ mix b n n (fun a x d y => F a d x * F a d y) := by
  apply tsum_nonneg
  intro k
  apply mul_nonneg (fp k).le
  apply (reflect (valid bp k).1 (valid bp k).2.le n F).trans_eq
  exact sum_congr rfl fun _ _ => sum_comm

theorem normal (m n : ℕ) : mix b m n (fun _ _ _ _ => 1) = 1 := by
  simpa [show scalar 1 = 1 by norm_num [scalar]] using mixture bp m n 1

theorem linear (F G : Letter → Word m → Letter → Word n → ℝ) (c : ℝ) :
    mix b m n (fun a x d y => c * F a x d y + G a x d y) = c * mix b m n F + mix b m n G := by
  have u := (exists_avg bp F).mul_left c
  have h (k) : avg (rate b k) m n (fun a x d y => c * F a x d y + G a x d y) =
      c * avg (rate b k) m n F + avg (rate b k) m n G := by
    simp only [avg,add_mul,mul_sum,mul_assoc,sum_add_distrib]
  unfold mix
  rw [← tsum_mul_left,← u.tsum_add (exists_avg bp G)]
  apply tsum_congr
  intro k
  rw [h,mul_add,mul_left_comm]

#print axioms unit
#print axioms exists_avg
#print axioms mixture
#print axioms rp
#print axioms normal
#print axioms linear
end ObliqueWilson.Time.Ink
