import WilsonLazy

/-!
Reverse estimate by summation by parts. It applies to every
continuous trial, including choices unrelated to geometric sums.
-/
noncomputable section
open MeasureTheory YangMills.Wilson StressCharge Finset
namespace ObliqueWilson.Wave
variable {N : ℕ} {G : GaugeModel} [NeZero N] [SecondCountableTopology G.Carrier]
  {μ : Measure (Field G N)} [IsFiniteMeasure μ] {T S : Op G N}

def running (w : ℕ → ℝ) (j : ℕ) := ∑ i ∈ range (j+1), w i

theorem count_bound (j : ℕ) :
    count 4 j ≤ running (running (running (fun _ => 24))) j := by
  have p (n : ℕ) : running (fun _ => 24) n = 24 * (n+1:ℝ) := by
    rw [running,sum_const,card_range,nsmul_eq_mul,Nat.cast_add,Nat.cast_one,mul_comm]
  have q (n : ℕ) : running (running (fun _ => 24)) n = 12 * (n+1:ℝ) * (n+2:ℝ) := by
    induction n with
    | zero => norm_num [running]
    | succ n ih =>
      rw [running,sum_range_succ,show ∑ i ∈ range (n+1), running (fun _ => 24) i =
        12 * (n+1:ℝ) * (n+2:ℝ) from ih,p,Nat.cast_succ]
      ring
  have r (n : ℕ) : running (running (running (fun _ => 24))) n =
      4 * (n+1:ℝ) * (n+2:ℝ) * (n+3:ℝ) := by
    induction n with
    | zero => norm_num [running]
    | succ n ih =>
      rw [running,sum_range_succ,show ∑ i ∈ range (n+1), running (running (fun _ => 24)) i =
        4 * (n+1:ℝ) * (n+2:ℝ) * (n+3:ℝ) from ih,q,Nat.cast_succ]
      ring
  rw [r,count]
  linarith only [sq_nonneg (j:ℝ),Nat.cast_nonneg (α := ℝ) j]

theorem parts (w a : ℕ → ℝ) (hw : ∀ j, 0 ≤ w j) (ha : ∀ j, 0 ≤ a j) (n : ℕ) :
    (∑ j ∈ range n, running w j * (a j - a (j+1))) ≤ ∑ j ∈ range n, w j * a j := by
  have p (m : ℕ) :
      (∑ j ∈ range m, running w j * (a j - a (j+1))) +
        (∑ j ∈ range m, w j) * a m = ∑ j ∈ range m, w j * a j := by
    induction m with
    | zero => simp
    | succ m ih =>
      rw [sum_range_succ,sum_range_succ,sum_range_succ,running,sum_range_succ]
      linarith only [ih]
  exact (le_add_of_nonneg_right (mul_nonneg (sum_nonneg (fun i _ => hw i)) (ha n))).trans (p n).le

variable (μ T) in
def heat (v : Obs G N) (j : ℕ) := (square μ).q (((half T)^j) v)

variable (h : InversePair μ T S)
include h

theorem InversePair.delta (v : Obs G N) (j : ℕ) :
    heat μ T ((1-T : Op G N) v) j = 4 * (heat μ T v j - heat μ T v (j+1)) := by
  let z := ((half T)^j) v
  have p : Commute (half T) T := by
    change half T * T = T * half T
    rw [half,smul_mul_assoc,mul_smul_comm,add_mul,mul_add,one_mul,mul_one]
  have c := ((Commute.one_right _).sub_right (p.pow_left j)).eq
  rw [heat,← Module.End.mul_apply,c,Module.End.mul_apply,heat,heat,pow_succ' (half T),
    Module.End.mul_apply]
  change (square μ).q (z - T z) = 4 * ((square μ).q z - (square μ).q ((1/2:ℝ) • (z + T z)))
  rw [(square μ).scale]
  linarith only [(square μ).para z (T z),h.iso z]

theorem InversePair.sum_delta (v : Obs G N) (w : ℕ → ℝ) (hw : ∀ j, 0 ≤ w j) (n : ℕ) :
    ∑ j ∈ range n, running w j * heat μ T ((1-T : Op G N) v) j ≤
      4 * ∑ j ∈ range n, w j * heat μ T v j := by
  have a := parts w (heat μ T v) hw (fun _ => (square μ).pos _) n
  simp only [h.delta,mul_left_comm (running w _) 4,← mul_sum]
  exact mul_le_mul_of_nonneg_left a (by norm_num)

theorem InversePair.fourth (v : Obs G N) (n : ℕ) :
    ∑ j ∈ range n, count 4 j * heat μ T (((1-T : Op G N)^4) v) j ≤
      6144 * (square μ).q v := by
  let w := fun _ : ℕ => (24:ℝ)
  let D := 1 - T
  have a (j) : 0 ≤ w j := by norm_num [w]
  have b (j) : 0 ≤ running w j := sum_nonneg fun i _ => a i
  have c (j) : 0 ≤ running (running w) j := sum_nonneg fun i _ => b i
  have e : (∑ j ∈ range n, w j * heat μ T (D v) j) ≤ 96 * (square μ).q v := by
    have t : (∑ j ∈ range n, (heat μ T v j - heat μ T v (j+1))) = heat μ T v 0 - heat μ T v n := by
      induction n with
      | zero => simp
      | succ n ih => rw [sum_range_succ,ih]; ring
    simp only [D,w,h.delta,← mul_sum,t]
    have g : heat μ T v 0 = (square μ).q v := by simp [heat]
    have z : 0 ≤ heat μ T v n := (square μ).pos _
    linarith only [g,z]
  refine le_trans (sum_le_sum (fun j _ => mul_le_mul_of_nonneg_right (count_bound j)
    ((square μ).pos _))) ?_
  change (∑ j ∈ range n, running (running (running w)) j * heat μ T ((D^4) v) j) ≤ _
  rw [show D^4 = D * (D * (D * D)) by noncomm_ring]
  simp only [Module.End.mul_apply]
  linarith only [h.sum_delta (D (D (D v))) _ c n,h.sum_delta (D (D v)) _ b n,
    h.sum_delta (D v) _ a n,e]

theorem InversePair.comparison (f v : Obs G N) (m : ℕ) :
    total (lazyStep T S) f (test μ f) (4^m) ≤ 12288 * cost T (square μ) f v m := by
  let x := ((1-T : Op G N)^4) v
  let y := f - x
  let q := (square μ).q
  have bound (j : ℕ) : moment (lazyStep T S) f (test μ f) j ≤
      2 * heat μ T x j + 2 * q y := by
    let B := (half T)^j
    have a : B f = B x + B y := by unfold y; rw [map_sub]; abel
    have b : q (B y) ≤ q y := by
      rw [show q (B y) = moment (lazyStep T S) y (test μ y) j from (h.moment_sq y j).symm]
      simpa only [h.moment_sq,pow_zero,Module.End.one_apply] using h.decreasing y (Nat.zero_le j)
    rw [h.moment_sq]
    change q (B f) ≤ 2 * q (B x) + 2 * q y
    rw [a]
    unfold q at *
    linarith only [b,(square μ).para (B x) (B y),(square μ).pos (B x - B y)]
  have wt (n : ℕ) : ∑ j ∈ range n, count 4 j = (n:ℝ)^4 := by
    induction n with
    | zero => simp
    | succ n ih => rw [sum_range_succ,ih,Nat.cast_succ,count]; ring
  have p : ((↑(4^m : ℕ)):ℝ)^4 = R m ^ 8 := by
    simp only [R,Nat.cast_pow,Nat.cast_ofNat]
    rw [← pow_mul,← pow_mul,show (4:ℝ) = 2^2 by norm_num,← pow_mul]
    congr 1
    ring
  refine le_trans (sum_le_sum (fun j _ =>
    mul_le_mul_of_nonneg_left (bound j) (count_nn 4 j))) ?_
  simp only [mul_add,mul_left_comm (count 4 _) 2,sum_add_distrib,← mul_sum,← sum_mul,wt,p]
  have a : (∑ j ∈ range (4^m), count 4 j * heat μ T x j) ≤ 6144 * q v :=
    h.fourth v (4^m)
  change _ ≤ 12288 * (q v + R m ^ 8 * q y)
  have e : 0 ≤ R m ^ 8 * q y := mul_nonneg (pow_nonneg (R_pos _).le 8) ((square μ).pos _)
  linarith only [a,e]

#print axioms InversePair.comparison
#print axioms InversePair.delta
#print axioms InversePair.fourth
end ObliqueWilson.Wave
