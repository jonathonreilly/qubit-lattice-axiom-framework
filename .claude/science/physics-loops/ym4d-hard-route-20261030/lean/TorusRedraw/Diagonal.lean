import Mathlib

/-! Heat kernel weights of a diagonal stress difference, with the
transfer axis one of the two indices. S is a single momentum component.
The factor E^5 and the common radial factor 2π are left outside. -/

open MeasureTheory Set
namespace TorusRedraw.Diagonal

noncomputable def P₀ (z : ℝ) := z + 2/3*z^3 + 1/5*z^5
noncomputable def P₂ (z : ℝ) := 2/3*z - 8/9*z^3 + 22/15*z^5
noncomputable def S₀ (z : ℝ) := 1/3*z^3
noncomputable def S₂ (z : ℝ) := 5/9*z^3 - 1/3*z^5

-- Angular averages after writing s/E² = 1-z² and q/E² = z².
theorem weights (z : ℝ) :
    let s := 1-z^2
    let q := z^2
    P₀ z = z*(1+2*q/3+q^2/5) ∧
    P₂ z = z*(q^2+s^2+2*s*q/3+q^2/5+2*q/3) - P₀ z/3 ∧
    S₀ z = z*(q^2+s*q)/3 ∧
    S₂ z = z*(2*q^2+5*s*q)/9 := by
  dsimp only [P₀,P₂,S₀,S₂]
  constructor
  · ring
  constructor
  · ring
  constructor <;> ring

theorem dominates {z : ℝ} (hz : 0 ≤ z) : 3*S₀ z ≤ P₀ z ∧ 3*S₂ z ≤ P₂ z := by
  unfold P₀ P₂ S₀ S₂
  constructor
  · linarith only [mul_nonneg hz (sq_nonneg (6*z^2-5)), hz]
  · linarith only [mul_nonneg hz (sq_nonneg (222*z^2-115)), hz]

theorem ordered : Monotone P₀ ∧ Monotone P₂ := by
  constructor
  · have d (z : ℝ) : HasDerivAt P₀ (1+2*z^2+z^4) z := by
      have a := ((hasDerivAt_id' z).add (((hasDerivAt_id' z).pow 3).const_mul
        ((2:ℝ)/3))).add (((hasDerivAt_id' z).pow 5).const_mul ((1:ℝ)/5))
      norm_num at a
      unfold P₀
      convert! a using 1
      ring
    apply monotone_of_deriv_nonneg (fun z => (d z).differentiableAt)
    intro z
    rw [(d z).deriv]
    positivity
  · have d (z : ℝ) : HasDerivAt P₂ ((2-8*z^2+22*z^4)/3) z := by
      have a := (((hasDerivAt_id' z).const_mul ((2:ℝ)/3)).sub
        (((hasDerivAt_id' z).pow 3).const_mul ((8:ℝ)/9))).add
        (((hasDerivAt_id' z).pow 5).const_mul ((22:ℝ)/15))
      norm_num at a
      unfold P₂
      convert! a using 1
      ring
    apply monotone_of_deriv_nonneg (fun z => (d z).differentiableAt)
    intro z
    rw [(d z).deriv]
    linarith only [sq_nonneg (11*z^2-2)]

noncomputable def speed (E s : ℝ) :=
  if E ≤ 0 then 0 else Real.sqrt (1-s/E^2)

theorem speed_nonneg (E s : ℝ) : 0 ≤ speed E s := by
  unfold speed
  split
  · exact le_rfl
  · exact Real.sqrt_nonneg _

theorem speed_mono {s : ℝ} (hs : 0 ≤ s) : Monotone (fun E => speed E s) := by
  intro a b h
  by_cases ha : a ≤ 0
  · simpa only [speed, if_pos ha] using speed_nonneg b s
  have hp := not_le.mp ha
  simp only [speed, if_neg ha, if_neg (hp.trans_le h).not_ge]
  exact Real.sqrt_le_sqrt (sub_le_sub_left
    (div_le_div_of_nonneg_left hs (by positivity) (pow_le_pow_left₀ hp.le h 2)) _)

noncomputable def shell (ρ : Measure ℝ) (w : ℝ → ℝ) (E : ℝ) :=
  ∫ s, w (speed E s) ∂ρ

structure Data (ρ : Measure ℝ) (p v : ℝ → ℝ) : Prop where
  support : ∀ᵐ s ∂ρ, 0 ≤ s
  ip : ∀ E, Integrable (fun s => p (speed E s)) ρ
  iv : ∀ E, Integrable (fun s => v (speed E s)) ρ

variable {ρ σ : Measure ℝ} {p v : ℝ → ℝ}
theorem Data.mono (h : Data ρ p v) (hm : Monotone p) : Monotone (shell ρ p) := by
  intro a b hab
  refine integral_mono_ae (h.ip a) (h.ip b) ?_
  filter_upwards [h.support] with s hs
  exact hm (speed_mono hs hab)

theorem Data.three (h : Data ρ p v) (hd : ∀ z, 0 ≤ z → 3*v z ≤ p z) (E : ℝ) :
    3*shell ρ v E ≤ shell ρ p E := by
  unfold shell
  rw [← integral_const_mul]
  exact integral_mono ((h.iv E).const_mul _) (h.ip E) fun s => hd _ (speed_nonneg E s)

theorem diagonal (h : Data ρ P₀ S₀) (g : Data σ P₂ S₂) :
    Monotone (fun E => shell ρ P₀ E + shell σ P₂ E) ∧
    ∀ E, 3 * (shell ρ S₀ E + shell σ S₂ E) ≤ shell ρ P₀ E + shell σ P₂ E := by
  constructor
  · exact (h.mono ordered.1).add (g.mono ordered.2)
  intro E
  rw [mul_add]
  exact add_le_add (h.three (fun _ hz => (dominates hz).1) E)
    (g.three (fun _ hz => (dominates hz).2) E)

#print axioms weights
#print axioms diagonal
end TorusRedraw.Diagonal
