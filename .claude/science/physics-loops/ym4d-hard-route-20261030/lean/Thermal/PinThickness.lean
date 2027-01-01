import Thermal.PinGap
import Thermal.SignBox
import Thermal.TurnFit

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
open Filter Wilson.Assembly ShortSteps
open YangMills YangMills.Construction SeparatedTuples LimitTheorem
variable {L M : ℕ} {g₀ : ℝ} {K v : ℕ → ℕ+} {ν : CutoffStates L K} {S : CumulantFamily}

def pinScale := 256 / ribbonRate 4

def pinDepth (β : ℝ) := ⌈pinScale * β⌉₊

theorem pin_scale_pos : 0 < pinScale :=
  div_pos (by norm_num) (Real.exp_pos _)

theorem pin_depth_pos {β : ℝ} (hb : 0 < β) : 0 < pinDepth β :=
  Nat.ceil_pos.mpr (mul_pos pin_scale_pos hb)

theorem pin_toll_small {β : ℝ} (hb : 1 ≤ β) {d : ℕ} (hd : pinDepth β ≤ d) :
    stripToll β 4 4 d ≤ Real.exp (-100*β) := by
  have hr : 0 < ribbonRate 4 := Real.exp_pos _
  have he : ribbonRate 4 ≤ 1 := Real.exp_le_one_iff.mpr (by norm_num)
  have hk : 256*β ≤ d * ribbonRate 4 := by
    rw [← div_le_iff₀ hr,mul_div_right_comm]
    exact (Nat.le_ceil _).trans (Nat.cast_le.mpr hd)
  have hl := hk.trans (mul_le_of_le_one_right (Nat.cast_nonneg d) he)
  have h₁ : Real.exp (-(d*ribbonRate 4)) ≤ Real.exp (-200*β) :=
    Real.exp_le_exp.mpr (by linarith)
  have h₂ : Real.exp (10*β*4-d) ≤ Real.exp (-200*β) :=
    Real.exp_le_exp.mpr (by linarith)
  have ha : (4*β*4+2)*4 ≤ Real.exp (100*β) := by
    linarith only [hb,Real.add_one_le_exp (100*β)]
  unfold stripToll
  calc
    _ ≤ (4*β*4+2) * (4 * Real.exp (-200*β)) :=
      mul_le_mul_of_nonneg_left (by linarith only [h₁,h₂]) (by linarith)
    _ ≤ Real.exp (100*β) * Real.exp (-200*β) := by
      rw [← mul_assoc]
      exact mul_le_mul_of_nonneg_right ha (Real.exp_pos _).le
    _ = _ := by rw [← Real.exp_add]; congr 1; ring

theorem pin_count (t : ℕ) :
    (stripKeys (sides (t+t+2) (testCube t))).card ≤ 8 * (period t)^3 := by
  refine (Finset.card_le_univ _).trans ?_
  simp only [StripKey,Fintype.card_prod,Fintype.card_fin]
  change 2*period t * (2*period t * (2*period t)) ≤ _
  exact le_of_eq (by ring)

theorem pin_error_small {β A : ℝ} (hA : 10000 ≤ A) (hb : 37/100*A ≤ β)
    {d : ℕ} (hd : pinDepth β ≤ d) (t : ℕ) :
    pinError β (testCube t) t d ≤
      96 * (period t:ℝ)^4 * (Real.exp (-(4*A)) * Real.exp (-A/50)) := by
  have hh : (↑(stripKeys (sides (t+t+2) (testCube t))).card : ℝ) ≤ 8 * (period t:ℝ)^3 := by
    exact_mod_cast pin_count t
  have hn : 1 ≤ (period t:ℝ) := by exact_mod_cast (show 1 ≤ period t by unfold period; omega)
  have hc := pow_le_pow_right₀ hn (by decide : 3 ≤ 4)
  refine (mul_le_mul_of_nonneg_left (pin_toll_small (by linarith only [hb,hA]) hd)
    (by positivity : (0:ℝ) ≤ 8 * (stripKeys (sides (t+t+2) (testCube t))).card)).trans ?_
  rw [← Real.exp_add]
  exact mul_le_mul (by linarith only [hh,hc,pow_nonneg (Nat.cast_nonneg (α := ℝ) (period t)) 4])
    (Real.exp_le_exp.mpr (by linarith only [hb,hA])) (Real.exp_pos _).le (by positivity)

#print axioms pin_scale_pos
#print axioms pin_depth_pos
#print axioms pin_toll_small
#print axioms pin_count
#print axioms pin_error_small
end
end GapChain.Thermal
