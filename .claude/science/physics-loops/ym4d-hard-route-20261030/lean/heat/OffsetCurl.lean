import OffsetSum

/-!
From summable integer samples to small dyadic curl readings.
Use the positive decreasing curl heat Q, with signal t² Q(t).
-/
noncomputable section
open MeasureTheory Real FaceRay Finset Filter Topology StressCharge
namespace Offset

variable {α : Type*} [MeasurableSpace α] (p : Data α)

def unit : ℝ := sqrt 50
theorem unit_pos : 0 < unit := by unfold unit; positivity

theorem sizes {i n : ℕ} (h : n ∈ Ico (2^i) (2^(i+1))) :
    R i ≤ n ∧ R i ≤ rad unit 1 n ∧ rad unit 1 n ≤ R (i+4) := by
  obtain ⟨a,b⟩ := mem_Ico.mp h
  have l : R i ≤ n := by unfold R; exact_mod_cast a
  have g : (1:ℝ) ≤ R i := one_le_pow₀ (by norm_num)
  have u : (n:ℝ) + 1 ≤ 2*R i := by unfold R; rw [← pow_succ']; exact_mod_cast b
  have p := R_pos i
  have r := rad_pos unit_pos 1 (p.trans_le l)
  have t : rad unit 1 n ^ 2 = 50*((n:ℝ)^2+3) := by
    unfold rad unit
    rw [mul_pow, sq_sqrt (by norm_num),sq_sqrt (by positivity),one_pow,mul_one]
  refine ⟨l,?_,?_⟩
  · nlinarith only [p,r,t,pow_le_pow_left₀ p.le l 2]
  · rw [show R (i+4) = 16*R i by unfold R; rw [pow_add]; ring]
    nlinarith only [p,g,l,t,pow_le_pow_left₀ (by positivity) u 2]

theorem block (q : ℝ → ℝ) (pos : ∀ t, 0 < t → 0 ≤ q t)
    (mono : ∀ x y, 0 < x → x ≤ y → q y ≤ q x)
    (curl : ∀ t, 0 < t → (p.u t).H = t^2*q t) (i : ℕ) :
    R (i+4)^8 * (p.u (R (i+4))).H ≤
      16^10 * ∑ n ∈ Ico (2^i) (2^(i+1)), debit p unit n := by
  let r := R (i+4)
  have e : r = 16*R i := by unfold r R; rw [pow_add]; ring
  have one (n : ℕ) (h : n ∈ Ico (2^i) (2^(i+1))) :
      R i ^ 9 * q r ≤ debit p unit n := by
    obtain ⟨a,b,c⟩ := sizes h
    have k := R_pos i
    have good := k.trans_le b
    have nz := pos _ (R_pos (i+4))
    rw [debit, curl _ good,show R i^9*q r = R i^7*(R i^2*q r) by ring]
    have d : R i ≤ (n:ℝ)+16 := by linarith
    exact mul_le_mul (pow_le_pow_left₀ k.le d _)
      (mul_le_mul (pow_le_pow_left₀ k.le b _) (mono _ _ good c) nz (by positivity))
      (by positivity) (by positivity)
  have a := sum_le_sum one
  rw [sum_const,Nat.card_Ico,show 2^(i+1)-2^i = (2:ℕ)^i by rw [pow_succ]; omega,
      nsmul_eq_mul, Nat.cast_pow, Nat.cast_ofNat] at a
  refine le_trans ?_ (mul_le_mul_of_nonneg_left a (by positivity))
  rw [curl _ (R_pos (i+4))]
  change r^8 * (r^2*q r) ≤ 16^10 * (R i * (R i^9*q r))
  rw [e]
  exact le_of_eq (by ring)

theorem late (s : Summable (debit p unit))
    (q : ℝ → ℝ) (pos : ∀ t, 0 < t → 0 ≤ q t)
    (mono : ∀ x y, 0 < x → x ≤ y → q y ≤ q x)
    (curl : ∀ t, 0 < t → (p.u t).H = t^2*q t)
    (v : ℕ → ℝ) (identity : ∀ j, v j = R j^8 * (p.u (R j)).H)
    (ε : ℝ) (hp : 0 < ε) (m : ℕ) :
    ∃ n : ℕ, m ≤ n ∧ n ≤ 2 * ((range n).filter fun i => v i ≤ ε).card := by
  have lim := s.hasSum.tendsto_sum_nat
  have a := tendsto_pow_atTop_atTop_of_one_lt (by decide : (1:ℕ) < 2)
  have z := ((lim.comp (a.comp (tendsto_add_atTop_nat 1))).sub (lim.comp a)).const_mul
    ((16:ℝ)^10)
  rw [sub_self,mul_zero] at z
  obtain ⟨k,hk⟩ := eventually_atTop.1 (z.eventually (gt_mem_nhds hp))
  let b := m+k+4
  have size : 2*b ≤ 2*(Ico b (2*b)).card := by rw [Nat.card_Ico]; omega
  refine ⟨2*b,by unfold b; omega,size.trans (Nat.mul_le_mul_left _ (card_le_card ?_))⟩
  intro j hj
  obtain ⟨lo,hi⟩ := mem_Ico.mp hj
  refine mem_filter.mpr ⟨mem_range.mpr hi,?_⟩
  obtain ⟨i,rfl⟩ : ∃ i : ℕ, j = i+4 := ⟨j-4,by unfold b at lo; omega⟩
  rw [identity]
  refine (block p q pos mono curl i).trans ?_
  rw [sum_Ico_eq_sub _ (pow_le_pow_right₀ (by decide : (1:ℕ) ≤ 2) (Nat.le_succ i))]
  exact (hk i (by unfold b at lo; omega)).le

theorem full_gap (ch : Channels p) {B : ℝ}
    (good : ∃ᶠ n in atTop, B ≤ total p unit n)
    {A : Axis} {D : ℕ} (charge : Rotation A D) (enough : 20 ≤ D)
    (curl : ∀ t, 0 < t → A.signal t = (p.u t).H) : Gap A := by
  apply sparse charge 2 enough
  exact late p (summable p ch unit_pos good) A.Q A.pos A.decay
    (fun t ht => (curl _ ht).symm.trans (A.realize _ ht))
    (StressCharge.reading A) (fun j => by rw [StressCharge.reading,curl _ (R_pos j)])

#print axioms sizes
#print axioms block
#print axioms late
#print axioms full_gap
end Offset
