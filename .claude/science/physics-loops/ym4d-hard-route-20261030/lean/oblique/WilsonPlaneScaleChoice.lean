import WilsonPlaneComponent

/-! For amplitude K^k take a patch of radius 2 K^(4k+2)+3
in lattice units. Its physical radius tends to zero. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Tangent
open Fold Wave Information Information.Junction Information.Patch Overlap.Two
open Response
attribute [local instance] Response.countable Response.prob

variable {N : ℕ} [NeZero N]
open Filter

def size (k K : ℕ) := K^(4*k+2)

def radius (k K : ℕ) := 2*size k K+3

theorem shrinking (L k : ℕ) (h : 1 < L) :
    Tendsto (fun K => (radius k K:ℝ) / (L:ℝ)^K) atTop (nhds 0) := by
  have a : (1:ℝ) < L := by exact_mod_cast h
  have x := tendsto_pow_const_div_const_pow_of_one_lt (4*k+2) a
  have y := tendsto_pow_const_div_const_pow_of_one_lt 0 a
  simpa only [radius,size,Nat.cast_add,Nat.cast_mul,Nat.cast_pow,Nat.cast_ofNat,pow_zero,
    add_div,mul_zero,add_zero,← mul_div_assoc,mul_one] using
    (x.const_mul 2).add (y.const_mul 3)

theorem growth (k K : ℕ) (h : 3 ≤ K) : 3 ≤ size k K :=
  h.trans (Nat.le_self_pow (by omega) _)

theorem poly_estimate (k K : ℕ) (h : 3 ≤ K) {β b : ℝ} (pos : 1 ≤ β)
    (lin : β ≤ b*K) :
    (K:ℝ)^(2*k) * price β (size k K) ≤ 51360 * Real.sqrt (110592*b / K) := by
  have v : 0 < (K:ℝ) := by exact_mod_cast (show 0 < K by omega)
  have p : 0 < β := by linarith
  have w : 0 < b := pos_of_mul_pos_left (p.trans_le lin) v.le
  unfold price size
  rw [Nat.cast_pow]
  apply le_of_sq_le_sq _ (by positivity)
  rw [mul_pow,mul_pow,Real.sq_sqrt (by positivity),mul_pow,Real.sq_sqrt (by positivity),
    ← pow_mul,show 2*k*2=4*k by omega,pow_add]
  field_simp
  linarith only [lin]

theorem error_limit (b : ℝ) :
    Tendsto (fun K : ℕ => 18 * (51360 * Real.sqrt (110592*b / K))) atTop (nhds 0) := by
  simpa only [Real.sqrt_zero,mul_zero] using
    (((tendsto_const_div_atTop_nhds_zero_nat (110592*b)).sqrt).const_mul 51360).const_mul 18

#print axioms shrinking
#print axioms poly_estimate
#print axioms error_limit
end ObliqueWilson.Time.Tangent
