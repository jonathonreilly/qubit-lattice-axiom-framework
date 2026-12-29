import WilsonScale

/-!
Testing just one dyadic separation. The charge estimate is applied
later, so its large power suppresses the contribution from all
earlier times. A steep radial slope suppresses the angular error.
-/
noncomputable section
open MeasureTheory Real Filter FaceRay StressCharge
namespace ObliqueWilson.Scale

theorem R_add (i j : ℕ) : R (i+j) = R i * R j := by unfold R; rw [pow_add]
theorem R_pow (i j : ℕ) : R i ^ j = R (i*j) := by unfold R; rw [pow_mul]
theorem R_mono : Monotone R := fun _ _ h => pow_le_pow_right₀ (by norm_num) h
theorem R_one (i : ℕ) : 1 ≤ R i := one_le_pow₀ (by norm_num)

theorem steep (i : ℕ) (hi : 7 ≤ i) : 12 * (64 * (i:ℝ)) ≤ R i ^ 2 := by
  induction i, hi using Nat.le_induction with
  | base => norm_num [R]
  | succ i hi ih =>
    rw [R_succ,Nat.cast_succ]
    have a : (7:ℝ) ≤ i := by exact_mod_cast hi
    linarith only [ih,a]

theorem big_exp (i : ℕ) : R (64*i) ≤ exp (64*(i:ℝ)) := by
  have e : (2:ℝ) ≤ exp 1 := by linarith [add_one_le_exp 1]
  rw [show (64:ℝ)*i = ((64*i:ℕ):ℝ)*1 by push_cast; ring,exp_nat_mul]
  exact pow_le_pow_left₀ (by norm_num) e _

variable {α : Type*} [MeasurableSpace α] (p : Data α)

/-- A large error relative to the leading term requires a large
logarithmic derivative of the heat. -/
theorem either_small (i : ℕ) (hi : 7 ≤ i) :
    size p i ≤ 2 * sample p i ∨ R (64*i) * (p.u (t i)).V ≤ (p.u 1).V := by
  by_cases h : (p.u (t i)).V ≤ 2 * (-Offset.corr p Offset.unit 1 (R i))
  · left
    unfold size sample
    rw [mul_left_comm 2]
    exact mul_le_mul_of_nonneg_left h (pow_nonneg (R_pos _).le _)
  right
  have u := (p.u (t i)).bounds.1
  have a : 2 ≤ t i := by nlinarith only [t_sq i, tp i, sq_nonneg (R i)]
  have l := (Offset.bound_pair (p.u (t i)) (R_pos i)).1
  unfold Offset.corr at h
  rw [div_one] at h
  change ¬ (p.u (t i)).V ≤ 2 * (-FaceEdge.pair (p.u (t i)) (R i)) at h
  have b : (64 * (i:ℝ)) * (p.u (t i)).V ≤ (p.u (t i)).D / 2 := by
    linarith only [l,angular_cost (p.u (t i)),mul_le_mul_of_nonneg_right (steep i hi) u,
      mul_le_mul_of_nonneg_left (not_le.mp h).le (sq_nonneg (R i))]
  have z : 0 ≤ CurlRay.moment p.law (log (t i)) :=
    integral_nonneg fun x => mul_nonneg (p.law.positive x) (exp_pos _).le
  rw [p.derivative _ (tp i)] at b
  refine (mul_le_mul_of_nonneg_right (big_exp i) u).trans ?_
  refine le_trans ?_ (support p (a := 64*i) one_pos (tp i))
  apply mul_le_mul_of_nonneg_left _ (exp_pos _).le
  linarith only [b,mul_le_mul_of_nonneg_right a z]

variable {A : Axis} {D : ℕ} (P : Rotation A D)

/-- Two tests suffice to bound the charge. The old part uses only
the small-time bound. The recent part uses one reading. -/
theorem split_time (s q : ℕ)
    (old : R (s+q)^10 * P.B ≤ floorW P * R q^(2*D))
    (recent : R q^10 * reading A s ≤ floorW P) :
    P.charge (s+q) ≤ budget P := by
  have δ := floor_pos P
  have scale := R_pos (s+q)
  have bound (v : ℝ) (hv : 0 < v) :
      R (s+q)^10 * A.Q v ≤ floorW P * (max 1 (R (s+q)/v))^(2*D) := by
    rcases le_total (R s) v with h|h
    · refine (mul_le_mul_of_nonneg_left (A.decay _ _ (R_pos s) h) (pow_nonneg scale.le _)).trans ?_
      have g : R (s+q)^10 * A.Q (R s) = R q^10 * reading A s := by
        rw [R_add,reading,A.realize _ (R_pos _)]
        ring
      rw [g]
      exact recent.trans (le_mul_of_one_le_right δ.le
        (one_le_pow₀ (le_max_left _ _)))
    have e : R q * max 1 (R 0 / v) ≤ max 1 (R (s+q)/v) := by
      rw [mul_max_of_nonneg _ _ (R_pos q).le]
      apply max_le <;> apply le_max_of_le_right <;> rw [le_div_iff₀ hv, R_add]
      · rw [mul_one,mul_comm (R s)]
        exact mul_le_mul_of_nonneg_left h (R_pos q).le
      · rw [mul_assoc,div_mul_cancel₀ _ hv.ne',mul_comm (R s)]
        exact mul_le_mul_of_nonneg_left (R_mono (Nat.zero_le s)) (R_pos q).le
    have a := majorant P 0 v hv
    rw [show R 0 = 1 by simp [R],one_pow,one_mul,W] at a
    change A.Q v ≤ P.B * (max 1 (1/v))^(2*D) at a
    rw [show R 0 = 1 by simp [R]] at e
    calc
      _ ≤ R (s+q)^10 * (P.B * (max 1 (1/v))^(2*D)) :=
        mul_le_mul_of_nonneg_left a (pow_nonneg scale.le _)
      _ ≤ floorW P * R q^(2*D) * (max 1 (1/v))^(2*D) := by
        rw [← mul_assoc]; exact mul_le_mul_of_nonneg_right old (by positivity)
      _ ≤ _ := by
        rw [mul_assoc,← mul_pow]
        exact mul_le_mul_of_nonneg_left (pow_le_pow_left₀
          (mul_nonneg (R_pos _).le (by positivity)) e _) δ.le
  have k := P.compare _ _ δ.le bound
  rw [floorW,mul_div_cancel₀ _ P.const_pos.ne'] at k
  nlinarith only [k,budget_pos P]

variable (curl : ∀ v, 0 < v → A.signal v = (p.u v).H)

def priceFactor : ℝ := 4 * 16^8

include curl in
theorem one_point (i q : ℕ) (hi : 7 ≤ i) (hq : q ≤ i)
    (old : R (i+4+q)^10 * P.B ≤ floorW P * R q^(2*D))
    (edge : priceFactor * (p.u 1).V ≤ R i * floorW P)
    (small : 2 * priceFactor * (R q^10 * sample p i) ≤ floorW P) :
    ∀ e ∈ A.energy, 0 < e → 1 / (4*R (i+4+q)) ≤ e := by
  apply exclude P _ (split_time P _ _ old ?_)
  refine (mul_le_mul_of_nonneg_left (price p curl i (by omega))
    (pow_nonneg (R_pos q).le 10)).trans ?_
  change R q^10 * (priceFactor * size p i) ≤ _
  rcases either_small p i hi with g|g
  · have c : 0 ≤ priceFactor := by unfold priceFactor; positivity
    linarith only [small,mul_le_mul_of_nonneg_left g (mul_nonneg (pow_nonneg (R_pos q).le 10) c)]
  apply le_of_mul_le_mul_left _ (R_pos i)
  refine le_trans ?_ edge
  have e : R i * (R q^10 * (priceFactor * size p i)) =
      priceFactor * (R (i+q*10+i*8) * (p.u (t i)).V) := by
    rw [size,R_add,R_add,← R_pow,← R_pow]
    ring
  rw [e]
  have c : 0 ≤ priceFactor := by unfold priceFactor; positivity
  exact mul_le_mul_of_nonneg_left
    ((mul_le_mul_of_nonneg_right (R_mono (by omega : i+q*10+i*8 ≤ 64*i))
      (p.u (t i)).bounds.1).trans g) c

theorem old_bound {b i : ℕ} (bp : 0 < b) (hd : 5*(b+1) < D)
    (big : R (10*(b+4)) * P.B ≤ R (i/b) * floorW P) :
    R (i+4+i/b)^10 * P.B ≤ floorW P * R (i/b)^(2*D) := by
  let q := i/b
  have a : i ≤ b*q + b := by
    have := Nat.div_add_mod i b
    have := Nat.mod_lt i bp
    unfold q
    omega
  have e : (10*(b+1)+1)*q ≤ (2*D)*q := Nat.mul_le_mul_right _ (by omega)
  have k : (i+4+q)*10 ≤ 10*(b+4) + (10*(b+1))*q := by nlinarith only [a]
  have z : 10*(b+1)*q + q ≤ q*(2*D) := by rw [Nat.mul_comm q]; rw [add_mul,one_mul] at e; exact e
  rw [R_pow,R_pow]
  calc
    _ ≤ R (10*(b+4)+10*(b+1)*q) * P.B :=
      mul_le_mul_of_nonneg_right (R_mono k) P.initial.le
    _ = R (10*(b+1)*q) * (R (10*(b+4)) * P.B) := by rw [R_add]; ring
    _ ≤ R (10*(b+1)*q) * (R q * floorW P) := mul_le_mul_of_nonneg_left big (R_pos _).le
    _ = floorW P * R (10*(b+1)*q+q) := by rw [R_add]; ring
    _ ≤ _ := mul_le_mul_of_nonneg_left (R_mono z) (floor_pos P).le

include P curl in
theorem isolated (b : ℕ) (bp : 0 < b) (hd : 5*(b+1) < D)
    (small : ∀ ε : ℝ, 0 < ε → ∃ᶠ i : ℕ in atTop, R (i/b)^10 * sample p i ≤ ε) : Gap A := by
  have f := floor_pos P
  have g : 0 < priceFactor := by unfold priceFactor; positivity
  obtain ⟨m,hm⟩ := pow_unbounded_of_one_lt
    (max (R (10*(b+4)) * P.B) (priceFactor * (p.u 1).V) / floorW P)
    (by norm_num : (1:ℝ) < 2)
  obtain ⟨i,small,hi,large⟩ := ((small (floorW P / (2*priceFactor)) (by positivity)).and_eventually
    ((eventually_ge_atTop 7).and (eventually_ge_atTop (m*b)))).exists
  have a := (div_lt_iff₀ f).mp hm
  have bound := a.le.trans (mul_le_mul_of_nonneg_right (R_mono ((Nat.le_div_iff_mul_le bp).mpr large)) f.le)
  have old := old_bound P bp hd ((le_max_left _ _).trans bound)
  have near := ((le_max_right _ _).trans bound).trans
    (mul_le_mul_of_nonneg_right (R_mono (Nat.div_le_self _ _)) f.le)
  have h := (le_div_iff₀' (by positivity : 0 < 2 * priceFactor)).mp small
  have r := R_pos (i+4+i/b)
  exact ⟨A.excited,1 / (4*R (i+4+i/b)),by positivity,one_point p P curl i (i/b) hi (Nat.div_le_self _ _) old near h⟩

#print axioms either_small
#print axioms split_time
#print axioms one_point
#print axioms isolated
end ObliqueWilson.Scale
