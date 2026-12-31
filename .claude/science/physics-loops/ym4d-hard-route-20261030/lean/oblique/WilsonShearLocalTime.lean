import WilsonShearProbeConverse

/-! Signed time translates. The response polynomial for a single
copy has degree at most t⁴. The spacing is 1/(2 t⁵), so even a
pair of copies needs at most 1/t additional physical time. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear

open Polynomial

def bend : ℕ → Polynomial ℝ
  | 0 => X
  | m+1 => (C 2 * bend m - 1)^2

def width (j : ℕ) : ℕ := (2^j)^4
def tick (j : ℕ) := 1 / (2 * R j ^ 5)
def pulse (j : ℕ) : Polynomial ℝ := bend (2*j) ^ ((2^j)^2 : ℕ)

theorem deg (m : ℕ) : (bend m).natDegree ≤ 2^m := by
  induction m with
  | zero => simp [bend]
  | succ m ih =>
    rw [bend,natDegree_pow,pow_succ',mul_le_mul_iff_right₀ (by decide : 0 < (2:ℕ))]
    refine (natDegree_sub_le _ _).trans (max_le ?_ (by simp))
    exact natDegree_mul_le.trans (by simpa using ih)

theorem length (j : ℕ) : (pulse j).natDegree ≤ width j := by
  rw [pulse,natDegree_pow,width]
  apply (Nat.mul_le_mul_left _ (deg (2*j))).trans
  rw [mul_comm 2 j,pow_mul]
  exact le_of_eq (by ring)

theorem size (j : ℕ) : (width j:ℝ) = R j ^ 4 := by simp [width,R]

theorem span (j i : ℕ) (h : i ≤ 2*width j) :
    1 ≤ 1+(i:ℝ)*tick j ∧ 1+(i:ℝ)*tick j ≤ 1+1/R j := by
  have r := R_pos j
  have u : (i:ℝ) ≤ 2*(width j:ℝ) := by exact_mod_cast h
  rw [size] at u
  unfold tick
  refine ⟨le_add_of_nonneg_right (by positivity),add_le_add_right ?_ _⟩
  apply (mul_le_mul_of_nonneg_right u (by positivity : 0 ≤ 1/(2*R j^5))).trans
  exact le_of_eq (by field_simp)

theorem unit (m : ℕ) {x : ℝ} (hx : 0 ≤ x) (hy : x ≤ 1) :
    0 ≤ (bend m).eval x ∧ (bend m).eval x ≤ 1 := by
  induction m with
  | zero => simpa [bend] using And.intro hx hy
  | succ m ih =>
    rw [bend,eval_pow,eval_sub,eval_mul,eval_C,eval_one]
    exact ⟨sq_nonneg _, by nlinarith [ih.1,ih.2]⟩

#print axioms length
#print axioms span
#print axioms unit
end ObliqueWilson.Time.Shear.Probe.LocalTime
