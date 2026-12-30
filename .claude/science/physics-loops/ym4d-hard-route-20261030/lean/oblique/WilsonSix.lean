import WilsonGreen

/-!
Localize at a single scale k. The sixth difference compensates
for six averages and gives room for a geometric weight in k.
-/
noncomputable section
open MeasureTheory YangMills.Wilson StressCharge Finset
namespace ObliqueWilson.Wave
variable {V : Type*} [AddCommGroup V] [Module ℝ V]
  (U : Module.End ℝ V) (E : Form V) (iso : ∀ v, E.q (U v) = E.q v)

include iso in
theorem cancel_six (k : ℕ) (x : V) :
    R k ^ 12 * E.q ((avg U k ^ 6) (((1-U : Module.End ℝ V)^6) x)) ≤
      4096 * E.q x := by
  have h : Commute (avg U k) (1 - U) :=
    (Commute.one_right _).sub_right (commute U k)
  have a (n : ℕ) : E.q (((1-U^(2^k) : Module.End ℝ V)^n) x) ≤ (4:ℝ)^n * E.q x := by
    induction n with
    | zero => simp
    | succ n ih =>
      rw [pow_succ',Module.End.mul_apply,pow_succ' (4:ℝ),mul_assoc]
      exact (diff_bound U E iso (2^k) _).trans (mul_le_mul_of_nonneg_left ih (by norm_num))
  rw [← Module.End.mul_apply,← h.mul_pow,cancel,smul_pow,LinearMap.smul_apply,E.scale,
    ← mul_assoc,show R k ^ 12 * ((R k)⁻¹ ^ 6)^2 = 1 by
      have := (R_pos k).ne'
      field_simp,one_mul]
  exact (a 6).trans (by norm_num)

variable {N : ℕ} {G : GaugeModel} [NeZero N] [SecondCountableTopology G.Carrier]
  {μ : Measure (Field G N)} [IsFiniteMeasure μ] {T S : Op G N}

omit [NeZero N] [SecondCountableTopology G.Carrier] in
theorem geo_cube (A : Op G N) (n : ℕ) :
    (1-A)^3 * (sums A n)^3 = (1-A^n : Op G N)^3 := by
  have c : Commute A (sums A n) := by
    induction n with
    | zero => simp [sums]
    | succ n ih =>
      rw [sums,sum_range_succ]
      exact ih.add_right ((Commute.refl _).pow_right _)
  have e : (1-A) * sums A n = 1-A^n := by
    clear c
    induction n with
    | zero => simp [sums]
    | succ n ih =>
      rw [sums,sum_range_succ,mul_add,show (1-A) * ∑ j ∈ range n, A^j =
        1 - A^n from ih,pow_succ' A,sub_mul,one_mul]
      abel
  rw [← ((Commute.one_left _).sub_left c).mul_pow,e]

variable (h : InversePair μ T S)
include h

theorem InversePair.six_identity (n : ℕ) (f : Obs G N) :
    ((1-T : Op G N)^6) ((-1/64:ℝ) • (S^3) (((sums (lazyStep T S) n)^3) f)) =
      ((1 - lazyStep T S ^ n : Op G N)^3) f := by
  have c : Commute T S := h.right.trans h.left.symm
  have e := h.square_step
  rw [← neg_sub 1 (lazyStep T S),smul_neg,← neg_smul] at e
  have a := congrArg (fun P : Op G N => P ^ 3) e
  have u : Commute ((1-T)^2) S := ((Commute.one_left S).sub_left c).pow_left 2
  rw [u.mul_pow,← pow_mul,smul_pow,show (2:ℕ)*3=6 by decide] at a
  rw [map_smul,← Module.End.mul_apply,a,LinearMap.smul_apply,smul_smul,
    show (-1/64:ℝ)*(-4)^3=1 by norm_num,one_smul,← Module.End.mul_apply,geo_cube]

theorem InversePair.six_main (k n : ℕ) (f : Obs G N) :
    let B := sums (lazyStep T S) n
    R k ^ 12 * (square μ).q ((avg T k ^ 6) (((1-lazyStep T S ^ n : Op G N)^3) f)) ≤
      test μ f ((B^6) f) := by
  let B := sums (lazyStep T S) n
  have a := cancel_six T (square μ) h.iso k ((-1/64:ℝ) • (S^3) ((B^3) f))
  rw [h.six_identity,(square μ).scale,shift S _ h.reverse.iso,← mul_assoc,
    show (4096:ℝ) * (-1/64)^2 = 1 by norm_num,one_mul] at a
  have b : adj μ B B := h.self.sums n
  have e : (square μ).q ((B^3) f) = test μ f ((B^6) f) := by
    rw [show B^6 = B^3 * B^3 by noncomm_ring,Module.End.mul_apply]
    exact b.pow 3 f ((B^3) f)
  exact a.trans e.le

theorem InversePair.six_rest (k n : ℕ) (f : Obs G N) :
    let A := lazyStep T S
    (square μ).q ((avg T k ^ 6) (f - ((1-A^n : Op G N)^3) f)) ≤
      74 * moment A f (test μ f) (2*n) := by
  let A := lazyStep T S
  let q := (square μ).q
  have c (m : ℕ) (x) : q ((avg T k ^ m) x) ≤ q x := by
    induction m with
    | zero => simp
    | succ m ih => rw [pow_succ',Module.End.mul_apply]; exact (contraction T _ h.iso k _).trans ih
  have g (j : ℕ) : q ((A^j) f) = moment A f (test μ f) (2*j) := by
    rw [moment,two_mul,pow_add,Module.End.mul_apply]
    exact h.self.pow j f ((A^j) f)
  have u (x y) : q (x+y) ≤ 2*q x + 2*q y :=
    (le_add_of_nonneg_left ((square μ).pos (x-y))).trans ((square μ).para x y).le
  let x := (3:ℝ) • (A^n) f
  let y := (-3:ℝ) • (A^(n+n)) f
  let z := (A^(n+n+n)) f
  have e : f - ((1-A^n : Op G N)^3) f = x+y+z := by
    simp only [x,y,z,pow_add,show (3:ℕ)=2+1 by decide,pow_succ,pow_zero,one_mul,
      Module.End.mul_apply,LinearMap.sub_apply,Module.End.one_apply,map_sub]
    module
  dsimp only
  refine (c 6 _).trans ?_
  rw [e]
  have u₁ := u x y
  have u₂ := u (x+y) z
  have ex : q x = 3^2 * q ((A^n) f) := (square μ).scale 3 _
  have ey : q y = (-3)^2 * q ((A^(n+n)) f) := (square μ).scale (-3) _
  have a : q ((A^(n+n)) f) ≤ q ((A^n) f) := by
    rw [g,g]; exact h.decreasing f (by omega)
  have b : q z ≤ q ((A^n) f) := by
    unfold z
    rw [g,g]; exact h.decreasing f (by omega)
  rw [← g]
  linarith only [u₁,u₂,ex,ey,a,b]

#print axioms cancel_six
#print axioms InversePair.six_identity
#print axioms InversePair.six_main
#print axioms InversePair.six_rest
end ObliqueWilson.Wave
