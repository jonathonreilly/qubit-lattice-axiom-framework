import WilsonShearFiltered

/-! One and the same comparison covariance can miss the relative
test on every doubling in an arbitrarily long finite window. -/
noncomputable section
open Finset
namespace ObliqueWilson.Time.Shear.Comparison
open Smear (w)
variable {N t d : ℕ} [NeZero N]

theorem scaled (s : ℕ) (ht : 0 < t) (fit : t < N) :
    (s:ℝ)^3 * (2*d) * read N d t =
    ((s:ℝ)*sigma N t)^2 *
      (2*d*tail d (t:ZMod N) * ((s:ℝ)*line d (w (N:=N) t) (w t))) := by
  rw [read_eq ht fit]
  ring

theorem upper (hd : 0 < d) (ht : 0 < t) (fit : 2*t ≤ N) :
    (t:ℝ)^3 * (2*d) * read N d t ≤ 1 := by
  have a := Smear.square_mass (N:=N) ht fit
  have b := (filtered_line (N:=N) hd ht).2
  have c := mul_le_mul_of_nonneg_left b (Nat.cast_nonneg t)
  have h := (limits hd (t:ZMod N))
  have p : 0 ≤ (t:ℝ)*sigma N t := by unfold sigma; positivity
  have u : 2*d*tail d (t:ZMod N) ≤ 1 := by
    rw [mul_comm]
    exact (le_div_iff₀ (by positivity : 0 < 2*(d:ℝ))).mp h.2
  rw [scaled t ht (by omega)]
  have v := mul_le_one₀ u (mul_nonneg (Nat.cast_nonneg t)
    (line_bound hd (w (N:=N) t)).1) (c.trans a)
  exact mul_le_one₀ (pow_le_one₀ p a)
    (mul_nonneg (mul_nonneg (by positivity) h.1)
      (mul_nonneg (by positivity) (line_bound hd (w (N:=N) t)).1)) v

omit [NeZero N] in
theorem time_floor (hd : 0 < d) (slow : 32*t ≤ d) (fit : 2*t < N) :
    15/32 ≤ 2*d*tail d ((2*t:ℕ):ZMod N) := by
  have a : 15/16 ≤ q d ^ (2*t) := by
    have h := (decay hd).1
    unfold q at h ⊢
    rw [sub_eq_add_neg]
    refine le_trans ?_ (one_add_mul_le_pow (by linarith) _)
    have b : 32*(t:ℝ) ≤ d := by exact_mod_cast slow
    push_cast
    field_simp
    linarith only [b]
  have c : 0 ≤ q d ^ (N-2*t) := pow_nonneg (decay hd).1 _
  rw [tail,ZMod.val_natCast,Nat.mod_eq_of_lt fit]
  field_simp
  linarith only [a,c]

#print axioms scaled
#print axioms upper
#print axioms time_floor
end ObliqueWilson.Time.Shear.Comparison
