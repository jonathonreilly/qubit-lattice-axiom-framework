import WilsonSliceScale
import WilsonSliceGap

/-!
Use one partition on each torus, independent of the physical scale.
The smaller width is the integer part of H/4.
-/
noncomputable section
open YangMills.Wilson MeasureTheory
namespace ObliqueWilson.Time.Dyadic
open Fold Wave Response
attribute [local instance] Response.countable Response.prob

variable (c : Cutoff)

def quarter (h : 8 ≤ half c) : Information.Partition (periodN c) where
  A := ⟨3,3+half c/4,le_rfl,by omega,by rw [period_eq]; omega⟩
  B := ⟨3+half c/4,3+half c,by omega,by omega,by rw [period_eq]; omega⟩
  L := ⟨3,3+half c,le_rfl,by omega,by rw [period_eq]; omega⟩
  l := rfl
  r := rfl
  m := rfl
  H := half c
  t := half c/4
  per := period_eq c
  opp := rfl
  first := rfl

def length := c.L ^ c.m
def multiples (k : ℕ) := length c / (8*index k)

variable {k : ℕ} (h : room c (k+1))
include h

theorem space_length : 10 * index k + 5 ≤ length c := by
  have e : index (k+1) = index k * 2 := by
    unfold index
    rw [show k+1+7=k+7+1 by omega,pow_succ]
  unfold room at h
  rw [e] at h
  unfold length
  omega

theorem space_half : 10 * shell c k + 5 ≤ half c := by
  have p : 0 < c.L^c.K := pow_pos (NeZero.pos _) _
  have a := Nat.mul_le_mul_left (c.L^c.K) (space_length c h)
  rw [Nat.mul_add,← Nat.mul_assoc,Nat.mul_comm _ 10,Nat.mul_assoc] at a
  rw [half,pow_add,Nat.mul_comm (c.L^c.m)]
  unfold shell
  unfold length at a
  omega

theorem available : 8 ≤ half c := by
  have := space_half c h
  have := (growing c).monotone (Nat.zero_le k)
  have := start c
  omega

theorem many : 0 < multiples c k ∧ length c ≤ 16 * index k * multiples c k := by
  have := space_length c h
  have p : 0 < 8*index k := by unfold index; positivity
  let q := multiples c k
  have a : 1 ≤ q := (Nat.le_div_iff_mul_le p).mpr (by omega)
  have b := Nat.mul_le_mul_left (8*index k) a
  have u : length c < (q+1)*(8*index k) := (Nat.div_lt_iff_lt_mul p).mp (Nat.lt_succ_self q)
  refine ⟨a,?_⟩
  change length c ≤ 16 * index k * q
  rw [Nat.add_mul,Nat.mul_comm q] at u
  rw [show 16*index k*q = 2*(8*index k*q) by ring]
  omega

theorem fits_quarter : (buffer c h).fits (quarter c (available c h)) (multiples c k) := by
  have a : 8 * (multiples c k * shell c k) ≤ half c := by
    rw [half,pow_add,shell,show 8 * (multiples c k * (c.L^c.K * index k)) =
      (multiples c k * (8*index k)) * c.L^c.K by ring]
    exact Nat.mul_le_mul_right _ (Nat.div_mul_le_self _ _)
  have := space_half c h
  simp only [Shift.Buffer.fits,slide,buffer,quarter,double]
  rw [show 2*shell c k-shell c k=shell c k by omega]
  omega

theorem priced :
    (multiples c k:ℝ) * (slide c h).far ct c.beta ≤
      64 * (quarter c (available c h)).cost ct c.beta :=
  (buffer c h).far_partition ct c.beta _ _ (many c h).1 (fits_quarter c h) (su_bound 2 (by decide))

#print axioms quarter
#print axioms many
#print axioms fits_quarter
#print axioms priced
end ObliqueWilson.Time.Dyadic
