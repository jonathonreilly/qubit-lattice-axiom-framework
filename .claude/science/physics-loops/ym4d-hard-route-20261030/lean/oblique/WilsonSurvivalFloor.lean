import WilsonExposure

/-!
Lower bound for the positive product in terms of *mean* exposures.
Only affine functions are pushed through a transition. No path
measure or independence between exposures is required.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset Real
namespace ObliqueWilson.Wave.Orbit
open Fold
variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (d : Depth N) (ct : Continuous G.normalizedRealTrace) (β : ℝ)
  (symm : SymmTrace G) (K : ℕ → Bool) (b : ℕ)

def sumRisk : ℕ → ℕ → Obs G N
  | _, 0 => 0
  | j, n+1 =>
    let a := weakest d ct β symm K b (2*(j+2)+1)
    (1/128:ℝ) • (a*a) + compress d ct β b 1 (sumRisk (j+1) n)

private theorem tangent_step (u t s v : ℝ) (p : 0 ≤ u) (h : u ≤ 1)
    (vp : 0 ≤ v) (bound : exp (u-t) * (1+(t-u)-s) ≤ v) :
    exp (-t) * (1+t-(u+s)) ≤ (1-u/2)*v := by
  have m : 1 ≤ (1-u/2)*exp u := by
    have a := mul_le_mul_of_nonneg_left (add_one_le_exp u) (by linarith : 0 ≤ 1-u/2)
    nlinarith only [a,p,h]
  rw [sub_eq_add_neg u t,exp_add,show 1+(t-u)-s = 1+t-(u+s) by ring,
    mul_assoc] at bound
  rcases le_total (exp (-t) * (1+t-(u+s))) 0 with e|e
  · exact e.trans (mul_nonneg (by linarith) vp)
  calc
    _ ≤ (1-u/2)*exp u * (exp (-t)*(1+t-(u+s))) := le_mul_of_one_le_left e m
    _ ≤ _ := by rw [mul_assoc]; exact mul_le_mul_of_nonneg_left bound (by linarith)

theorem tangent (j n : ℕ) (t : ℝ) :
    exp (-t) • ((1+t) • (1 : Obs G N) - sumRisk d ct β symm K b j n) ≤
      survive d ct β symm K b j n := by
  induction n generalizing j t with
  | zero =>
    intro U
    rw [sumRisk,survive]
    change exp (-t) * ((1+t)*1-0) ≤ 1
    rw [exp_neg,inv_mul_le_iff₀ (exp_pos t)]
    linarith only [add_one_le_exp t]
  | succ n ih =>
    intro U
    let a := weakest d ct β symm K b (2*(j+2)+1)
    let u := (1/128:ℝ) * (a U * a U)
    let B := compress d ct β b 1
    let S := sumRisk d ct β symm K b (j+1) n
    let V := survive d ct β symm K b (j+1) n
    have p : 0 ≤ u := mul_nonneg (by norm_num) (mul_self_nonneg _)
    have l : a U ≤ 1 - q d β K b 0 U ^ 2 := margin_le d β K b _ U 0 (by omega)
    have z : 0 ≤ a U := (margin_pos d ct β symm K b _ U).le
    have h : u ≤ 1 := by
      have m := l.trans (sub_le_self _ (sq_nonneg _))
      unfold u
      nlinarith only [m,z]
    have v : 0 ≤ B V := by
      have y := compress_mono d ct β b 1 (survives d ct β symm K b (j+1) n).1
      rwa [map_zero] at y
    have k := compress_mono d ct β b 1 (ih (j+1) (t-u))
    rw [map_smul,map_sub,map_smul,compress_one,show -(t-u) = u-t by ring] at k
    have m := k U
    change exp (u-t) * ((1+(t-u))*1 - B S U) ≤ B V U at m
    rw [mul_one] at m
    rw [survive,sumRisk]
    change exp (-t) * ((1+t)*1-(u+B S U)) ≤ (1-1/256*(a U*a U))*B V U
    rw [mul_one,show 1/256*(a U*a U) = u/2 by unfold u; ring]
    exact tangent_step u t _ _ p h (v U) m

variable [IsProbabilityMeasure (law G N β)]

theorem mean_sumRisk (j n : ℕ) :
    let f := source d ct β b
    test (law G N β) (f*f) (compress d ct β b j (sumRisk d ct β symm K b j n)) =
    (∑ i ∈ range n, exposure d ct β b symm K (j+i))/128 := by
  induction n generalizing j with
  | zero => simp [sumRisk]
  | succ n ih =>
    let e := exposure d ct β b symm K
    have eq : (∑ i ∈ range (n+1), e (j+i)) = e j + ∑ i ∈ range n, e (j+1+i) := by
      rw [sum_range_succ',add_comm,add_zero]
      congr 1
      apply sum_congr rfl
      intro i _
      rw [show j+(i+1) = j+1+i by omega]
    dsimp only at ih ⊢
    rw [sumRisk,map_add,map_smul,compress_next,map_add,map_smul,smul_eq_mul,ih,eq]
    unfold e exposure
    dsimp only
    ring

theorem survival_floor (j n : ℕ) (t : ℝ) :
    exp (-t) * ((1+t)*corr d ct β b 0 -
      (∑ i ∈ range n, exposure d ct β b symm K (j+i))/128) ≤
      unmarked d ct β symm K b j n := by
  let f := source d ct β b
  let C := compress d ct β b j
  let μ := law G N β
  have e : test μ (f*f) 1 = corr d ct β b 0 := by
    rw [corr,moment,pow_zero,Module.End.one_apply]
    change (∫ U, 1 * (f U*f U) ∂μ) = ∫ U, f U * f U ∂μ
    simp
  have h (x y : Obs G N) (l : x ≤ y) : test μ (f*f) (C x) ≤ test μ (f*f) (C y) := by
    apply integral_mono (mul_int μ _ _) (mul_int μ _ _)
    exact fun U => mul_le_mul_of_nonneg_right (compress_mono d ct β b j l U) (mul_self_nonneg _)
  have u := h _ _ (tangent d ct β symm K b j n t)
  unfold C at u
  simp only [map_smul,map_sub,compress_one,smul_eq_mul,e] at u
  rw [mean_sumRisk] at u
  exact u

#print axioms tangent
#print axioms mean_sumRisk
#print axioms survival_floor
end ObliqueWilson.Wave.Orbit
