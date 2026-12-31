import WilsonSliceCurvatureSum

/-!
A finite stationary comparison chain. With probability r_j the
state is retained. Otherwise redraw the level and a fair sign.
The redraw weights make detailed balance exact.
-/
noncomputable section
open Finset
namespace ObliqueWilson.Time.Reset

def stay (j : ℕ) := Real.exp (-Real.log 32 / 2^j)
def mass (j : ℕ) : ℝ := (1/256)^j

theorem live (j : ℕ) : 0 < stay j ∧ stay j < 1 :=
  ⟨Real.exp_pos _,Real.exp_lt_one_iff.mpr
    (div_neg_of_neg_of_pos (neg_neg_of_pos (Real.log_pos (by norm_num))) (by positivity))⟩

abbrev State (K : ℕ) := Fin (K+1) × Bool
variable (K : ℕ)
def total := ∑ i ∈ range (K+1), mass i

theorem size : 1 ≤ total K ∧ total K ≤ 2 := by
  have e : mass (K+1) = mass K * (1/256) := pow_succ _ _
  have recu : 255 * total K = 256*(1-mass (K+1)) := by
    clear e
    induction K with
    | zero => norm_num [total,mass]
    | succ K ih =>
      rw [total,sum_range_succ,← total,show mass (K+1+1) = mass (K+1) * (1/256) from pow_succ _ _]
      linarith only [ih]
  have p : mass K ≤ 1 := pow_le_one₀ (by norm_num) (by norm_num)
  have z : 0 ≤ mass (K+1) := by unfold mass; positivity
  constructor <;> linarith only [recu,z,p,e]

theorem total_pos : 0 < total K := zero_lt_one.trans_le (size K).1

variable {K}

def pi (x : State K) := mass x.1.val / (2*total K)
def reset (x : State K) := pi x * (1-stay x.1.val)
def norm (K : ℕ) := ∑ x : State K, reset x

theorem pi_pos (x : State K) : 0 < pi x :=
  div_pos (by unfold mass; positivity) (mul_pos (by norm_num) (total_pos K))

theorem reset_pos (x : State K) : 0 < reset x :=
  mul_pos (pi_pos x) (sub_pos.mpr (live _).2)

theorem norm_pos (K : ℕ) : 0 < norm K :=
  sum_pos (fun x _ => reset_pos x) univ_nonempty

theorem levels (f : ℕ → ℝ) :
    ∑ j : Fin (K+1), f j.val = ∑ j ∈ range (K+1), f j :=
  Fin.sum_univ_eq_sum_range _ _

theorem normalized (K : ℕ) : ∑ x : State K, pi x = 1 := by
  rw [Fintype.sum_prod_type]
  simp only [pi,Fintype.sum_bool,← sum_div,← two_mul,← mul_sum,levels mass]
  exact div_self (mul_pos (by norm_num) (total_pos K)).ne'

def kernel (x y : State K) :=
  (if x=y then stay x.1.val else 0) + (1-stay x.1.val) * reset y / norm K

theorem positive (x y : State K) : 0 < kernel x y := by
  apply add_pos_of_nonneg_of_pos
  · split
    · exact (live _).1.le
    · exact le_rfl
  exact div_pos (mul_pos (sub_pos.mpr (live _).2) (reset_pos y)) (norm_pos K)

theorem rows (x : State K) : ∑ y, kernel x y = 1 := by
  simp only [kernel,sum_add_distrib,sum_ite_eq,mem_univ,↓reduceIte,← sum_div,← mul_sum]
  rw [← norm,mul_div_cancel_right₀ _ (norm_pos K).ne']
  ring

theorem balance (x y : State K) : pi x * kernel x y = pi y * kernel y x := by
  by_cases e : x = y
  · rw [e]
  simp only [kernel,e,Ne.symm e,↓reduceIte,reset]
  ring

theorem stationary (y : State K) : ∑ x, pi x * kernel x y = pi y := by
  simp_rw [balance _ y]
  rw [← mul_sum,rows,mul_one]

#print axioms size
#print axioms normalized
#print axioms positive
#print axioms rows
#print axioms balance
#print axioms stationary
end ObliqueWilson.Time.Reset
