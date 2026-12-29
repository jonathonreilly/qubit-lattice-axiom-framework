import Surplus

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Phase
noncomputable section

variable {σ : TupleFunctional} {p : IsPosSemidef (reflectionForm σ)}

theorem compare_distance (hr : HasReconstruction σ p) (Z : PositiveSpan) (s : ℝ) :
    let D := energy σ Z 2 - 2*(1-s)*energy σ Z 1 + (1-s)^2*energy σ Z 0
    s^2 * firstCost σ Z + (obs σ Z 0 - obs σ Z 1) - 2*s * obs σ Z 0 ≤ D ∧
      s^2 * energy σ Z 0 ≤ 2 * obs σ Z 0 + 2*D := by
  let T := timeShift σ p
  let x := posClass σ p Z
  let y := move T x
  have d := dynamics hr
  have he : (⟪x,y⟫_ℂ).re - (⟪T 1 x,T 1 y⟫_ℂ).re = ‖y‖^2 := by
    rw [← Complex.sub_re,← d.symm,← d.add,← inner_sub_left]
    exact inner_self_eq_norm_sq (𝕜 := ℂ) y
  have hd : T (1+1) x - ((1-s:ℝ):ℂ) • x = (s:ℂ) • x - y := by
    change T (1+1) x - ((1-s:ℝ):ℂ) • x = (s:ℂ) • x - (x - T (1+1) x)
    rw [Complex.ofReal_sub,Complex.ofReal_one,sub_smul,one_smul]
    abel
  have ho : obs σ Z 0 = ‖y‖^2 := by rw [readout hr,orbit,Nat.cast_zero,d.zero]
  have hu : obs σ Z 1 = ‖T 1 y‖^2 := by rw [readout hr,orbit,Nat.cast_one]
  dsimp only
  rw [energy_distance hr,hd,ho,hu,first_eq hr,energy,pairing hr,orbit,Nat.cast_zero,d.zero]
  constructor
  · have hv := sq_nonneg ‖T 1 ((s:ℂ) • x - y)‖
    rw [map_sub,map_smul,square_shift] at hv
    rw [square_shift]
    dsimp only [x,T] at *
    linarith only [hv,congrArg (fun a : ℝ => 2*s*a) he]
  · have ht := norm_add_le ((s:ℂ) • x - y) y
    rw [sub_add_cancel,norm_smul,Complex.norm_real,Real.norm_eq_abs] at ht
    have hk := pow_le_pow_left₀ (mul_nonneg (abs_nonneg s) (norm_nonneg _)) ht 2
    rw [mul_pow,sq_abs] at hk
    change s^2 * ‖x‖^2 ≤ _
    linarith only [hk,sq_nonneg (‖(s:ℂ) • x - y‖ - ‖y‖)]

theorem improvement_avoids (hs : HasUniqueVacuum σ) {s δ : ℝ}
    (hs₀ : 0 < s) (hs₁ : s < 1/2) (hd : 0 < δ) (hu : δ ≤ 1)
    (h : ∀ Z, δ ≤ surplus σ s Z) : Avoids σ (1-s) (δ*s^2/8) := by
  obtain ⟨p,hr,hf⟩ := hs
  intro Z
  let D := energy σ Z 2 - 2*(1-s)*energy σ Z 1 + (1-s)^2*energy σ Z 0
  have hn : 0 ≤ D := by unfold D; rw [energy_distance hr]; exact sq_nonneg _
  obtain ⟨h₁,h₂⟩ := compare_distance hr Z s
  have hv : δ * obs σ Z 0 ≤ 2 * D := by
    have ha : 0 ≤ obs σ Z 0 := by rw [readout hr,orbit]; exact sq_nonneg _
    rcases ha.eq_or_lt with hz | ha'
    · rw [← hz,mul_zero]; positivity
    have hp : 0 < 1-2*s := by linarith
    let t := Real.sqrt ((1-2*s)/obs σ Z 0)
    have ht : t^2 * obs σ Z 0 = 1-2*s := by
      rw [show t^2 = _ from Real.sq_sqrt (div_pos hp ha').le,div_mul_cancel₀ _ ha'.ne']
    have hg := h ((t:ℂ) • Z)
    rw [surplus_scaled hr,ht,sub_self,zero_pow (by decide : 2 ≠ 0),zero_add] at hg
    have hq : δ ≤ 2*t^2 * D := hg.trans (mul_le_mul_of_nonneg_left h₁ (by positivity))
    calc
      _ ≤ 2*t^2 * D * obs σ Z 0 := mul_le_mul_of_nonneg_right hq ha
      _ = 2 * (t^2 * obs σ Z 0) * D := by ring
      _ ≤ _ := by rw [ht]; linarith only [mul_nonneg hs₀.le hn]
  change δ * s^2 / 8 * energy σ Z 0 ≤ D
  have he : s^2 * energy σ Z 0 ≤ 2 * obs σ Z 0 + 2*D := h₂
  linarith only [hv,mul_le_mul_of_nonneg_left he hd.le,
    mul_le_mul_of_nonneg_right hu hn,hn]

#print axioms compare_distance
#print axioms improvement_avoids
end
end Phase
