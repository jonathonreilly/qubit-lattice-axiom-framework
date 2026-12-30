import Parity
import GapChain.Periodic

namespace GapChain.ShortSteps
noncomputable section

def sites (R : Box) : ℕ := R.x * R.y * R.z

variable {β : ℝ}

def paritySpectrum (hb : 0 ≤ β) (R : Box) : BoxSpectrum where
  top := evenBase β ^ sites R
  top_pos := pow_pos (even_pos _) _
  ratio := fun i => if i = 0 then relative β ^ sites R else 0
  nonneg := by intro i; split; exact pow_nonneg (relative_lt hb).1 _; exact le_rfl
  le_one := by intro i; split; exact pow_le_one₀ (relative_lt hb).1 (relative_lt hb).2.le; norm_num
  atThree := by
    refine ((hasSum_ite_eq (0:ℕ) ((relative β ^ sites R)^3)).congr_fun ?_).summable
    intro i
    by_cases h : i = 0 <;> simp [h]

theorem parity_thermal (hb : 0 ≤ β) (R : Box) {a : ℕ} (ha : 0 < a) :
    (paritySpectrum hb R).thermal a = relative β ^ (sites R * a) := by
  rw [pow_mul]
  apply HasSum.tsum_eq
  refine (hasSum_ite_eq (0:ℕ) ((relative β ^ sites R)^a)).congr_fun ?_
  intro i
  by_cases h : i = 0 <;> simp [paritySpectrum,h,zero_pow ha.ne']

theorem parity_weight (hb : 0 ≤ β) (R : Box) {a : ℕ} (ha : 0 < a) :
    (paritySpectrum hb R).weight a = parityZ β (sites R * a) := by
  rw [BoxSpectrum.weight, parity_thermal hb R ha, parity_eq, pow_mul (evenBase β)]
  rfl

def parityTorus (hb : 0 ≤ β) : TorusData where
  spectrum := paritySpectrum hb
  cross := by
    intro R _ i a b ha hb'
    rw [parity_weight hb _ (by omega), parity_weight hb _ (by omega)]
    congr 1
    cases i <;> simp only [Box.replace,sites] <;> ring
  logConvex := fun _ _ _ ha => Wilson.Periodic.weight_logConvex _ ha
  lower := by
    intro R _ i
    refine ⟨-6*β*sites (R.replace i 1),fun a b ha _ => ?_⟩
    rw [parity_weight hb _ (by omega)]
    apply (Real.le_log_iff_exp_le (lt_of_lt_of_le (Real.exp_pos _) (parity_lower hb _))).mpr
    refine le_trans (le_of_eq ?_) (parity_lower hb _)
    congr 1
    cases i <;> simp only [Box.replace,sites] <;> push_cast <;> ring

/-- At any fixed coupling every valid cube has a uniform positive
lattice gap, including zero coupling. -/
theorem parity_gap (hb : 0 ≤ β) :
    ∃ δ : ℝ, 0 < δ ∧ ∀ L : ℕ, 3 ≤ L →
      (δ : EReal) ≤ ((parityTorus hb).spectrum (cube L)).gap := by
  let q := (1 + relative β)/2
  have hq : 0 < q := by unfold q; linarith [(relative_lt hb).1]
  have hql : q < 1 := by unfold q; linarith [(relative_lt hb).2]
  refine ⟨Real.log (1/q), Real.log_pos ((one_lt_div hq).mpr hql),fun L hL => ?_⟩
  let B := paritySpectrum hb (cube L)
  have hr (i : ℕ) : B.ratio i ^ 1 ≤ q := by
    rw [pow_one]
    change (if i = 0 then relative β ^ sites (cube L) else 0) ≤ q
    split
    · have hp : 1 ≤ sites (cube L) := Nat.succ_le_of_lt (by unfold sites cube; dsimp; positivity)
      have h := pow_le_pow_of_le_one (relative_lt hb).1 (relative_lt hb).2.le hp
      rw [pow_one] at h
      unfold q
      linarith [(relative_lt hb).2]
    · exact hq.le
  have h := B.gap_of_pow_bound (by decide : 0 < 1) hr
  rw [if_neg hq.ne',Nat.cast_one,div_one] at h
  exact h

#print axioms parity_thermal
#print axioms parity_weight
#print axioms parity_gap
end
end GapChain.ShortSteps
