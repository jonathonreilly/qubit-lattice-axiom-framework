import WilsonAverage

/-!
The trial field can depend on the finite window. A regularized
least squares bound suffices, with no exact inversion assumption.
-/
noncomputable section
open StressCharge Finset
namespace ObliqueWilson.Wave
variable {V : Type*} [AddCommGroup V] [Module ℝ V]
  (T : Module.End ℝ V) (E : Form V) (iso : ∀ v, E.q (T v) = E.q v)

def cost (f u : V) (m : ℕ) :=
  E.q u + R m ^ 8 * E.q (f - ((1-T : Module.End ℝ V)^4) u)

include iso

theorem contraction (k : ℕ) (v : V) : E.q (avg T k v) ≤ E.q v := by
  induction k with
  | zero => simp [avg]
  | succ k ih =>
    let w := avg T k v
    let z := (T^(2^k)) w
    have e : E.q z = E.q w := shift T E iso _ _
    rw [avg,LinearMap.smul_apply,E.scale]
    change (1/2:ℝ)^2 * E.q (w+z) ≤ _
    change E.q w ≤ E.q v at ih
    linarith only [ih,E.para w z,E.pos (w-z),e]

theorem finite_cost (f u : V) (m : ℕ) :
    ∑ k ∈ range m, R k ^ 8 * E.q ((avg T k ^ 5) f) ≤ 512 * cost T E f u m := by
  let e := f - ((1-T : Module.End ℝ V)^4) u
  have each (k : ℕ) : R k ^ 8 * E.q ((avg T k ^ 5) f) ≤
      512 * (E.q (avg T k u) - E.q (avg T (k+1) u)) + 2 * R k ^ 8 * E.q e := by
    let B := avg T k
    let v := (B^5) (((1-T : Module.End ℝ V)^4) u)
    let w := (B^5) e
    have h (n : ℕ) : E.q ((B^n) e) ≤ E.q e := by
      induction n with
      | zero => simp
      | succ n ih => rw [pow_succ',Module.End.mul_apply]; exact (contraction T E iso _ _).trans ih
    have p : (B^5) f = v+w := by
      unfold w e v
      rw [map_sub]
      abel
    have a : E.q (v+w) ≤ 2 * E.q v + 2 * E.q e := by
      have b : E.q w ≤ E.q e := h 5
      linarith only [E.para v w,E.pos (v-w),b]
    have c : R k ^ 8 * E.q v ≤ 256 * (E.q (avg T k u) - E.q (avg T (k+1) u)) :=
      critical T E iso k u
    rw [p]
    linarith only [mul_le_mul_of_nonneg_left a (pow_nonneg (R_pos k).le 8),c]
  have s (n : ℕ) :
      ∑ k ∈ range n, R k ^ 8 * E.q ((avg T k ^ 5) f) ≤
      512 * (E.q u - E.q (avg T n u)) + 2 * R n ^ 8 * E.q e := by
    induction n with
    | zero => simp only [sum_range_zero,avg,Module.End.one_apply,sub_self,mul_zero,zero_add]
              exact mul_nonneg (by have := R_pos 0; positivity) (E.pos _)
    | succ n ih =>
      rw [sum_range_succ,R_succ]
      linarith only [ih,each n,mul_nonneg (pow_nonneg (R_pos n).le 8) (E.pos e)]
  change _ ≤ 512 * (E.q u + R m ^ 8 * E.q e)
  linarith only [s m,E.pos (avg T m u),mul_nonneg (pow_nonneg (R_pos m).le 8) (E.pos e)]

#print axioms contraction
#print axioms finite_cost
end ObliqueWilson.Wave
