import WilsonShearCube

/-! Geometric law reduced modulo the period. Its characteristic
function on each lattice character agrees with the infinite sum. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear
open Fold Wave Response Columns
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ)
namespace Smear
variable {t B : ℕ}

def q (t : ℕ) : ℝ := t / ((t:ℝ)+1)

def w (t : ℕ) (z : ZMod N) : ℝ :=
  q t ^ z.val / (((t:ℝ)+1) * (1-q t ^ N))

omit [NeZero N] in
theorem tail_third (ht : 0 < t) (fit : 2*t ≤ N) : 3 * q t ^ N ≤ 1 := by
  have p : 0 < (t:ℝ) := by positivity
  have a : 2*(t:ℝ) ≤ (N:ℝ) := by exact_mod_cast fit
  have h : 3 ≤ (1+1/(t:ℝ))^N := by
    have v : 0 ≤ 1/(t:ℝ) := by positivity
    refine le_trans ?_ (one_add_mul_le_pow (by linarith : -2 ≤ 1/(t:ℝ)) N)
    field_simp
    linarith
  have u : (1+1/(t:ℝ)) * q t = 1 := by unfold q; field_simp
  apply (mul_le_mul_of_nonneg_right h (show 0 ≤ q t ^ N by unfold q; positivity)).trans
  rw [← mul_pow,u,one_pow]

theorem geom {K : Type*} [CommRing K] (x : K) :
    (∑ z : ZMod N, x ^ z.val) * (1-x) = 1-x^N := by
  have h : ∑ z : ZMod N, x ^ z.val = ∑ i ∈ range N, x ^ i := by
    refine sum_bij (fun z _ => z.val) (fun z _ => mem_range.mpr z.val_lt)
      (fun _ _ _ _ he => ZMod.val_injective N he) ?_ (fun _ _ => rfl)
    exact fun i hi => ⟨(i : ZMod N),mem_univ _,
      (ZMod.val_natCast N i).trans (Nat.mod_eq_of_lt (mem_range.mp hi))⟩
  rw [h]
  linear_combination -(geom_sum_mul x N)

theorem q_lt : q t ^ N < 1 :=
  pow_lt_one₀ (by unfold q; positivity)
    (by unfold q; rw [div_lt_one (by positivity)]; linarith) (NeZero.ne N)

theorem w_pos (ht : 0 < t) (z : ZMod N) : 0 < w t z := by
  have a := sub_pos.mpr (q_lt (t:=t) (N:=N))
  have b : 0 < q t := by unfold q; positivity
  unfold w
  positivity

theorem characteristic (t : ℕ) (u : ℂ) (hu : u ^ N = 1) :
    (∑ z : ZMod N, (w t z : ℂ) * u ^ z.val) * (1 + (t:ℂ)*(1-u)) = 1 := by
  have a : (1:ℂ)-(q t:ℂ)^N ≠ 0 := by
    exact_mod_cast (sub_pos.mpr (q_lt (N:=N) (t:=t))).ne'
  have b : (t:ℂ)+1 ≠ 0 := by exact_mod_cast (show (t:ℝ)+1 ≠ 0 by positivity)
  have c : 1+(t:ℂ)*(1-u) = ((t:ℂ)+1)*(1-q t*u) := by
    unfold q
    push_cast
    field_simp
    ring
  have h := geom (N:=N) ((q t:ℂ)*u)
  rw [mul_pow,hu,mul_one] at h
  simp only [w,Complex.ofReal_div,Complex.ofReal_mul,Complex.ofReal_pow,
    Complex.ofReal_add,Complex.ofReal_natCast,Complex.ofReal_one,Complex.ofReal_sub,
    div_mul_eq_mul_div,← mul_pow,← sum_div,c]
  field_simp
  exact h

theorem mass (t : ℕ) : ∑ z : ZMod N, w t z = 1 := by
  have h := characteristic (N:=N) t 1 (one_pow N)
  apply Complex.ofReal_injective
  simpa using h

theorem square_mass (ht : 0 < t) (fit : 2*t ≤ N) :
    (t:ℝ) * ∑ z : ZMod N, w t z ^ 2 ≤ 1 := by
  have u := sub_pos.mpr (q_lt (N:=N) (t:=t))
  have v := tail_third (N:=N) ht fit
  have a : (1-q t^2) * ((t:ℝ)+1)^2 = 2*t+1 := by
    unfold q
    field_simp
    ring
  have s : (∑ z : ZMod N, w t z ^ 2) * ((2*t+1)*(1-q t ^ N)) = 1+q t ^ N := by
    have h := geom (N:=N) (q t^2)
    rw [pow_right_comm (q t) 2 N] at h
    simp only [w,div_pow,← sum_div,pow_right_comm (q t) _ 2]
    rw [← a]
    field_simp
    linear_combination h
  apply le_of_mul_le_mul_right _ (show 0 < (2*(t:ℝ)+1)*(1-q t^N) by positivity)
  rw [mul_assoc,s,one_mul]
  linarith only [u,mul_le_mul_of_nonneg_left v (Nat.cast_nonneg t : (0:ℝ) ≤ t)]

#print axioms tail_third
#print axioms w_pos
#print axioms characteristic
#print axioms mass
#print axioms square_mass
end Smear
end ObliqueWilson.Time.Shear
