import WilsonLazy

/-!
A finite trial with a simple residual, evaluated using just
moments of the alternating conditional averages.
-/
noncomputable section
open MeasureTheory YangMills.Wilson StressCharge
namespace ObliqueWilson.Wave
variable {N : ℕ} {G : GaugeModel} [NeZero N] [SecondCountableTopology G.Carrier]
  {μ : Measure (Field G N)} [IsFiniteMeasure μ] {T S : Op G N}

def candidate (T S : Op G N) (n : ℕ) (f : Obs G N) :=
  (1/16:ℝ) • (S^2) (((sums (lazyStep T S) n)^2) f)

omit [NeZero N] [SecondCountableTopology G.Carrier] in
theorem geo (A : Op G N) (n : ℕ) :
    (1-A)^2 * (sums A n)^2 = (1-A^n : Op G N)^2 := by
  have c : Commute A (sums A n) := by
    induction n with
    | zero => simp [sums]
    | succ n ih =>
      rw [sums,Finset.sum_range_succ]
      exact ih.add_right ((Commute.refl _).pow_right _)
  have e : (1-A) * sums A n = 1-A^n := by
    clear c
    induction n with
    | zero => simp [sums]
    | succ n ih =>
      rw [sums,Finset.sum_range_succ,mul_add,show (1-A) * ∑ j ∈ Finset.range n, A^j =
        1 - A^n from ih,pow_succ' A]
      rw [sub_mul,one_mul]
      abel
  rw [← ((Commute.one_left _).sub_left c).mul_pow,e]

variable (h : InversePair μ T S)
include h

theorem InversePair.square_step :
    (1-T)^2 * S = (4:ℝ) • (lazyStep T S - 1) := by
  ext f x
  have a : S (T f) = f := by rw [← Module.End.mul_apply,h.left,Module.End.one_apply]
  have b : T (S f) = f := by rw [← Module.End.mul_apply,h.right,Module.End.one_apply]
  simp only [lazyStep,half,pow_two,Module.End.mul_apply,LinearMap.smul_apply,
    LinearMap.add_apply,LinearMap.sub_apply,Module.End.one_apply,map_sub,map_smul,map_add,a,b,
    ContinuousMap.smul_apply,ContinuousMap.add_apply,ContinuousMap.sub_apply,smul_eq_mul]
  ring

theorem InversePair.solve (n : ℕ) (f : Obs G N) :
    ((1-T : Op G N)^4) (candidate T S n f) = ((1 - lazyStep T S ^ n : Op G N)^2) f := by
  have c : Commute T S := h.right.trans h.left.symm
  have a := congrArg (fun P : Op G N => P ^ 2) h.square_step
  have k : Commute ((1-T)^2) S := ((Commute.one_left S).sub_left c).pow_left 2
  rw [k.mul_pow,← pow_mul,smul_pow,show (2:ℕ)*2=4 by decide,
    show (lazyStep T S - 1)^2 = (1-lazyStep T S)^2 by
      rw [pow_two,pow_two]
      ext v x
      simp only [Module.End.mul_apply,LinearMap.sub_apply,Module.End.one_apply,map_sub,
        ContinuousMap.sub_apply]
      ring] at a
  rw [candidate,map_smul,← Module.End.mul_apply,a,LinearMap.smul_apply,smul_smul,
    show (1/16:ℝ)*4^2=1 by norm_num,one_smul,← Module.End.mul_apply,geo]

theorem InversePair.budget (m : ℕ) (f : Obs G N) :
    cost T (square μ) f (candidate T S (4^m) f) m ≤
      11 * total (lazyStep T S) f (test μ f) (4^m) := by
  let A := lazyStep T S
  let n := 4^m
  let v := candidate T S n f
  let q := (square μ).q
  let B := sums A n
  let b := total A f (test μ f) n
  have a : q v ≤ b := by
    have e : q ((B^2) f) = test μ f ((B^4) f) := by
      have sa : adj μ B B := h.self.sums n
      rw [show B^4 = B^2 * B^2 by noncomm_ring,Module.End.mul_apply]
      exact sa.pow 2 f ((B^2) f)
    have le : q ((B^2) f) ≤ b := e.le.trans (upper A f (test μ f) (h.decreasing f) n)
    change (square μ).q ((1/16:ℝ) • (S^2) ((B^2) f)) ≤ b
    rw [(square μ).scale,shift S _ h.reverse.iso]
    change _ * q ((B^2) f) ≤ b
    have z : 0 ≤ q ((B^2) f) := (square μ).pos _
    linarith only [le,z]
  have m₂ (j : ℕ) : q ((A^j) f) = moment A f (test μ f) (2*j) := by
    rw [moment,two_mul,pow_add,Module.End.mul_apply]
    exact h.self.pow j f ((A^j) f)
  have l : q ((A^(2*n)) f) ≤ q ((A^n) f) := by
    rw [m₂,m₂]
    exact h.decreasing f (by omega)
  have t : R m ^ 8 * q ((A^n) f) ≤ b := by
    have e : R m ^ 8 = (n:ℝ)^4 := by
      simp only [R,n,Nat.cast_pow,Nat.cast_ofNat]
      rw [← pow_mul,← pow_mul,show (4:ℝ) = 2^2 by norm_num,← pow_mul]
      congr 1
      ring
    rw [e,m₂]
    exact lower A f (test μ f) (h.decreasing f) n
  have er : f - ((1-T : Op G N)^4) v = (2:ℝ) • (A^n) f - (A^(2*n)) f := by
    rw [show ((1-T : Op G N)^4) v = ((1-A^n : Op G N)^2) f from h.solve n f, two_mul n,pow_add,
      pow_two,Module.End.mul_apply,Module.End.mul_apply]
    simp only [LinearMap.sub_apply,Module.End.one_apply,map_sub,two_smul]
    abel
  have d : q (f - ((1-T : Op G N)^4) v) ≤ 10 * q ((A^n) f) := by
    rw [er]
    have p := (square μ).para ((2:ℝ) • (A^n) f) ((A^(2*n)) f)
    rw [(square μ).scale] at p
    have z := (square μ).pos ((2:ℝ) • (A^n) f + (A^(2*n)) f)
    unfold q at *
    linarith only [p,z,l]
  change q v + R m ^ 8 * q (f - ((1-T : Op G N)^4) v) ≤ 11*b
  linarith only [a,t,mul_le_mul_of_nonneg_left d (pow_nonneg (R_pos m).le 8)]

#print axioms geo
#print axioms InversePair.solve
#print axioms InversePair.budget
end ObliqueWilson.Wave
