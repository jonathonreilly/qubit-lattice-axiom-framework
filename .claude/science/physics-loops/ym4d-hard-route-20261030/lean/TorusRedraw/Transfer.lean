import Mathlib

/-! Transfer from a single unit of time to the entire completed space.
The loss may be observed at a different integer age on each test. -/

open scoped InnerProductSpace NNReal
namespace TorusRedraw.Transfer

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
variable {T : ℝ≥0 → E →L[ℂ] E} {Ω : E}

structure Dynamics (T : ℝ≥0 → E →L[ℂ] E) (Ω : E) : Prop where
  zero : ∀ v, T 0 v = v
  add : ∀ t s v, T (t+s) v = T t (T s v)
  symm : ∀ t v w, ⟪T t v,w⟫_ℂ = ⟪v,T t w⟫_ℂ
  contraction : ∀ t v, ‖T t v‖ ≤ ‖v‖
  fixed : ∀ t, T t Ω = Ω
  unit : ‖Ω‖ = 1

noncomputable def center (Ω v : E) := v - ⟪Ω,v⟫_ℂ • Ω

def Gap (T : ℝ≥0 → E →L[ℂ] E) (Ω : E) (m : ℝ) : Prop :=
  ∀ v, ⟪Ω,v⟫_ℂ = 0 → ∀ t : ℝ≥0, ‖T t v‖ ≤ Real.exp (-m * (t : ℝ)) * ‖v‖

variable (d : Dynamics T Ω)
include d

private theorem ortho {v : E} (h : ⟪Ω,v⟫_ℂ = 0) (t) : ⟪Ω,T t v⟫_ℂ = 0 := by
  rw [← d.symm, d.fixed, h]

private theorem pairing (v : E) (t) : RCLike.re (⟪v,T t (T t v)⟫_ℂ) = ‖T t v‖^2 := by
  rw [← d.symm, inner_self_eq_norm_sq (𝕜 := ℂ)]

-- If the first ratio exceeds q, all later ratios do too.
private theorem propagate (v : E) (t : ℝ≥0) {q : ℝ} (hq : 0 ≤ q)
    (step : q*‖v‖ < ‖T t v‖) (k : ℕ) :
    q * ‖T (k • t) v‖ < ‖T ((k+1) • t) v‖ := by
  induction k with
  | zero => simpa [d.zero] using step
  | succ k ih =>
    rw [succ_nsmul, add_comm, d.add] at ih
    rw [succ_nsmul t (k+1), add_comm _ t, d.add, succ_nsmul t k, add_comm _ t, d.add]
    let u := T (k • t) v
    have a : q * ‖u‖ < ‖T t u‖ := ih
    have b : ‖T t u‖^2 ≤ ‖u‖ * ‖T t (T t u)‖ := by
      rw [← pairing d]
      exact (Complex.re_le_norm _).trans (norm_inner_le_norm (𝕜 := ℂ) _ _)
    by_contra! h
    have hup : ‖T t (T t u)‖ ≤ q * ‖T t u‖ := h
    have hp := (mul_nonneg hq (norm_nonneg u)).trans_lt a
    nlinarith only [b, mul_lt_mul_of_pos_right a hp, mul_le_mul_of_nonneg_left hup (norm_nonneg u)]

private theorem integers (v : E) (t : ℝ≥0) {q : ℝ} (hq : 0 ≤ q)
    (step : q*‖v‖ < ‖T t v‖) (k : ℕ) :
    q^k * ‖v‖ ≤ ‖T (k • t) v‖ := by
  induction k with
  | zero => simp [d.zero]
  | succ k ih =>
    rw [pow_succ', mul_assoc]
    exact (mul_le_mul_of_nonneg_left ih hq).trans (propagate d v t hq step k).le

theorem allTimes {m : ℝ} (hm : 0 < m)
    (one : ∀ v, ⟪Ω,v⟫_ℂ = 0 → ‖T 1 v‖ ≤ Real.exp (-m) * ‖v‖) : Gap T Ω m := by
  intro v hv t
  have whole (k : ℕ) : ‖T (k:ℝ≥0) v‖ ≤ Real.exp (-m*(k:ℝ)) * ‖v‖ := by
    induction k with
    | zero => simp [d.zero]
    | succ k ih =>
      rw [Nat.cast_succ, Nat.cast_succ, add_comm _ (1:ℝ≥0), d.add,
          mul_add, mul_one, add_comm _ (-m), Real.exp_add, mul_assoc]
      exact (one _ (ortho d hv _)).trans (mul_le_mul_of_nonneg_left ih (Real.exp_pos _).le)
  have rough (s : ℝ≥0) : ‖T s v‖ ≤ Real.exp (-m * (s:ℝ) + m) * ‖v‖ := by
    let k := ⌊(s:ℝ)⌋₊
    have hk : (k:ℝ≥0) ≤ s := by
      exact_mod_cast (Nat.floor_le s.2)
    have hl : (s:ℝ) < (k:ℝ)+1 := Nat.lt_floor_add_one _
    calc
      _ = ‖T (s-k) (T (k:ℝ≥0) v)‖ := by rw [← d.add, tsub_add_cancel_of_le hk]
      _ ≤ ‖T (k:ℝ≥0) v‖ := d.contraction _ _
      _ ≤ _ := (whole k).trans (mul_le_mul_of_nonneg_right
        (Real.exp_le_exp.mpr (by nlinarith)) (norm_nonneg _))
  by_contra! fail
  have vpos : 0 < ‖v‖ := by
    by_contra! h
    have h0 := norm_eq_zero.mp (le_antisymm h (norm_nonneg v))
    simp [h0] at fail
  obtain ⟨q,hq,hq'⟩ := exists_between ((lt_div_iff₀ vpos).mpr fail)
  have qp := (Real.exp_pos _).trans hq
  have step := (lt_div_iff₀ vpos).mp hq'
  have den : 0 < Real.log q + m*(t:ℝ) := by
    have a := Real.log_lt_log (Real.exp_pos _) hq
    rw [Real.log_exp] at a
    linarith
  obtain ⟨k,hk⟩ := exists_nat_gt (m/(Real.log q + m*(t:ℝ)))
  have kl := (div_lt_iff₀ den).mp hk
  have contra := le_of_mul_le_mul_right
    ((integers d v t qp.le step k).trans (rough (k • t))) vpos
  rw [← Real.exp_log qp, ← Real.exp_nat_mul, Real.exp_le_exp] at contra
  rw [nsmul_eq_mul, NNReal.coe_mul, NNReal.coe_natCast] at contra
  linarith

variable {ι : Type*} {A : ι → E} {R : ι → ℕ → ℝ}

noncomputable def atAge (T : ℝ≥0 → E →L[ℂ] E) (Ω : E) (A : ι → E) (i : ι) (k : ℕ) :=
  T (k:ℝ≥0) (center Ω (A i))

-- The two endpoints are the second and third differences of the
-- sequence of squared norms. The proof uses only the stated bounds.
structure Measurements (T : ℝ≥0 → E →L[ℂ] E) (Ω : E) (A : ι → E)
    (R : ι → ℕ → ℝ) : Prop where
  lo : ∀ i k, let v := atAge T Ω A i k
              let w := v - T 1 (T 1 v)
              ‖w‖^2 - ‖T 1 w‖^2 ≤ R i k
  hi : ∀ i k, let v := atAge T Ω A i k
              R i k ≤ ‖v - T 1 (T 1 v)‖^2

def Paid (T : ℝ≥0 → E →L[ℂ] E) (Ω : E) (A : ι → E)
    (R : ι → ℕ → ℝ) (m : ℝ) : Prop :=
  ∀ i, ∃ k, (1 - Real.exp (-m)^2) * ‖atAge T Ω A i k‖^2 ≤ R i k

theorem fromMeasurements (dense : DenseRange A) (r : Measurements T Ω A R)
    {m : ℝ} (hm : 0 < m) (test : Paid T Ω A R m) : Gap T Ω m := by
  have s : ∀ v, ‖T 1 (center Ω v)‖ ≤ Real.exp (-m) * ‖center Ω v‖ := by
    intro v
    apply dense.induction_on (p := fun w =>
      ‖T 1 (center Ω w)‖ ≤ Real.exp (-m) * ‖center Ω w‖) v
    · unfold center
      exact isClosed_le (by fun_prop) (by fun_prop)
    intro i
    obtain ⟨k, hk⟩ := test i
    let u := atAge T Ω A i k
    have h : (1 - Real.exp (-m)^2) * ‖u‖^2 ≤ ‖u - T 1 (T 1 u)‖^2 :=
      hk.trans (r.hi i k)
    rw [norm_sub_sq (𝕜 := ℂ), pairing d] at h
    have c := pow_le_pow_left₀ (norm_nonneg _) (d.contraction 1 (T 1 u)) 2
    have up : ‖T 1 u‖ ≤ Real.exp (-m) * ‖u‖ := by
      apply (sq_le_sq₀ (norm_nonneg _) (by positivity)).mp
      nlinarith only [h,c]
    by_contra! bad
    have a := propagate d _ 1 (Real.exp_pos _).le bad k
    rw [nsmul_eq_mul, mul_one, nsmul_eq_mul, mul_one, Nat.cast_add, Nat.cast_one,
      add_comm _ (1:ℝ≥0), d.add] at a
    exact (not_lt.mpr up) a
  apply allTimes d hm
  intro v hv
  simpa [center,hv] using s v

theorem necessary (r : Measurements T Ω A R) {m : ℝ} (hm : 0 < m)
    (gap : Gap T Ω m) (i : ι) (k : ℕ) :
    (1 - Real.exp (-m)^2)^3 * ‖atAge T Ω A i k‖^2 ≤ R i k := by
  let q := Real.exp (-m)
  have q0 : 0 ≤ q := (Real.exp_pos _).le
  have q1 : q ≤ 1 := Real.exp_le_one_iff.mpr (by linarith)
  have q2 := sub_nonneg.mpr (pow_le_one₀ q0 q1 : q^2 ≤ (1:ℝ))
  have once (x : E) (hx : ⟪Ω,x⟫_ℂ = 0) : ‖T 1 x‖ ≤ q * ‖x‖ := by
    simpa only [NNReal.coe_one, mul_one] using gap x hx 1
  let u := atAge T Ω A i k
  have hu : ⟪Ω,u⟫_ℂ = 0 := by
    apply ortho d
    simp [center, inner_self_eq_norm_sq_to_K, d.unit]
  let w := u - T 1 (T 1 u)
  have hw : ⟪Ω,w⟫_ℂ = 0 := by
    unfold w
    rw [inner_sub_right, hu, ortho d (ortho d hu 1) 1]
    simp
  have low : (1-q^2) * ‖u‖ ≤ ‖w‖ := by
    have b := (once _ (ortho d hu 1)).trans (mul_le_mul_of_nonneg_left (once _ hu) q0)
    unfold w
    linarith only [b, norm_sub_norm_le u (T 1 (T 1 u))]
  have h1 := mul_le_mul_of_nonneg_left
    (pow_le_pow_left₀ (mul_nonneg q2 (norm_nonneg u)) low 2) q2
  have h2 := pow_le_pow_left₀ (norm_nonneg _) (once w hw) 2
  have h3 : ‖w‖^2 - ‖T 1 w‖^2 ≤ R i k := r.lo i k
  change (1-q^2)^3 * ‖u‖^2 ≤ R i k
  linarith only [h1,h2,h3]

-- Only one pair of separations is required per test. The tolerance
-- handles tests whose centered vector vanishes in the completion.
open Filter
open scoped Topology

def TwoValues (C : ℕ → ι → ℕ → ℝ) (m : ℝ) : Prop :=
  ∀ i, ∃ k, ∀ η : ℝ, 0 < η → ∃ᶠ j in atTop,
    C j i (k+1) ≤ Real.exp (-m)^2 * C j i k + η

theorem centered_norm (v : E) (t : ℝ≥0) :
    ‖T t (center Ω v)‖^2 =
      (⟪v,T (t+t) v⟫_ℂ).re - ‖⟪Ω,v⟫_ℂ‖^2 := by
  let a := ⟪Ω,v⟫_ℂ
  let u := T t (center Ω v)
  have ho : ⟪Ω,u⟫_ℂ = 0 := by
    apply ortho d
    simp [center, inner_self_eq_norm_sq_to_K, d.unit]
  have orthogonal : ⟪a • Ω,u⟫_ℂ = 0 := by rw [inner_smul_left, ho, mul_zero]
  have sum : a • Ω + u = T t v := by
    unfold u center
    rw [map_sub, map_smul, d.fixed]
    unfold a
    abel
  have identity := norm_add_sq (𝕜 := ℂ) (a • Ω) u
  rw [sum, orthogonal, norm_smul, d.unit] at identity
  have hv : (⟪v,T (t+t) v⟫_ℂ).re = ‖T t v‖^2 := by
    rw [d.add]
    exact pairing d v t
  rw [hv, identity]
  change ‖u‖^2 = (‖a‖ * 1)^2 + 2 * RCLike.re (0:ℂ) + ‖u‖^2 - ‖a‖^2
  simp

theorem finiteCriterion (dense : DenseRange A)
    {C : ℕ → ι → ℕ → ℝ}
    (conv : ∀ i k, Tendsto (fun j => C j i k) atTop (𝓝 (‖atAge T Ω A i k‖^2)))
    {m : ℝ} (hm : 0 < m) : Gap T Ω m ↔ TwoValues C m := by
  constructor
  · intro g i
    refine ⟨0, fun η hη => ?_⟩
    have ort : ⟪Ω,center Ω (A i)⟫_ℂ = 0 := by
      simp [center, inner_self_eq_norm_sq_to_K, d.unit]
    have h : ‖atAge T Ω A i (0+1)‖^2 ≤ Real.exp (-m)^2 * ‖atAge T Ω A i 0‖^2 := by
      simpa [atAge, d.zero, mul_pow] using
        pow_le_pow_left₀ (norm_nonneg _) (g _ ort 1) 2
    have lim := (conv i (0+1)).sub ((conv i 0).const_mul (Real.exp (-m)^2))
    refine (lim.eventually_lt_const (show ‖atAge T Ω A i (0+1)‖^2 -
      Real.exp (-m)^2 * ‖atAge T Ω A i 0‖^2 < η by linarith)).frequently.mono ?_
    intro j hj
    exact (sub_lt_iff_lt_add'.mp hj).le
  · intro test
    have s : ∀ v, ‖T 1 (center Ω v)‖ ≤ Real.exp (-m) * ‖center Ω v‖ := by
      intro v
      apply dense.induction_on (p := fun w =>
        ‖T 1 (center Ω w)‖ ≤ Real.exp (-m) * ‖center Ω w‖) v
      · unfold center
        exact isClosed_le (by fun_prop) (by fun_prop)
      intro i
      obtain ⟨k,hk⟩ := test i
      have bound : ‖atAge T Ω A i (k+1)‖^2 ≤ Real.exp (-m)^2 * ‖atAge T Ω A i k‖^2 := by
        by_contra! fail
        obtain ⟨η,hη,he⟩ := exists_between (sub_pos.mpr fail)
        have hh := le_of_tendsto_of_tendsto_of_frequently (conv i (k+1))
          (((conv i k).const_mul (Real.exp (-m)^2)).add_const η) (hk η hη)
        linarith
      by_contra! bad
      have a := propagate d _ 1 (Real.exp_pos _).le bad k
      rw [nsmul_eq_mul,mul_one,nsmul_eq_mul,mul_one] at a
      rw [← mul_pow] at bound
      exact (not_lt.mpr ((sq_le_sq₀ (norm_nonneg _) (by positivity)).mp bound)) a
    apply allTimes d hm
    intro v hv
    simpa [center,hv] using s v

#print axioms centered_norm
#print axioms finiteCriterion

#print axioms allTimes
#print axioms fromMeasurements
#print axioms necessary
end TorusRedraw.Transfer
