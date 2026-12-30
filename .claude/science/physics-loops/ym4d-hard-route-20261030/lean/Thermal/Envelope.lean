import Thermal.Rates
import Thermal.Physical

/-! A pressure lower bound uniform even over unbounded physical
lengths, and a sufficient upper test allowing arbitrary lengths. -/

namespace GapChain.Thermal
open ShortSteps Wilson.Assembly Filter
open YangMills YangMills.Construction SeparatedTuples LimitTheorem
noncomputable section

theorem small_log {u : ℝ} (h : 0 ≤ u) (hu : u ≤ 1) :
    u / 2 ≤ Real.log (1+u) := by
  have hp : 0 < 1+u := by linarith
  refine le_trans ?_ (Real.one_sub_inv_le_log_of_pos hp)
  apply le_of_mul_le_mul_right _ hp
  rw [sub_mul,inv_mul_cancel₀ hp.ne']
  nlinarith

theorem tiny_seed {β : ℝ} (hβ : 0 < β) {n : ℕ} (hn : 3 ≤ n)
    {u : ℝ} (hu : 0 ≤ u) (hu' : u ≤ 1) (hs : 10082 * pressure n β ≤ u) :
    5041 * (torusData β hβ).seed n ≤ u := by
  let r := u/5041
  have hr : 0 ≤ r := by dsimp [r]; positivity
  have hr' : r < 1 := by dsimp [r]; linarith
  have h : pressure n β ≤ Real.log (1+r) :=
    le_trans (by dsimp [r]; linarith : pressure n β ≤ r/2) (small_log hr hr'.le)
  have hmul : r * (1+r^2) ≤ 2*r := by
    have hsq : r^2 ≤ 1 := pow_le_one₀ hr hr'.le
    nlinarith [mul_le_mul_of_nonneg_left hsq hr]
  have ht : (torusData β hβ).seed n ≤ r :=
    invert hn ((test_iff β hβ hn hr).mp h) hr hr hr' hmul
  dsimp [r] at ht
  linarith

def mesh (L : ℕ) (K : ℕ → ℕ+) (j : ℕ) : ℝ :=
  PeriodicLattice.meshSize L ((K j : ℕ) : ℤ)

theorem mesh_pos {L : ℕ} (hL : 0 < L) (K : ℕ → ℕ+) (j : ℕ) : 0 < mesh L K j :=
  zpow_pos (by exact_mod_cast hL) _

def Upper (L M : ℕ) (g₀ : ℝ) (K : ℕ → ℕ+) (m : ℝ) : Prop :=
  ∃ᶠ j in atTop, ∃ n : ℕ, 800 ≤ n ∧
    10082 * pressure n (betaAt L M (K j) g₀) ≤ Real.exp (-(m * mesh L K j)*n)

def Lower (L M : ℕ) (g₀ : ℝ) (K : ℕ → ℕ+) (D : ℝ) : Prop :=
  ∀ᶠ j in atTop, ∀ n : ℕ, 800 ≤ n →
    Real.exp (-(D * mesh L K j)*n) < 10082 * pressure n (betaAt L M (K j) g₀)

variable {L M : ℕ} {g₀ : ℝ} {K v : ℕ → ℕ+} {ν : CutoffStates L K} {S : CumulantFamily}

theorem upper_gap (hL : Conventions.IsAdmissibleBlockingFactor L)
    (h : Inputs L M g₀ K ν S) {m : ℝ} (hm : 0 < m) (hp : Upper L M g₀ K m) :
    HasMassGap (centredOf S) m ∧ HasUniqueVacuum (centredOf S) := by
  suffices hg : HasMassGap (centredOf S) m from ⟨hg,hg.uniqueVacuum hm⟩
  apply rate_gap hL h hm
  unfold Upper at hp
  refine hp.mono ?_
  rintro j ⟨n,hn,hs⟩
  have ha := mesh_pos (by have := hL.2; omega : 0 < L) K j
  exact ⟨n,hn,tiny_seed (h.beta_pos j) (by omega) (Real.exp_pos _).le
    (Real.exp_le_one_iff.mpr (mul_nonpos_of_nonpos_of_nonneg
      (neg_nonpos.mpr (mul_pos hm ha).le) (Nat.cast_nonneg _))) hs⟩

theorem lower_pressure (hL : Conventions.IsAdmissibleBlockingFactor L)
    (h : Inputs L M g₀ K ν S) (hr : Excitation.Rich S) :
    ∃ D : ℝ, 0 < D ∧ Lower L M g₀ K D := by
  obtain ⟨D,hd,hbad⟩ := ceiling hr.2.1 (by norm_num : (0:ℝ) < 1)
  rw [mul_one] at hbad
  have hd' : (0:ℝ) < D := by exact_mod_cast hd
  have hn : ¬ Upper L M g₀ K D := fun hp => hbad (upper_gap hL h hd' hp).1
  unfold Upper at hn
  refine ⟨D,hd',?_⟩
  filter_upwards [not_frequently.mp hn] with j hj n he
  exact lt_of_not_ge fun hl => hj ⟨n,he,hl⟩

theorem lower_at_scale {D : ℝ} (hd : 0 < D) (hl : Lower L M g₀ K D)
    (hL : 0 < L) (A : ℕ) :
    ∀ᶠ j in atTop, ∀ n : ℕ, 800 ≤ n → n ≤ A * L^(K j : ℕ) →
      Real.exp (-D*A) < 10082 * pressure n (betaAt L M (K j) g₀) := by
  filter_upwards [hl] with j hj n hn he
  refine lt_of_le_of_lt (Real.exp_le_exp.mpr ?_) (hj n hn)
  have hle : (n:ℝ) ≤ A * (L:ℝ)^(K j : ℕ) := by exact_mod_cast he
  have hpow : 0 < (L:ℝ)^(K j : ℕ) := by positivity
  have hm : mesh L K j * n ≤ A := by
    simp only [mesh,PeriodicLattice.meshSize,zpow_neg,zpow_natCast]
    rw [inv_mul_le_iff₀ hpow,mul_comm]
    exact hle
  linarith [mul_le_mul_of_nonneg_left hm hd.le]

#print axioms small_log
#print axioms tiny_seed
#print axioms mesh_pos
#print axioms upper_gap
#print axioms lower_pressure
#print axioms lower_at_scale
end
end GapChain.Thermal
