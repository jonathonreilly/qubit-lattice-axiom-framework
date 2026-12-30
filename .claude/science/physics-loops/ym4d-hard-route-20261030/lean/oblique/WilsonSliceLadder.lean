import WilsonSliceDominate

/-!
If the short marked norm exceeds a multiple t of the central
pair, iterate log convexity back to an earlier unmarked bound.
-/
noncomputable section
open YangMills.Wilson MeasureTheory
namespace ObliqueWilson.Time.Split
open Fold Wave

theorem retreat (f : ℕ → ℝ) (nn : ∀ i, 0 ≤ f i) {t : ℝ} (p : 0 < t)
    (r : ℕ) (h : ∀ i < r, f (i+1)^2 ≤ f i * f (i+2)) (e : t*f (r+1) < f r) :
    t^r*f r ≤ f 0 := by
  induction r with
  | zero => rw [pow_zero,one_mul]
  | succ r ih =>
    have a : 0 < f (r+1) := (mul_nonneg p.le (nn _)).trans_lt e
    have l : t*f (r+1) < f r := by
      by_contra! bad
      have u := (h r (Nat.lt_succ_self r)).trans (mul_le_mul_of_nonneg_right bad (nn _))
      linarith only [u,mul_lt_mul_of_pos_left e a]
    rw [pow_succ,mul_assoc]
    exact (mul_le_mul_of_nonneg_left l.le (pow_nonneg p.le _)).trans
      (ih (fun i hi => h i (by omega)) l)

variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (β : ℝ)

theorem envelope {g h : Obs G N} (bd : ∀ U, |g U| ≤ 4 * h U) :
    mass β g ≤ 16 * mass β h := by
  have z : 0 ≤ Z G N β := integral_nonneg fun _ => (Real.exp_pos _).le
  change _ * (∫ U, g U * g U ∂base G N) ≤ 16 * (_ * ∫ U, h U * h U ∂base G N)
  rw [mul_left_comm 16]
  apply mul_le_mul_of_nonneg_left _ (inv_nonneg.mpr z)
  rw [← integral_const_mul]
  apply integral_mono (mul_int (base G N) g g) ((mul_int (base G N) h h).const_mul 16)
  intro U
  have a := pow_le_pow_left₀ (abs_nonneg _) (bd U) 2
  rw [sq_abs,mul_pow,show (4:ℝ)^2=16 by norm_num,sq,sq] at a
  exact a

structure Ladder (r : ℕ) (x y U : Obs G N) where
  K : ℕ → Obs G N
  start : ∀ V, |K 0 V| ≤ 4*U V
  short : K r = x
  long : K (r+2) = y
  move : ∀ i ≤ r, dot β (K i) (K (i+2)) = mass β (K (i+1))

variable {β} {r : ℕ} {x y U : Obs G N}

theorem Ladder.bound (l : Ladder β r x y U) {t : ℝ} (p : 0 < t) :
    t^r * (mass β x - t*dot β x y) ≤ 16 * mass β U := by
  let f := fun i => mass β (l.K i)
  have nn (i) : 0 ≤ f i := positive β _
  have logc (i) (hi : i < r) : f (i+1)^2 ≤ f i * f (i+2) := by
    have a := cs β (l.K i) (l.K (i+2))
    rw [l.move i hi.le] at a
    exact a
  simp only [← l.short,← l.long,l.move r le_rfl]
  change t^r*(f r - t*f (r+1)) ≤ _
  by_cases e : t*f (r+1) < f r
  · exact (mul_le_mul_of_nonneg_left (sub_le_self _ (mul_nonneg p.le (nn _)))
      (pow_nonneg p.le _)).trans ((retreat f nn p r logc e).trans (envelope β l.start))
  exact (mul_nonpos_of_nonneg_of_nonpos (pow_nonneg p.le _) (sub_nonpos.mpr (not_lt.mp e))).trans
    (mul_nonneg (by norm_num) (positive β _))

def ladder_of_map (T : Module.End ℝ (Obs G N))
    (symm : ∀ u v, dot β (T u) v = dot β u (T v))
    (f : Obs G N) (start : ∀ V, |f V| ≤ 4*U V)
    (short : (T^r) f = x) (long : (T^(r+2)) f = y) : Ladder β r x y U where
  K i := (T^i) f
  start := start
  short := short
  long := long
  move i _ := by
    rw [pow_succ' T (i+1),Module.End.mul_apply,← symm]
    rw [show T ((T^i) f) = (T^(i+1)) f by rw [pow_succ',Module.End.mul_apply]]
    rfl

#print axioms retreat
#print axioms envelope
#print axioms Ladder.bound
#print axioms ladder_of_map
end ObliqueWilson.Time.Split
