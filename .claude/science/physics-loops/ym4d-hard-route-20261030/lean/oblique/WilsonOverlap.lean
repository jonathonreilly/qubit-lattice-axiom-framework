import Mathlib

/-!
An upper bound on the *loss* from a cut. Many independent changes
of the field can force the squared response close to one. The
finite average is over choices of changes, with the field fixed.
-/
noncomputable section
open Finset
namespace ObliqueWilson.Overlap
variable {A I : Type*} [Fintype A] [Fintype I] [DecidableEq I]

/-- Normalized square roots of two weights over the same choices. -/
structure Split (c : ℝ) (u v : A → ℝ) : Prop where
  low : ∀ i, c ≤ u i
  nonneg : ∀ i, 0 ≤ v i
  norm₁ : ∑ i, (u i)^2 = 1
  norm₂ : ∑ i, (v i)^2 = 1
  apart : ∃ i j, 5 * u i * v j ≤ 4 * u j * v i

def factor (c : ℝ) := 1 - c^2 / 200

theorem single {c : ℝ} (hc : 0 < c) {u v : A → ℝ} (h : Split c u v) :
    ∑ i, u i * v i ≤ factor c := by
  have bad : ∃ i, c/10 ≤ |u i - v i| := by
    by_contra! close
    obtain ⟨i,j,t⟩ := h.apart
    have a : v i < 11/10 * u i := by linarith only [(abs_lt.mp (close i)).1, h.low i]
    have b : 9/10 * u j < v j := by linarith only [(abs_lt.mp (close j)).2, h.low j]
    have p := hc.trans_le (h.low i)
    have q := hc.trans_le (h.low j)
    linarith only [t, mul_lt_mul_of_pos_left a q, mul_lt_mul_of_pos_left b p, mul_pos p q]
  obtain ⟨i,t⟩ := bad
  have e : (c/10)^2 ≤ ∑ j, (u j - v j)^2 := by
    have b := pow_le_pow_left₀ (by positivity) t 2
    rw [sq_abs] at b
    exact b.trans (single_le_sum (f := fun j => (u j - v j)^2) (fun _ _ => sq_nonneg _) (mem_univ i))
  have id (j : A) : (u j - v j)^2 = (u j)^2 + (v j)^2 - 2*(u j*v j) := by ring
  simp only [id,sum_sub_distrib,sum_add_distrib,← mul_sum,h.norm₁,h.norm₂] at e
  unfold factor
  linarith only [e]

def tensor (a : ℝ) (u : I → A → ℝ) (s : I → A) := a * ∏ i, u i (s i)

theorem scalar (a b : ℝ) (u v : I → A → ℝ) :
    (∑ s, tensor a u s * tensor b v s) = a*b * ∏ i, ∑ j, u i j * v i j := by
  rw [Fintype.prod_sum (κ := fun _ : I => A) (fun i j => u i j * v i j),mul_sum]
  apply sum_congr rfl
  intro s _
  rw [prod_mul_distrib]
  unfold tensor
  ring

def cost (p q : ℝ) := (p+q)*(1-((p-q)/(p+q))^2)

theorem harmonic {u v : ℝ} (hu : 0 ≤ u) (hv : 0 ≤ v) :
    cost (u^2) (v^2) ≤ 2*(u*v) := by
  unfold cost
  by_cases z : u^2+v^2 = 0
  · rw [z,zero_mul]
    positivity
  have p : 0 < u^2+v^2 := lt_of_le_of_ne (by positivity) (Ne.symm z)
  have e : (u^2+v^2)*(1-((u^2-v^2)/(u^2+v^2))^2) = 4*(u*v)^2/(u^2+v^2) := by
    field_simp
    ring
  rw [e,div_le_iff₀ p]
  nlinarith only [mul_nonneg (mul_nonneg hu hv) (sq_nonneg (u-v))]

/-- Pointwise factorization of a pair of arrays indexed by all independent choices. -/
def Separated (c : ℝ) (p q : (I → A) → ℝ) : Prop :=
  ∃ (a b : ℝ) (u v : I → A → ℝ), 0 ≤ a ∧ 0 ≤ b ∧ (∀ i, Split c (u i) (v i)) ∧
    (∀ s, p s = (tensor a u s)^2) ∧ (∀ s, q s = (tensor b v s)^2)

theorem product {c : ℝ} (hc : 0 < c) {p q : (I → A) → ℝ}
    (h : Separated c p q) :
    ∑ s, cost (p s) (q s) ≤ factor c ^ Fintype.card I * ∑ s, (p s + q s) := by
  obtain ⟨a,b,u,v,ha,hb,d,e,f⟩ := h
  have up (i : I) (j : A) := hc.le.trans ((d i).low j)
  have vp (i : I) (j : A) := (d i).nonneg j
  have n : (∑ s, (p s + q s)) = a^2+b^2 := by
    simp only [e,f,sum_add_distrib,sq,scalar]
    have z (i : I) := (d i).norm₁
    have w (i : I) := (d i).norm₂
    simp only [← sq,z,w,prod_const_one,mul_one]
  have l : (∏ i, ∑ j, u i j * v i j) ≤ factor c ^ Fintype.card I := by
    rw [← card_univ,← prod_const]
    apply prod_le_prod
    · exact fun i _ => sum_nonneg fun j _ => mul_nonneg (up i j) (vp i j)
    · exact fun i _ => single hc (d i)
  calc
    _ ≤ ∑ s, 2 * (tensor a u s * tensor b v s) := by
      refine sum_le_sum fun s _ => ?_
      rw [e,f]
      exact harmonic (mul_nonneg ha (prod_nonneg fun i _ => up i _))
        (mul_nonneg hb (prod_nonneg fun i _ => vp i _))
    _ = (2*(a*b)) * ∏ i, ∑ j, u i j * v i j := by rw [← mul_sum,scalar,← mul_assoc]
    _ ≤ (a^2+b^2) * factor c ^ Fintype.card I :=
      mul_le_mul (by nlinarith only [sq_nonneg (a-b)]) l
        (prod_nonneg fun i _ => sum_nonneg fun j _ => mul_nonneg (up i j) (vp i j))
        (by positivity)
    _ = _ := by rw [n,mul_comm]

#print axioms single
#print axioms harmonic
#print axioms product
end ObliqueWilson.Overlap
