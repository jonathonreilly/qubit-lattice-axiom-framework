import Mathlib.Analysis.InnerProductSpace.l2Space
import Mathlib.Topology.Algebra.InfiniteSum.Order
import Mathlib.Topology.Algebra.InfiniteSum.Ring
import Mathlib.Tactic.Linarith

/-!
Cost of the half-period translation on a ring of identical blocks.
The ordinary and marked blocks may be noncommuting positive operators.
We assume spectral resolutions, trace sums and the sewing identity.
-/
noncomputable section
open scoped RealInnerProductSpace
namespace Oblique

theorem tangent {a x : ℝ} (ha : 0 ≤ a) (hx : 0 ≤ x) (n : ℕ) :
    a^n + n * (x-a) * a^(n-1) ≤ x^n := by
  induction n with
  | zero => simp
  | succ n ih =>
    have h : a^(n+1) + (↑(n+1) : ℝ) * (x-a) * a^(n+1-1) =
        (a^n + n * (x-a) * a^(n-1))*x - n * (x-a)^2 * a^(n-1) := by
      cases n with
      | zero => simp
      | succ k => simp only [Nat.add_sub_cancel, Nat.cast_add, Nat.cast_one, pow_succ]; ring
    rw [h, pow_succ x]
    exact (sub_le_self _ (by positivity)).trans (mul_le_mul_of_nonneg_right ih hx)

variable {I K J H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℝ H]

/-- An eigensystem for one positive block, with its m-th trace. -/
structure Block (I H : Type*) [NormedAddCommGroup H] [InnerProductSpace ℝ H]
    (m : ℕ) where
  op : H →L[ℝ] H
  basis : HilbertBasis I ℝ H
  val : I → ℝ
  nn : ∀ i, 0 ≤ val i
  symm : ∀ x y, ⟪x, op y⟫ = ⟪op x, y⟫
  eig : ∀ i, op (basis i) = val i • basis i
  tr : ℝ
  total : HasSum (fun i => val i ^ m) tr

variable {m : ℕ} (T : Block I H m) (B : Block K H m) (f : HilbertBasis J ℝ H)

theorem weights (u : HilbertBasis I ℝ H) {x : H} (hx : ‖x‖ = 1) :
    HasSum (fun i => ⟪u i,x⟫ ^ 2) 1 := by
  have h := u.hasSum_inner_mul_inner x x
  simp_rw [real_inner_comm (u _) x, ← sq, real_inner_self_eq_norm_sq x, hx, one_pow] at h
  exact h

def price (j : J) := ∑' i, T.val i ^ m * ⟪T.basis i,f j⟫ ^ 2

theorem prices : HasSum (price T f) T.tr ∧
    ∀ j, HasSum (fun i => T.val i ^ m * ⟪T.basis i,f j⟫ ^ 2) (price T f j) := by
  let w (i : I) (j : J) := T.val i ^ m * ⟪T.basis i,f j⟫ ^ 2
  have row (i : I) : HasSum (w i) (T.val i ^ m) := by
    have a := (weights f (T.basis.orthonormal.norm_eq_one i)).mul_left (T.val i ^ m)
    simpa only [mul_one,real_inner_comm (T.basis i) (f _)] using a
  have summ : Summable (Function.uncurry w) := by
    apply (summable_prod_of_nonneg (fun ij =>
      mul_nonneg (pow_nonneg (T.nn ij.1) m) (sq_nonneg _))).mpr
    exact ⟨fun i => (row i).summable, by
      change Summable (fun i => ∑' j, w i j)
      simp_rw [fun i => (row i).tsum_eq]
      exact T.total.summable⟩
  refine ⟨?_, fun j => (summ.prod_symm.prod_factor j).hasSum⟩
  have eq : ∑' j, price T f j = T.tr := by
    change ∑' j, ∑' i, w i j = T.tr
    rw [summ.tsum_comm]
    simp_rw [fun i => (row i).tsum_eq]
    exact T.total.tsum_eq
  exact eq ▸ (show Summable (price T f) from summ.prod_symm.prod).hasSum

theorem diag_bound (j : J) : 0 ≤ ⟪f j, T.op (f j)⟫ ∧
    ⟪f j, T.op (f j)⟫ ^ m ≤ price T f j := by
  let a := ⟪f j,T.op (f j)⟫
  let w := fun i => ⟪T.basis i,f j⟫ ^ 2
  have row : HasSum w 1 := weights T.basis (f.orthonormal.norm_eq_one j)
  have avg : HasSum (fun i => T.val i * w i) a := by
    have h := T.basis.hasSum_inner_mul_inner (f j) (T.op (f j))
    refine h.congr_fun ?_
    intro i
    rw [T.symm, T.eig, real_inner_smul_left, real_inner_comm (T.basis i) (f j)]
    dsimp [w]
    ring
  have pos := avg.nonneg (fun i => mul_nonneg (T.nn i) (sq_nonneg _))
  refine ⟨pos, ?_⟩
  have h := (row.mul_left (a^m)).add
    (((avg.sub (row.mul_left a)).mul_left (m:ℝ)).mul_right (a^(m-1)))
  simp only [mul_one, sub_self, mul_zero, zero_mul, add_zero] at h
  apply hasSum_le _ h ((prices T f).2 j)
  intro i
  change a^m*w i + ↑m * (T.val i*w i - a*w i) * a^(m-1) ≤ T.val i ^ m * w i
  linarith only [mul_le_mul_of_nonneg_right (tangent pos (T.nn i) m) (show 0 ≤ w i from sq_nonneg _)]

/-- The diagonal entries of the closing isometry can have either sign.
Only the perturbed transfer is diagonal in f. -/
theorem trace_bound {s z : ℝ} (hs : 0 ≤ s)
    (r : J → ℝ) (S : H → H) (iso : ∀ x, ‖S x‖ = ‖x‖)
    (eig : ∀ j, T.op (f j) - s • B.op (f j) = r j • f j)
    (total : HasSum (fun j => r j ^ m * ⟪f j,S (f j)⟫) z) :
    z ≤ T.tr + s ^ m * B.tr := by
  apply hasSum_le _ total ((prices T f).1.add ((prices B f).1.mul_left (s^m)))
  intro j
  have unit := f.orthonormal.norm_eq_one j
  have small := abs_real_inner_le_norm (f j) (S (f j))
  rw [iso, unit, one_mul] at small
  have e := congrArg (fun x => ⟪f j,x⟫) (eig j)
  simp only [inner_sub_right,real_inner_smul_right,real_inner_self_eq_norm_sq,unit,
    one_pow,mul_one] at e
  obtain ⟨u,t⟩ := diag_bound T f j
  obtain ⟨v,b⟩ := diag_bound B f j
  calc
    _ ≤ |r j ^ m * ⟪f j,S (f j)⟫| := le_abs_self _
    _ ≤ |r j| ^ m := by
      rw [abs_mul,abs_pow]
      exact mul_le_of_le_one_right (by positivity) small
    _ ≤ price T f j + s^m * price B f j := by
      rcases le_total 0 (r j) with h|h
      · rw [abs_of_nonneg h]
        exact le_add_of_le_of_nonneg
          ((pow_le_pow_left₀ h (by linarith [mul_nonneg hs v] : r j ≤ ⟪f j,T.op (f j)⟫) m).trans t)
          (mul_nonneg (pow_nonneg hs _) ((pow_nonneg v m).trans b))
      · rw [abs_of_nonpos h]
        apply le_add_of_nonneg_of_le ((pow_nonneg u m).trans t)
        refine (pow_le_pow_left₀ (neg_nonneg.mpr h) (show -r j ≤ s*⟪f j,B.op (f j)⟫ by
          linarith) m).trans ?_
        rw [mul_pow]
        exact mul_le_mul_of_nonneg_left b (pow_nonneg hs _)

#print axioms prices
#print axioms diag_bound
#print axioms trace_bound
end Oblique
