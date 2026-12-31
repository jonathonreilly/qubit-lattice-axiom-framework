import WilsonShearDensity

/-! Exactly the same three geometric factors as in the Wilson test.
Here the time and the other odd coordinate are the two inner indices. -/
noncomputable section
open Finset
namespace ObliqueWilson.Time.Shear.Comparison
open Smear (w)
variable {N t d : ℕ} [NeZero N]

def source (t : ℕ) (a : ZMod N) : Coeff N :=
  fun z x y => if x = a then w t z.1 * w t z.2 * w t y else 0

theorem unit_source (t : ℕ) (a : ZMod N) : ∑ z, ∑ x, ∑ y, source t a z x y = 1 := by
  simp [source,← mul_sum,Smear.mass,Fintype.sum_prod_type]

theorem filtered_cov (d t : ℕ) (a b : ZMod N) :
    cov d (source t a) (source t b) =
      sigma N t ^ 2 * (K d a b * line d (w (N:=N) t) (w t)) := by
  have e (z : ZMod N × ZMod N) :
      lift d (line d) (source t a z) (source t b z) =
      (w t z.1 ^ 2 * w t z.2 ^ 2) * (K d a b * line d (w (N:=N) t) (w t)) := by
    unfold lift
    rw [sum_eq_single_of_mem a (mem_univ _)]
    · rw [sum_eq_single_of_mem b (mem_univ _)]
      · simp only [source,↓reduceIte,line,lift,mul_sum]
        apply sum_congr rfl
        intro i _
        apply sum_congr rfl
        intro j _
        ring
      intro x _ hx
      simp [line,lift,source,hx]
    intro x _ hx
    simp [line,lift,source,hx]
  rw [cov]
  simp_rw [e]
  rw [← sum_mul,Fintype.sum_prod_type]
  simp only [← mul_sum,← sum_mul,sigma,sq]

def read (N d t : ℕ) [NeZero N] :=
  -cov d (source t (0:ZMod N)) (source t (t:ZMod N))

theorem read_eq (ht : 0 < t) (fit : t < N) :
    read N d t = sigma N t ^ 2 * (tail d (t:ZMod N) * line d (w (N:=N) t) (w t)) := by
  have h : (0:ZMod N) ≠ (t:ZMod N) := by
    intro e
    have a := congrArg ZMod.val e
    rw [ZMod.val_zero,ZMod.val_natCast,Nat.mod_eq_of_lt fit] at a
    omega
  rw [read,filtered_cov,K,if_neg h,sub_zero,zero_sub,neg_mul,mul_neg,neg_neg]

#print axioms unit_source
#print axioms filtered_cov
#print axioms read_eq
end ObliqueWilson.Time.Shear.Comparison
