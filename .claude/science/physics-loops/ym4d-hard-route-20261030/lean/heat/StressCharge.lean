import Mathlib.MeasureTheory.Integral.Bochner.Set
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.GCongr
import Mathlib.Tactic.Ring

/-!
# From one separated stress pair to a spectral interval

Numerical consequences of the rotation estimate in AT.2. A contains
the physical energy set, a heat law, and a field corner. The inputs
in Rotation concern the compressed fields and vacuum comparison, with
constants independent of the physical dyadic index. No field construction
or Wilson smallness theorem is asserted here.
-/

noncomputable section
open Finset MeasureTheory
namespace StressCharge

/-- Ordinary Euclidean diagonal-pair covariance on the bisector of axes
0 and 1. The five coefficients are the axial covariances of time and
trace, the reflected odd square, and the spatial shear square. -/
def bisector (A L T V Z a b c d e f g h : ℝ) : ℝ :=
  let u := (a+b)/2
  let v := (e+f)/2
  let x := (u+c+d)/3
  let y := (v+g+h)/3
  (u-x)*(v-y)*A + ((u-x)*y + (v-y)*x)*L + x*y*T
    - (a-b)*(e-f)*V/4 + ((u-x)*(v-y) + (c-x)*(g-y) + (d-x)*(h-y))*Z/2

/-- The q² and sq moments in both columns and s² in the tensor column.
One undifferenced cross pair preserves the curl, with no scalar part.
The radial input below results from integrating by parts twice. -/
theorem cross_pair (q₀ b₀ q₂ b₂ c₂ A L T V Z r Q : ℝ)
    (time : A = q₀ + 2*q₂/3)
    (trace : L = -3*b₀)
    (odd : V = 4*(q₀+b₀)/3 + (8*q₂+20*b₂)/9)
    (shear : Z = 4*q₀/15 + 2*c₂ + 4*b₂/3 + 8*q₂/45)
    (radial : r^2 * Q = 5*c₂ + 20*b₂/3) :
    bisector A L T V Z 2 (-1) 1 (-2) (-5) (-3) 5 (-1) = r^2*Q := by
  unfold bisector
  dsimp only
  linarith only [time, trace, odd, shear, radial]

/-- On a finite cube with the two exchange symmetries, the three channels
are the even contrast U, the two odd contrasts O and S, and a cross term
of U with the trace. The ordinary OO covariance has the opposite sign
from its reflected square. -/
theorem channels (UO US OS OT ST U T O S : ℝ)
    (p : UO = 0) (q : US = 0) (r : OS = 0) (s : OT = 0) (t : ST = 0) :
    (-6*U - T - UO + 3*US) + 3/2*(-6*UO - OT - O + 3*OS)
      + 3/2*(-6*US - ST - OS + 3*S) =
    3/2*(-O) + 9/2*S - 6*U - T := by
  linarith only [p, q, r, s, t]

def R (j : ℕ) : ℝ := 2^j

theorem R_pos (j : ℕ) : 0 < R j := by unfold R; positivity
theorem R_succ (j : ℕ) : R (j+1) = 2 * R j := by unfold R; rw [pow_succ']

structure Axis where
  energy : Set ℝ
  excited : ∃ e ∈ energy, 0 < e
  Q : ℝ → ℝ
  signal : ℝ → ℝ
  realize : ∀ t, 0 < t → signal t = t^2*Q t
  pos : ∀ t, 0 < t → 0 ≤ Q t
  decay : ∀ t u, 0 < t → t ≤ u → Q u ≤ Q t
  N : ℝ → ℝ
  norm : ∀ v, 0 < v → 0 ≤ N v
  compression : ∀ u v, 0 < u → u ≤ v → N u ≤ N v
  threshold : ∀ v, 0 < v → N v = 0 → ∀ e ∈ energy, 0 < e → v/2 ≤ e

variable (A : Axis)

def Gap : Prop := (∃ e ∈ A.energy, 0 < e) ∧
  ∃ m : ℝ, 0 < m ∧ ∀ e ∈ A.energy, 0 < e → m ≤ e

def reading (j : ℕ) := R j ^ 8 * A.signal (R j)
def band (j i : ℕ) := (1 + 1/R i) / (2 * R j)
def x (j i : ℕ) := R j ^ 5 * A.N (band j i)

/-- The comparison takes any majorant for the squared vacuum envelope.
The charge is the rescaled corner envelope. The recurrence uses k ≥ 48.
The exponent D is chosen sufficiently large for all analytic inputs. -/
structure Rotation (D : ℕ) where
  B : ℝ
  C : ℝ
  initial : 0 < B
  const_pos : 0 < C
  small_time : ∀ t : ℝ, 0 < t → t ≤ 1 → t^(2*D) * A.Q t ≤ B
  charge : ℕ → ℝ
  nonnegative : ∀ j, 0 ≤ charge j
  at_one : ∀ j, x A j 0 ≤ R D * charge j
  compare : ∀ j W, 0 ≤ W → (∀ t, 0 < t →
      R j ^ 10 * A.Q t ≤ W * (max 1 (R j / t))^(2*D)) →
      (charge j)^2 ≤ C * W
  rotation : ∀ j i, x A j (i+1) ≤
      C * (4^i)^5 * ((x A j i)^2 + (charge j)^2 / (4^i)^12)

variable {A} {D : ℕ} (P : Rotation A D)

def budget := R D / (P.C * 4^6 * (R D ^ 2 + 1))

theorem budget_pos : 0 < budget P := by
  have := P.const_pos
  have := R_pos D
  unfold budget
  positivity

/-- Induction inside a fixed physical scale. -/
theorem iterate (j : ℕ) (small : P.charge j ≤ budget P) (i : ℕ) :
    x A j i ≤ R D * P.charge j / (4^i)^6 := by
  have c := P.const_pos
  have r := R_pos D
  have a := P.nonnegative j
  have pay := (le_div_iff₀ (show 0 < P.C * 4^6 * (R D ^ 2 + 1) by positivity)).mp small
  induction i with
  | zero => simpa using P.at_one j
  | succ i ih =>
    have hv := R_pos j
    have hi := R_pos i
    have xp : 0 ≤ x A j i := mul_nonneg (by positivity)
      (A.norm _ (by unfold band; positivity))
    refine (P.rotation j i).trans ?_
    calc
      _ ≤ P.C * (4^i)^5 * ((R D * P.charge j / (4^i)^6)^2 +
              (P.charge j)^2 / (4^i)^12) := by gcongr
      _ = P.charge j * (P.charge j * (P.C * 4^6 * (R D ^ 2 + 1))) /
          ((4^(i+1))^6 * 4^i) := by
        rw [pow_succ (4:ℝ) i]
        field_simp
      _ ≤ R D * P.charge j / (4^(i+1))^6 := by
        rw [div_le_div_iff₀ (by positivity) (by positivity)]
        calc
          _ ≤ P.charge j * R D * (4^(i+1))^6 := by gcongr
          _ ≤ _ := by
            have one : (1:ℝ) ≤ 4^i := one_le_pow₀ (by norm_num)
            rw [mul_comm (P.charge j), ← mul_assoc]
            exact le_mul_of_one_le_right (by positivity) one

/-- The low corner vanishes. No extraction of a convergent sequence
of optimizing vectors enters the limiting step. -/
theorem vanish (j : ℕ) (small : P.charge j ≤ budget P) :
    A.N (1 / (2 * R j)) = 0 := by
  have hR := R_pos j
  have low : 0 < 1 / (2 * R j) := by positivity
  apply le_antisymm _ (A.norm _ low)
  by_contra! hp
  have u : 0 < R j ^ 5 * A.N (1 / (2 * R j)) := by positivity
  obtain ⟨i, hi⟩ := pow_unbounded_of_one_lt
    (R D * P.charge j / (R j ^ 5 * A.N (1 / (2 * R j))))
    (show (1 : ℝ) < 4^6 by norm_num)
  rw [← pow_mul, Nat.mul_comm, pow_mul, div_lt_iff₀ u] at hi
  have h := R_pos i
  have comp := A.compression _ (band j i) low (by unfold band; gcongr; simp; positivity)
  have b : R j ^ 5 * A.N (1 / (2 * R j)) ≤ x A j i :=
    mul_le_mul_of_nonneg_left comp (by positivity)
  have cost := (le_div_iff₀ (by positivity)).mp (b.trans (iterate P j small i))
  exact (not_lt_of_ge cost) (by rwa [mul_comm (((4:ℝ)^i)^6)] at hi)

theorem exclude (j : ℕ) (small : P.charge j ≤ budget P) :
    ∀ e ∈ A.energy, 0 < e → 1 / (4 * R j) ≤ e := by
  have h := R_pos j
  rw [show 1 / (4 * R j) = 1 / (2 * R j) / 2 by ring]
  exact A.threshold _ (by positivity) (vanish P j small)


/-- Discrete bound for all continuous heat times. At a small reading,
the new input cannot keep the envelope above its critical value. -/
def W : ℕ → ℝ
  | 0 => P.B
  | j+1 => max (2^10 * W j / R (2*D)) (2^10 * (R j ^ 10 * A.Q (R j)))

theorem W_nonnegative (j : ℕ) : 0 ≤ W P j := by
  induction j with
  | zero => exact P.initial.le
  | succ j ih =>
    have := R_pos (2*D)
    rw [W]
    exact le_max_of_le_left (by positivity)

theorem majorant (j : ℕ) (t : ℝ) (ht : 0 < t) :
    R j ^ 10 * A.Q t ≤ W P j * (max 1 (R j / t))^(2*D) := by
  have pos : ∀ k, 1 ≤ max 1 (R k / t) := fun _ => le_max_left _ _
  induction j with
  | zero =>
    rw [W, show R 0 = 1 by simp [R], one_pow, one_mul]
    by_cases h : t ≤ 1
    · rw [max_eq_right ((one_le_div ht).mpr h), div_pow, one_pow, ← mul_div_assoc, mul_one]
      exact (le_div_iff₀ (by positivity)).mpr (by rw [mul_comm]; exact P.small_time t ht h)
    · rw [max_eq_left ((div_le_one ht).mpr (le_of_not_ge h)), one_pow, mul_one]
      exact (A.decay 1 t one_pos (le_of_not_ge h)).trans
        (by simpa using P.small_time 1 one_pos le_rfl)
  | succ j ih =>
    have r := R_pos j
    by_cases h : t ≤ R j
    · have h' : t ≤ R (j+1) := by rw [R_succ]; linarith
      rw [max_eq_right ((one_le_div ht).mpr h)] at ih
      rw [max_eq_right ((one_le_div ht).mpr h'), W, R_succ, mul_pow]
      calc
        _ ≤ 2^10 * (W P j * (R j / t)^(2*D)) := by rw [mul_assoc]; gcongr
        _ = 2^10 * W P j / R (2*D) * (2 * R j / t)^(2*D) := by
          rw [mul_div_assoc (2:ℝ) (R j), mul_pow, ← mul_assoc, ← mul_assoc]
          rw [show (2:ℝ)^(2*D) = R (2*D) by rfl, div_mul_cancel₀ _ (R_pos _).ne']
        _ ≤ _ := mul_le_mul_of_nonneg_right (le_max_left _ _) (by positivity)
    · refine le_trans ?_ (le_mul_of_one_le_right (W_nonnegative P (j+1))
        (one_le_pow₀ (pos (j+1))))
      rw [W, R_succ, mul_pow, mul_assoc]
      exact le_max_of_le_right (mul_le_mul_of_nonneg_left
        (mul_le_mul_of_nonneg_left (A.decay _ _ r (le_of_not_ge h)) (by positivity))
        (by positivity))

def floorW := budget P ^ 2 / P.C

theorem floor_pos : 0 < floorW P :=
  div_pos (pow_pos (budget_pos P) _) P.const_pos

theorem paid (n : ℕ) (e : ℝ) (he : e ∈ A.energy) (ep : 0 < e)
    (low : e < 1 / (4 * R n)) (j : ℕ) (hj : j ≤ n) :
    floorW P < W P j := by
  have sm : budget P < P.charge j := by
    by_contra! bad
    have m : R j ≤ R n := by unfold R; gcongr; norm_num
    have h := R_pos j
    exact (not_lt_of_ge ((show 1/(4*R n) ≤ 1/(4*R j) by gcongr).trans
      (exclude P j bad _ he ep))) low
  apply (div_lt_iff₀ P.const_pos).mpr
  rw [mul_comm (W P j)]
  exact (pow_lt_pow_left₀ sm (budget_pos P).le (by decide : (2:ℕ) ≠ 0)).trans_le
    (P.compare j _ (W_nonnegative P j) (majorant P j))

def tol := floorW P / 2^10

theorem tol_pos : 0 < tol P := by
  have := floor_pos P
  unfold tol
  positivity

def hits (A : Axis) (ε : ℝ) (n : ℕ) :=
  ((range n).filter (fun i => reading A i ≤ ε)).card

theorem charge_step (j : ℕ) (ok : floorW P < W P (j+1)) :
    (if reading A j ≤ tol P then R (2*D) else 1) * W P (j+1) ≤ 2^10 * W P j := by
  have b := R_pos (2*D)
  have a := W_nonnegative P j
  rw [W] at ok ⊢
  split
  next hit =>
    have s := A.realize _ (R_pos j)
    unfold reading tol at hit
    rw [s] at hit
    have below : 2^10 * (R j ^ 10 * A.Q (R j)) ≤ floorW P := by linarith only [hit]
    have pass := (lt_max_iff.mp ok).resolve_right (not_lt.mpr below)
    rw [max_eq_left (below.trans pass.le), mul_div_cancel₀ _ b.ne']
  next =>
    rw [one_mul]
    have h : R j ^ 10 * A.Q (R j) ≤ W P j := by
      simpa [div_self (R_pos j).ne'] using majorant P j (R j) (R_pos j)
    exact max_le (div_le_self (by positivity) (by unfold R; exact one_le_pow₀ (by norm_num)))
      (mul_le_mul_of_nonneg_left h (by positivity))


theorem count_cost (n : ℕ) (h : ∀ j ≤ n, floorW P < W P j) :
    R (2*D) ^ hits A (tol P) n * W P n ≤ (2:ℝ)^(10*n) * P.B := by
  induction n with
  | zero => simp [hits, W]
  | succ n ih =>
    have small := charge_step P n (h (n+1) le_rfl)
    have prev := ih fun j hj => h j (Nat.le_succ_of_le hj)
    have b : R (2*D) ^ hits A (tol P) (n+1) =
        R (2*D) ^ hits A (tol P) n * (if reading A n ≤ tol P then R (2*D) else 1) := by
      unfold hits
      rw [range_add_one, filter_insert]
      split <;> simp [*, pow_succ]
    have := R_pos (2*D)
    rw [b, mul_assoc, Nat.mul_succ, pow_add]
    calc
      _ ≤ R (2*D) ^ hits A (tol P) n * (2^10 * W P n) := by gcongr
      _ = 2^10 * (R (2*D) ^ hits A (tol P) n * W P n) := by ring
      _ ≤ 2^10 * (2^(10*n) * P.B) := by gcongr
      _ = _ := by ring

/-- One finite list suffices. This is a spectral bound for the whole
energy set in the threshold hypothesis, including other channels. -/
theorem finite_gap (n : ℕ)
    (test : (2:ℝ)^(10*n) * P.B ≤ R (2*D) ^ hits A (tol P) n * floorW P) :
    ∀ e ∈ A.energy, 0 < e → 1 / (4 * R n) ≤ e := by
  intro e he ep
  by_contra! low
  have h := paid P n e he ep low
  have a := (count_cost P n h).trans test
  have := R_pos (2*D)
  exact (not_le_of_gt (h n le_rfl)) (le_of_mul_le_mul_left a (by positivity))

/-- The positive density 1/k is fixed independently of the tolerance.
The successful lists and the successful indices may depend on it. -/
def SmallLists (A : Axis) (k : ℕ) : Prop :=
  ∀ ε : ℝ, 0 < ε → ∀ m : ℕ, ∃ n : ℕ, m ≤ n ∧ n ≤ k * hits A ε n

include P in
theorem sparse (k : ℕ) (enough : 10*k ≤ D) (data : SmallLists A k) :
    Gap A := by
  have f := floor_pos P
  obtain ⟨m, hm⟩ := pow_unbounded_of_one_lt (P.B / floorW P) (by norm_num : (1:ℝ) < 2)
  obtain ⟨n, mn, hn⟩ := data (tol P) (tol_pos P) m
  have expo : 10*n + m ≤ 2*D * hits A (tol P) n := by
    have h := Nat.mul_le_mul_right (hits A (tol P) n) enough
    rw [Nat.mul_assoc] at h
    rw [Nat.mul_assoc 2 D]
    omega
  have test : (2:ℝ)^(10*n) * P.B ≤ R (2*D) ^ hits A (tol P) n * floorW P := by
    calc
      _ ≤ 2^(10*n) * (2^m * floorW P) :=
        mul_le_mul_of_nonneg_left ((div_lt_iff₀ f).mp hm).le (by positivity)
      _ = (2:ℝ)^(10*n + m) * floorW P := by rw [pow_add, mul_assoc]
      _ ≤ _ := by
        unfold R
        rw [← pow_mul]
        gcongr
        norm_num
  have := R_pos n
  exact ⟨A.excited, 1/(4 * R n), by positivity, finite_gap P n test⟩


theorem reading_pos (j : ℕ) : 0 ≤ reading A j := by
  have r := R_pos j
  have q := A.pos _ r
  unfold reading
  rw [A.realize _ r]
  positivity

/-- If a phase does not have enough small readings, it pays on at
least half of any sufficiently large selected subset of the list. -/
theorem miss_cost (k n : ℕ) (ε : ℝ) (pos : 0 < ε) (I : Finset ℕ)
    (sub : I ⊆ range n) (size : n ≤ k * I.card)
    (fail : ¬ n ≤ 2*k*hits A ε n) :
    I.card * ε / 2 ≤ ∑ i ∈ I, reading A i := by
  let low := fun i => reading A i ≤ ε
  have card : (I.filter low).card ≤ hits A ε n := card_le_card (filter_subset_filter _ sub)
  have few : 2 * hits A ε n < I.card := by
    by_contra! bad
    have h := Nat.mul_le_mul_left k bad
    rw [← Nat.mul_assoc, Nat.mul_comm k 2] at h
    exact fail (size.trans h)
  let high := fun i => ¬ low i
  have many : (I.card:ℝ) ≤ 2 * (I.filter high).card := by
    have eq := card_filter_add_card_filter_not (s := I) low
    change (I.filter low).card + (I.filter high).card = _ at eq
    exact_mod_cast (show I.card ≤ 2 * (I.filter high).card by omega)
  calc
    _ ≤ ∑ _ ∈ I.filter high, ε := by
      rw [sum_const, nsmul_eq_mul]
      linarith only [mul_le_mul_of_nonneg_right many pos.le]
    _ ≤ ∑ i ∈ I.filter high, reading A i :=
      sum_le_sum fun i hi => le_of_not_ge (mem_filter.mp hi).2
    _ ≤ _ := sum_le_sum_of_subset_of_nonneg (filter_subset _ _) fun i _ _ => reading_pos i

variable {Ω : Type*} [MeasurableSpace Ω] (ν : Measure Ω) [IsProbabilityMeasure ν]
  (phase : Ω → Axis)

def mean (i : ℕ) := ∫ w, reading (phase w) i ∂ν

def MixedLists (k : ℕ) : Prop :=
  ∀ δ : ℝ, 0 < δ → ∀ m : ℕ, ∃ n : ℕ, m ≤ n ∧
    n ≤ k * ((range n).filter fun i => mean ν phase i ≤ δ).card

theorem many_in_phase (k : ℕ)
    (meas : ∀ i, Measurable (fun w => reading (phase w) i))
    (int : ∀ i, Integrable (fun w => reading (phase w) i) ν)
    (data : MixedLists ν phase k) (ε : ℝ) (pos : 0 < ε) (m : ℕ) :
    ∀ᵐ w ∂ν, ∃ n : ℕ, m ≤ n ∧ n ≤ 2*k*hits (phase w) ε n := by
  rw [ae_iff]
  let F := {w | ¬ ∃ n : ℕ, m ≤ n ∧ n ≤ 2*k*hits (phase w) ε n}
  change ν F = 0
  by_contra nz
  have p : 0 < ν.real F := ENNReal.toReal_pos nz (measure_ne_top _ _)
  let δ := ν.real F * ε / 4
  obtain ⟨n, hn, size⟩ := data δ (by unfold δ; positivity) (m+1)
  let I := (range n).filter fun i => mean ν phase i ≤ δ
  change n ≤ k * I.card at size
  have nc : 0 < (I.card : ℝ) := by
    by_contra! z
    have t : I.card = 0 := Nat.eq_zero_of_le_zero (by exact_mod_cast z)
    rw [t, Nat.mul_zero] at size
    omega
  let b : ℝ := I.card * ε / 2
  let f := fun (i : ℕ) w => reading (phase w) i
  let G := {w | b ≤ ∑ i ∈ I, f i w}
  have incl : F ⊆ G := by
    intro w hw
    exact miss_cost k n ε pos I (filter_subset _ _) size
      (fun h => hw ⟨n, by omega, h⟩)
  have g : MeasurableSet G := measurableSet_le measurable_const
    (I.measurable_fun_sum (f := f) fun i _ => meas i)
  have cost : ν.real F * b ≤ I.card * δ := by
    have step : ∀ w, G.indicator (fun _ => b) w ≤ ∑ i ∈ I, f i w := by
      intro w
      by_cases s : w ∈ G
      · rw [Set.indicator_of_mem s]
        exact s
      rw [Set.indicator_of_notMem s]
      exact sum_nonneg fun i _ => reading_pos i
    have est := integral_mono ((integrable_const b).indicator g)
      (integrable_finsetSum I (f := f) fun i _ => int i) step
    rw [integral_indicator_const _ g, smul_eq_mul,
      integral_finsetSum I (f := f) (fun i _ => int i)] at est
    refine (mul_le_mul_of_nonneg_right (measureReal_mono incl)
      (by unfold b; positivity)).trans (est.trans ?_)
    rw [← nsmul_eq_mul, ← sum_const]
    exact sum_le_sum fun i hi => (mem_filter.mp hi).2
  unfold δ b at cost
  linarith only [cost, mul_pos (mul_pos p pos) nc]

/-- No common smallness constant, uniform charge bound, or positive
lower bound on the gaps across phases is part of this theorem. -/
theorem mixture (k : ℕ)
    (meas : ∀ i, Measurable (fun w => reading (phase w) i))
    (int : ∀ i, Integrable (fun w => reading (phase w) i) ν)
    (charges : ∀ᵐ w ∂ν, ∃ D : ℕ, 10*(2*k) ≤ D ∧ Nonempty (Rotation (phase w) D))
    (data : MixedLists ν phase k) :
    ∀ᵐ w ∂ν, Gap (phase w) := by
  have allLists : ∀ᵐ w ∂ν, ∀ l m : ℕ, ∃ n : ℕ, m ≤ n ∧
      n ≤ 2*k*hits (phase w) (1/(l+1:ℝ)) n :=
    ae_all_iff.mpr fun l => ae_all_iff.mpr fun m =>
      many_in_phase ν phase k meas int data _ (by positivity) m
  filter_upwards [charges, allLists] with w charge good
  obtain ⟨D, h, ⟨P⟩⟩ := charge
  apply sparse P (2*k) h
  intro ε pos m
  obtain ⟨l, hl⟩ := exists_nat_one_div_lt pos
  obtain ⟨n, mn, enough⟩ := good l m
  refine ⟨n, mn, enough.trans (Nat.mul_le_mul_left _ (card_le_card ?_))⟩
  intro i hi
  exact mem_filter.mpr ⟨(mem_filter.mp hi).1, ((mem_filter.mp hi).2).trans hl.le⟩

#print axioms cross_pair
#print axioms channels
#print axioms iterate
#print axioms vanish
#print axioms exclude
#print axioms majorant
#print axioms paid
#print axioms charge_step
#print axioms count_cost
#print axioms finite_gap
#print axioms sparse
#print axioms miss_cost
#print axioms many_in_phase
#print axioms mixture

end StressCharge
