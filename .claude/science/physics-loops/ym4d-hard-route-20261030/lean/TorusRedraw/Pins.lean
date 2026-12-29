import Mathlib

/-! Exact comparison for a model of noisy signs. This is not a Wilson
model. The transfer has a uniform one-coordinate pin comparison and
a slow mode. The comparison tests the proposed use of the patch estimate. -/

open Finset
namespace TorusRedraw.Pins
noncomputable section

abbrev Wall (n : ℕ) := Fin n → Bool
variable {n : ℕ}

def coin (b x : Bool) : ℝ := if x=b then 9/10 else 1/10
def law (b : Bool) (x : Wall n) := ∏ i, coin b (x i)
def mix (x : Wall n) := (law true x + law false x)/2
def score (x : Wall n) := (law true x - law false x)/(law true x + law false x)
def step (x y : Wall n) :=
  (law true x * law true y + law false x * law false y)/(law true x + law false x)
def rate (n : ℕ) := ∑ x : Wall n, mix x * score x ^ 2

theorem pos (b) (x : Wall n) : 0 < law b x := by
  apply prod_pos
  intro i _
  unfold coin
  split <;> norm_num

theorem normalized (b : Bool) : ∑ x : Wall n, law b x = 1 := by
  have one : ∑ c : Bool, coin b c = 1 := by cases b <;> norm_num [coin]
  calc
    _ = ∏ _i : Fin n, ∑ c : Bool, coin b c := by rw [Fintype.prod_sum]; rfl
    _ = _ := by simp only [one, prod_const_one]

theorem markov (x : Wall n) : ∑ y : Wall n, step x y = 1 := by
  have hp := add_pos (pos true x) (pos false x)
  simp only [step, ← sum_div, sum_add_distrib, ← mul_sum, normalized, mul_one, div_self hp.ne']

theorem split (x y : Wall n) : step x y = mix y * (1+score x*score y) := by
  have hx := add_pos (pos true x) (pos false x)
  have hy := add_pos (pos true y) (pos false y)
  unfold step mix score
  field_simp
  ring

theorem centered : ∑ x : Wall n, mix x * score x = 0 := by
  calc
    _ = ∑ x : Wall n, (law true x - law false x)/2 := by
      refine sum_congr rfl fun x _ => ?_
      have hx := add_pos (pos true x) (pos false x)
      unfold mix score
      field_simp
    _ = _ := by rw [← sum_div, sum_sub_distrib, normalized, normalized]; norm_num

theorem eigen (x : Wall n) : ∑ y, step x y * score y = rate n * score x := by
  calc
    _ = ∑ y, (mix y * score y + mix y * score y ^ 2 * score x) := by
      refine sum_congr rfl fun y _ => ?_
      rw [split]
      ring
    _ = _ := by rw [sum_add_distrib, centered, ← sum_mul, zero_add]; rfl

theorem affinity (x : Wall n) : law true x * law false x = ((3/10 : ℝ)^n)^2 := by
  unfold law
  rw [← prod_mul_distrib]
  calc
    _ = ∏ _i : Fin n, ((3/10 : ℝ)^2) := by
      refine prod_congr rfl fun i _ => ?_
      cases x i <;> norm_num [coin]
    _ = _ := by simp [← pow_mul,Nat.mul_comm]

theorem slow (n : ℕ) : 1-(3/5:ℝ)^n ≤ rate n ∧ rate n ≤ 1 := by
  have total : ∑ x : Wall n, mix x = 1 := by
    unfold mix
    rw [← sum_div, sum_add_distrib, normalized, normalized]
    norm_num
  have err (x : Wall n) :
      0 ≤ mix x - mix x * score x^2 ∧ mix x - mix x * score x^2 ≤ (3/10:ℝ)^n := by
    let a := law true x
    let b := law false x
    let s := (3/10:ℝ)^n
    have ap : 0 < a := pos _ _
    have bp : 0 < b := pos _ _
    have sp : 0 < s := by unfold s; positivity
    have eq : a*b = s^2 := affinity x
    have id : mix x - mix x * score x^2 = 2*a*b/(a+b) := by
      change (a+b)/2 - (a+b)/2*((a-b)/(a+b))^2 = _
      field_simp
      ring
    rw [id]
    refine ⟨by positivity, (div_le_iff₀ (add_pos ap bp)).mpr ?_⟩
    change 2*a*b ≤ s*(a+b)
    have ham : 2*s ≤ a+b := by
      apply (sq_le_sq₀ (by positivity) (by positivity)).mp
      nlinarith only [sq_nonneg (a-b), eq]
    nlinarith only [mul_le_mul_of_nonneg_left ham sp.le, eq]
  have count : ∑ _x : Wall n, (3/10:ℝ)^n = (3/5:ℝ)^n := by
    simp [Wall, ← mul_pow]
    norm_num
  have ub := sum_le_sum (s := univ) fun x _ => (err x).2
  have lb := sum_nonneg (s := univ) fun x _ => (err x).1
  rw [sum_sub_distrib,total,count] at ub
  rw [sum_sub_distrib,total] at lb
  unfold rate
  constructor <;> linarith

theorem one_flip (b : Bool) (i : Fin n) (x y : Wall n)
    (eq : ∀ j, j ≠ i → x j = y j) : law b x ≤ 9*law b y := by
  have a : coin b (x i) ≤ 9*coin b (y i) := by
    unfold coin
    split_ifs <;> norm_num
  let u := univ.erase i
  have same : (∏ j ∈ u, coin b (x j)) = ∏ j ∈ u, coin b (y j) :=
    prod_congr rfl fun j hj => by rw [eq j (mem_erase.mp hj).1]
  have hp : 0 ≤ ∏ j ∈ u, coin b (y j) := by
    refine prod_nonneg fun _ _ => ?_
    unfold coin
    split <;> norm_num
  unfold law
  rw [← mul_prod_erase _ _ (mem_univ i), ← mul_prod_erase univ (fun j => coin b (y j)) (mem_univ i),
      same, ← mul_assoc]
  exact mul_le_mul_of_nonneg_right a hp

theorem pin (i : Fin n) (l r x y : Wall n)
    (eq : ∀ j, j ≠ i → x j = y j) :
    step l x * step x r ≤ 9^3 * (step l y * step y r) := by
  have ax := one_flip true i x y eq
  have bx := one_flip false i x y eq
  have ay := one_flip true i y x fun j h => (eq j h).symm
  have by' := one_flip false i y x fun j h => (eq j h).symm
  have pl := pos true l
  have ql := pos false l
  have pr := pos true r
  have qr := pos false r
  have px := pos true x
  have qx := pos false x
  have py := pos true y
  have qy := pos false y
  have a : step l x ≤ 9 * step l y := by
    unfold step
    rw [← mul_div_assoc]
    apply div_le_div_of_nonneg_right _ (by positivity)
    linarith only [mul_le_mul_of_nonneg_left ax pl.le, mul_le_mul_of_nonneg_left bx ql.le]
  have b : step x r ≤ 81 * step y r := by
    unfold step
    rw [← mul_div_assoc, div_le_div_iff₀ (by positivity) (by positivity)]
    have c : law true x*law true r + law false x*law false r ≤
        9*(law true y*law true r + law false y*law false r) := by
      linarith only [mul_le_mul_of_nonneg_right ax pr.le, mul_le_mul_of_nonneg_right bx qr.le]
    have d : law true y + law false y ≤ 9*(law true x + law false x) := by linarith
    linarith only [mul_le_mul c d (by positivity) (by positivity)]
  have h := mul_le_mul a b (by unfold step; positivity) (by unfold step; positivity)
  linarith only [h]

theorem check_ten : (1 - rate 10 ^ 2)^2 < (1:ℝ)/9^3 := by
  obtain ⟨l,u⟩ := slow 10
  norm_num at l
  have a : (99:ℝ)/100 < rate 10 := by linarith
  have b : 0 ≤ 1 - rate 10 ^ 2 := by nlinarith
  have c : 1 - rate 10 ^ 2 < 1/50 := by nlinarith
  nlinarith

#print axioms eigen
#print axioms markov
#print axioms pin
#print axioms slow
#print axioms check_ten
end
end TorusRedraw.Pins
