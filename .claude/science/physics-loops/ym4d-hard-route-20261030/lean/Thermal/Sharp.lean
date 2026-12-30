import Thermal.Tail

/-! Keep the physical rate under repeated 6/5 steps by taking account
of integer rounding once. -/

namespace GapChain.Thermal
open ShortSteps Wilson.Assembly Filter
open YangMills YangMills.Construction SeparatedTuples LimitTheorem
noncomputable section

def slack (r : ℝ) (n : ℕ) := Real.exp (-r*((n:ℝ)+4))

theorem slack_le {r : ℝ} (hr : 0 < r) (n : ℕ) : slack r n ≤ 1 :=
  Real.exp_le_one_iff.mpr (mul_nonpos_of_nonpos_of_nonneg (by linarith) (by positivity))

theorem lift_rate (T : TorusData) {r : ℝ} (hr : 0 < r) {n : ℕ} (hn : 800 ≤ n)
    (hs : 42*T.seed n ≤ slack r n) :
    ∃ t, n < t ∧ 42*T.seed t ≤ slack r t := by
  let t := (6*n+4)/5
  have ht : n < t := by dsimp [t]; omega
  have hu := hs.trans (slack_le hr _)
  have hstep := ShortSteps.step T (by omega : 3 ≤ n) (m := t)
    (by dsimp [t]; omega) (by dsimp [t]; omega) (by linarith)
  have he : 5*((t:ℝ)+4) ≤ 6*((n:ℝ)+4) := by
    exact_mod_cast (show 5*(t+4) ≤ 6*(n+4) by dsimp [t]; omega)
  have hpos : 0 ≤ 42*T.seed t := by positivity [seed_nonneg T t]
  refine ⟨t,ht,(pow_le_pow_iff_left₀ hpos (Real.exp_pos _).le (by decide : 5 ≠ 0)).mp ?_⟩
  refine hstep.trans ((pow_le_pow_left₀ (by positivity [seed_nonneg T n]) hs 6).trans ?_)
  unfold slack
  rw [← Real.exp_nat_mul,← Real.exp_nat_mul,Real.exp_le_exp]
  push_cast
  linarith only [mul_le_mul_of_nonneg_left he hr.le]

theorem arbitrarily_large (T : TorusData) {r : ℝ} (hr : 0 < r) {n : ℕ} (hn : 800 ≤ n)
    (hs : 42*T.seed n ≤ slack r n) :
    ∃ᶠ t : ℕ in atTop, 800 ≤ t ∧ 42*T.seed t ≤ slack r t := by
  apply frequently_atTop.mpr
  intro b
  induction b with
  | zero => exact ⟨n,by omega,hn,hs⟩
  | succ b ih =>
    obtain ⟨t,ht,ht',hh⟩ := ih
    obtain ⟨u,hu,h⟩ := lift_rate T hr ht' hh
    exact ⟨u,by omega,by omega,h⟩

def passesAt (β r : ℝ) (n : ℕ) : Prop :=
  Wilson.Z β n (cube (2*n))^2 ≤ (1 + 84/1765 * slack r n) * Wilson.Z β (2*n) (cube (2*n))

theorem from_ratio {β r : ℝ} (hβ : 0 < β) (hr : 0 < r) {n : ℕ} (hn : 800 ≤ n)
    (hs : passesAt β r n) : 42 * (torusData β hβ).seed n ≤ slack r n := by
  let u := slack r n
  have hp : 0 < u := Real.exp_pos _
  have hu : u ≤ 1 := slack_le hr n
  have h₀ : 3 ≤ n := by omega
  have h : pressure n β ≤ Real.log (1+84/1765*u) := (pressure_le (by positivity)).mpr hs
  have hh := (test_iff β hβ h₀ (by positivity : (0:ℝ) ≤ 84/1765*u)).mp h
  have hh' : 84/1765*u*(1+(u/42)^2) ≤ 2*(u/42) := by
    have hsq : u^2 ≤ 1 := pow_le_one₀ hp.le hu
    linarith [mul_le_mul_of_nonneg_left hsq hp.le]
  have he : (torusData β hβ).seed n ≤ u/42 := invert h₀ hh (by positivity)
    (by positivity) (by linarith) hh'
  change _ ≤ u
  linarith

def Test (L M : ℕ) (g₀ : ℝ) (K : ℕ → ℕ+) (m : ℝ) : Prop :=
  ∃ᶠ j in atTop, ∃ n : ℕ, 800 ≤ n ∧ passesAt (betaAt L M (K j) g₀) (m * mesh L K j) n

variable {L M : ℕ} {g₀ : ℝ} {K : ℕ → ℕ+} {ν : CutoffStates L K} {S : CumulantFamily}

theorem test_tail (hL : 0 < L) (h : Inputs L M g₀ K ν S) {m : ℝ} (hm : 0 < m)
    (hp : Test L M g₀ K m) : Tail L M g₀ K m := by
  unfold Test at hp
  refine hp.mono ?_
  rintro j ⟨n,hn,hs⟩
  have hr := mul_pos hm (mesh_pos hL K j)
  have ht := from_ratio (h.beta_pos j) hr hn hs
  refine ⟨1,0,(arbitrarily_large _ hr hn ht).mono ?_⟩
  rintro t ⟨ht',hu⟩
  rw [pow_zero,one_mul,one_mul]
  have hh : slack (m * mesh L K j) t ≤ Real.exp (-(m * mesh L K j)*t) :=
    Real.exp_le_exp.mpr (by linarith)
  have he := (pressure_bounds (h.beta_pos j) (by omega : 3 ≤ t)).2
  linarith only [he,hu,hh,seed_nonneg (torusData _ (h.beta_pos j)) t]

theorem test_gap (hL : Conventions.IsAdmissibleBlockingFactor L)
    (h : Inputs L M g₀ K ν S) {m : ℝ} (hm : 0 < m) (hp : Test L M g₀ K m) :
    HasMassGap (centredOf S) m ∧ HasUniqueVacuum (centredOf S) :=
  exact_tail_gap hL h hm (test_tail (by have := hL.2; omega) h hm hp)

theorem ratio_floor (hL : Conventions.IsAdmissibleBlockingFactor L)
    (h : Inputs L M g₀ K ν S) (hr : Excitation.Rich S) :
    ∃ D : ℝ, 0 < D ∧ ∀ᶠ j in atTop, ∀ n : ℕ, 800 ≤ n →
      ¬ passesAt (betaAt L M (K j) g₀) (D * mesh L K j) n := by
  obtain ⟨D,hd,hbad⟩ := ceiling hr.2.1 (by norm_num : (0:ℝ) < 1)
  rw [mul_one] at hbad
  have hd' : (0:ℝ) < D := by exact_mod_cast hd
  have hn : ¬ Test L M g₀ K D := fun hp => hbad (test_gap hL h hd' hp).1
  unfold Test at hn
  refine ⟨D,hd',?_⟩
  filter_upwards [not_frequently.mp hn] with j hj n he hh
  exact hj ⟨n,he,hh⟩

#print axioms slack_le
#print axioms lift_rate
#print axioms arbitrarily_large
#print axioms from_ratio
#print axioms test_tail
#print axioms test_gap
#print axioms ratio_floor
end
end GapChain.Thermal
