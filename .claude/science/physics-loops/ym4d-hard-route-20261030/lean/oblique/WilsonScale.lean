import OffsetFinite

/-!
One fixed offset suffices for a dyadic test. The shell assumptions
supply positivity of V and its heat representation. All shell and full
charge inputs in the declarations remain hypotheses.
-/
noncomputable section
open MeasureTheory Real Finset Filter FaceRay StressCharge
namespace ObliqueWilson.Scale

def t (i : ℕ) := Offset.rad Offset.unit 1 (R i)
theorem tp (i : ℕ) : 0 < t i := Offset.rad_pos Offset.unit_pos _ (R_pos _)

theorem t_sq (i : ℕ) : t i ^ 2 = 50*(R i ^ 2 + 3) := by
  unfold t Offset.rad Offset.unit
  rw [mul_pow,sq_sqrt (by positivity),sq_sqrt (by positivity)]
  ring

theorem space (i : ℕ) (hi : 6 ≤ i) : 4*t i ≤ 3*t (i+1) := by
  have a : 64 ≤ R i := calc
    (64:ℝ) = R 6 := by norm_num [R]
    _ ≤ R i := pow_le_pow_right₀ (by norm_num) hi
  have h := t_sq (i+1)
  rw [R_succ] at h
  nlinarith only [h,t_sq i,tp i,tp (i+1),a,
    mul_nonneg (sub_nonneg.mpr a) (show 0 ≤ R i + 64 by linarith)]

variable {α : Type*} [MeasurableSpace α] (p : Data α)

theorem slope {u v : ℝ} (hu : 0 < u) (hv : 0 < v) (h : 4*u ≤ 3*v) :
    (p.u v).D ≤ 4*(p.u u).V := by
  have a := support p (a := 0) hu hv
  rw [exp_zero,one_mul,sub_zero,one_mul] at a
  have b : 0 ≤ CurlRay.moment p.law (log v) :=
    integral_nonneg fun z => mul_nonneg (p.law.positive z) (exp_pos _).le
  rw [p.derivative _ hv]
  linarith only [a,(p.u v).bounds.1,mul_le_mul_of_nonneg_right h b]

theorem angular_cost (v : Shell) : Offset.F v ≤ 3*v.D := by
  obtain ⟨a,b,c,A,B,C⟩ := v.pos
  unfold Offset.F Shell.V Shell.P Shell.Z Shell.D
  linarith

def size (i : ℕ) := R i ^ 8 * (p.u (t i)).V
def sample (i : ℕ) := R i ^ 8 * (-Offset.corr p Offset.unit 1 (R i))

theorem size_nn (i : ℕ) : 0 ≤ size p i :=
  mul_nonneg (pow_nonneg (R_pos _).le _) (p.u _).bounds.1

theorem next_size (i : ℕ) (hi : 6 ≤ i) :
    size p (i+1) ≤ size p i / 4 + sample p (i+1) := by
  let y := p.u (t (i+1))
  have l := (Offset.bound_pair y (R_pos (i+1))).1
  have u := slope p (tp i) (tp (i+1)) (space i hi)
  have r : (128:ℝ) ≤ R (i+1) := calc
    (128:ℝ) = R 7 := by norm_num [R]
    _ ≤ R (i+1) := pow_le_pow_right₀ (by norm_num) (by omega)
  have z : y.V ≤ (p.u (t i)).V / 1024 + (-FaceEdge.pair y (R (i+1))) := by
    apply le_of_mul_le_mul_left _ (pow_pos (R_pos (i+1)) 2)
    have h : 16384 ≤ R (i+1)^2 := by nlinarith
    change y.D ≤ _ at u
    linarith only [l,u,angular_cost y,(p.u (t i)).bounds.1,
      mul_le_mul_of_nonneg_right h (p.u (t i)).bounds.1]
  unfold size sample Offset.corr
  rw [div_one]
  have h := mul_le_mul_of_nonneg_left z (pow_nonneg (R_pos (i+1)).le 8)
  change R (i+1)^8 * y.V ≤ _ + R (i+1)^8 * (-FaceEdge.pair y (R (i+1)))
  rw [R_succ] at h ⊢
  linarith only [h]

variable {A : Axis} {D : ℕ} (P : Rotation A D)
  (curl : ∀ v, 0 < v → A.signal v = (p.u v).H)

include curl in
theorem price (i : ℕ) (hi : 6 ≤ i) : reading A (i+4) ≤ 4 * 16^8 * size p i := by
  have a : 64 ≤ R i := calc
    (64:ℝ) = R 6 := by norm_num [R]
    _ ≤ R i := pow_le_pow_right₀ (by norm_num) hi
  have e : R (i+4) = 16 * R i := by unfold R; rw [pow_add]; ring
  have g : 4*t i ≤ 3 * R (i+4) := by
    rw [e]
    nlinarith only [t_sq i,tp i,a,
      mul_nonneg (sub_nonneg.mpr a) (show 0 ≤ R i + 64 by linarith)]
  have v := (p.u (R (i+4))).bounds.2.2.2.trans (slope p (tp i) (R_pos _) g)
  rw [reading,curl _ (R_pos _)]
  refine (mul_le_mul_of_nonneg_left v (pow_nonneg (R_pos (i+4)).le 8)).trans ?_
  rw [e,size]
  exact le_of_eq (by ring)

def rate : ℝ := 16384 * 16^8
theorem rate_pos : 0 < rate := by unfold rate; positivity

def cost (i : ℕ) := StressCharge.W P (i+4) + rate * size p i

include curl in
theorem decay (hd : 6 ≤ D) (i : ℕ) (hi : 6 ≤ i) :
    cost p P (i+1) ≤ cost p P i / 2 + rate * sample p (i+1) := by
  have s := mul_le_mul_of_nonneg_left (next_size p i hi) rate_pos.le
  have h := price p curl i hi
  unfold cost
  unfold rate at *
  linarith only [s,h,Offset.charge_decay P hd (i+4),W_nonnegative P (i+4)]

def total (n : ℕ) := ∑ k ∈ range n, sample p (k+7)

include curl in
theorem forced (hd : 6 ≤ D) (n : ℕ) {e : ℝ} (he : e ∈ A.energy)
    (ep : 0 < e) (soft : e < 1 / (4*R (n+10))) :
    n * (floorW P / 2) + cost p P (n+6) ≤ cost p P 6 + rate * total p n := by
  have f := paid P (n+10) e he ep soft
  clear soft
  induction n with
  | zero => simp [total]
  | succ n ih =>
    have prev := ih (fun i h => f i (by omega))
    have now : floorW P ≤ cost p P (n+6) :=
      le_trans (f (n+6+4) (by omega)).le
        (le_add_of_nonneg_right (mul_nonneg rate_pos.le (size_nn p _)))
    rw [show total p (n+1) = total p n + sample p (n+7) by
      unfold total; exact sum_range_succ _ n, Nat.cast_succ]
    linarith only [prev,now,decay p P curl hd (n+6) (by omega)]

include P curl in
theorem gap (hd : 6 ≤ D)
    (small : ∀ ε : ℝ, 0 < ε → ∃ᶠ n : ℕ in atTop, total p n ≤ ε*n) : Gap A := by
  have δ := floor_pos P
  have k := rate_pos
  obtain ⟨n,h,g⟩ := ((small (floorW P / (4*rate)) (by positivity)).and_eventually
    ((tendsto_natCast_atTop_atTop (R := ℝ)).eventually
      (eventually_gt_atTop (4 * cost p P 6 / floorW P)))).exists
  have hn : 4 * cost p P 6 < n * floorW P := (div_lt_iff₀ δ).mp g
  refine ⟨A.excited,1 / (4*R (n+10)), by have := R_pos (n+10); positivity,?_⟩
  intro e he ep
  by_contra! soft
  have b := mul_le_mul_of_nonneg_left h k.le
  rw [← mul_assoc,show rate * (floorW P / (4*rate)) = floorW P / 4 by field_simp] at b
  have nn : 0 ≤ cost p P (n+6) :=
    add_nonneg (W_nonnegative P _) (mul_nonneg k.le (size_nn p _))
  linarith only [hn,b,nn,forced p P curl hd n he ep soft]

/-- Exponential weighting removes the need to test all prefixes. -/
def window (n : ℕ) := ∑ k ∈ range n, R (k+1) * sample p (k+7)

include curl in
theorem telescope (hd : 6 ≤ D) (n : ℕ) :
    R n * cost p P (n+6) ≤ cost p P 6 + rate * window p n := by
  induction n with
  | zero => simp [R,window]
  | succ n ih =>
    have h := mul_le_mul_of_nonneg_left (decay p P curl hd (n+6) (by omega)) (R_pos (n+1)).le
    rw [show window p (n+1) = window p n + R (n+1)*sample p (n+7) by
      unfold window; exact sum_range_succ _ n]
    rw [R_succ] at h ⊢
    linarith only [h,ih]

include curl in
theorem finite (hd : 6 ≤ D) (n : ℕ)
    (small : cost p P 6 + rate * window p n ≤ R n * floorW P) :
    ∀ e ∈ A.energy, 0 < e → 1 / (4*R (n+10)) ≤ e := by
  intro e he ep
  by_contra! soft
  have hi : floorW P < cost p P (n+6) :=
    lt_of_lt_of_le (paid P (n+10) e he ep soft (n+6+4) le_rfl)
      (le_add_of_nonneg_right (mul_nonneg rate_pos.le (size_nn p _)))
  exact (not_le.mpr (mul_lt_mul_of_pos_left hi (R_pos n)))
    ((telescope p P curl hd n).trans small)

include P curl in
theorem sparse (hd : 6 ≤ D)
    (small : ∀ ε : ℝ, 0 < ε → ∃ᶠ n : ℕ in atTop, window p n ≤ ε * R n) : Gap A := by
  have δ := floor_pos P
  have k := rate_pos
  obtain ⟨m,hm⟩ := pow_unbounded_of_one_lt (2 * cost p P 6 / floorW P)
    (by norm_num : (1:ℝ) < 2)
  obtain ⟨n,h,g⟩ := ((small (floorW P / (2*rate)) (by positivity)).and_eventually
    (eventually_ge_atTop m)).exists
  have a : 2 * cost p P 6 < R n * floorW P :=
    (div_lt_iff₀ δ).mp (hm.trans_le (pow_le_pow_right₀ (by norm_num) g))
  have b := mul_le_mul_of_nonneg_left h k.le
  rw [← mul_assoc,show rate * (floorW P / (2*rate)) = floorW P / 2 by field_simp] at b
  refine ⟨A.excited,1 / (4*R (n+10)), by have := R_pos (n+10); positivity,?_⟩
  exact finite p P curl hd n (by linarith only [a,b])

#print axioms finite
#print axioms sparse
#print axioms next_size
#print axioms price
#print axioms forced
#print axioms gap
end ObliqueWilson.Scale
