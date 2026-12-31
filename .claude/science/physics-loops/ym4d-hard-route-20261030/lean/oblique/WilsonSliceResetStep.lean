import WilsonSliceReset

/-!
The stationary transfer has a nonnegative quadratic form. Its
action on each odd function is diagonal in the level index.
-/
noncomputable section
open Finset
namespace ObliqueWilson.Time.Reset

variable {K : ℕ}

def step (f : State K → ℝ) (x : State K) := ∑ y, kernel x y * f y
def ip (f g : State K → ℝ) := ∑ x, pi x * f x * g x

theorem expand (f : State K → ℝ) (x : State K) :
    step f x = stay x.1.val * f x + (1-stay x.1.val) * (∑ y, reset y * f y) / norm K := by
  simp only [step,kernel,add_mul,ite_mul,zero_mul,sum_add_distrib,sum_ite_eq,mem_univ,
    ↓reduceIte,div_mul_eq_mul_div,mul_assoc,← sum_div,← mul_sum]

theorem form (f : State K → ℝ) :
    ip f (step f) =
      (∑ x, pi x * stay x.1.val * f x ^ 2) + (∑ x, reset x * f x)^2 / norm K := by
  rw [ip,sq,sum_mul,Finset.sum_div,← sum_add_distrib]
  apply sum_congr rfl
  intro x _
  rw [expand,reset]
  ring

theorem psd (f : State K → ℝ) : 0 ≤ ip f (step f) := by
  rw [form]
  exact add_nonneg (sum_nonneg fun x _ =>
    mul_nonneg (mul_nonneg (pi_pos x).le (live _).1.le) (sq_nonneg _))
    (div_nonneg (sq_nonneg _) (norm_pos K).le)

def mark (x : State K) : ℝ := if x.2 then 1 else -1

theorem fair (u v : ℕ → ℝ) : ∑ x : State K, u x.1.val * (v x.1.val * mark x) = 0 := by
  rw [Fintype.sum_prod_type]
  simp [mark]

theorem odd (v : ℕ → ℝ) (x : State K) :
    step (fun y => v y.1.val * mark y) x = stay x.1.val * (v x.1.val * mark x) := by
  rw [expand]
  have a : ∑ y : State K, reset y * (v y.1.val * mark y) = 0 :=
    fair (fun i => mass i / (2*total K) * (1-stay i)) v
  rw [a,mul_zero,zero_div,add_zero]

theorem centered (K : ℕ) : ∑ x : State K, pi x * mark x = 0 := by
  simpa only [one_mul,pi] using
    (fair (K:=K) (fun i => mass i / (2*total K)) (fun _ => 1))

def predict (K : ℕ) : ℕ → State K → ℝ
  | 0 => mark
  | n+1 => step (predict K n)

theorem forward (n : ℕ) (x : State K) :
    predict K n x = stay x.1.val ^ n * mark x := by
  induction n generalizing x with
  | zero => simp [predict]
  | succ n ih =>
    rw [predict,funext ih,odd (fun i => stay i ^ n),pow_succ',mul_assoc]

def mode (K : ℕ) (x : State K) := (if x.1.val=K then 1 else 0) * mark x

theorem eigen (K : ℕ) :
    (∑ x, pi x * mode K x) = 0 ∧ mode K ≠ 0 ∧
      ∀ x, step (mode K) x = stay K * mode K x := by
  refine ⟨fair (fun i => mass i / (2*total K)) (fun i => if i=K then 1 else 0),?_,?_⟩
  · intro e
    have a := congrFun e (⟨K,by omega⟩,true)
    simp [mode,mark] at a
  intro x
  unfold mode
  rw [odd (fun i => if i=K then 1 else 0)]
  by_cases h : x.1.val = K <;> simp [h]

theorem slow (K : ℕ) : 1 - Real.log 32 / 2^K ≤ stay K := by
  unfold stay
  rw [sub_eq_add_neg,← neg_div,add_comm]
  exact Real.add_one_le_exp _

#print axioms form
#print axioms psd
#print axioms centered
#print axioms forward
#print axioms eigen
#print axioms slow
end ObliqueWilson.Time.Reset
