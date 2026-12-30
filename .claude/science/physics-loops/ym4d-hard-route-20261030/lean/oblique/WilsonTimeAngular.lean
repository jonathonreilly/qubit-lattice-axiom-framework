import WilsonTimeDichotomy

/-!
A three-term angular projection. Polynomial weights on displacement
space remove the other two shell columns before integrating.
-/
noncomputable section
open Finset
namespace ObliqueWilson.Time.Angular

abbrev X := Fin 4 → ℝ
abbrev Triple := Fin 3 → ℝ

def perm (i : Fin 3) : Equiv.Perm (Fin 4) :=
  ![Equiv.refl _, Equiv.swap 0 2, Equiv.swap 1 3] i

def S (x : X) := ∑ i, x i ^ 2
def u (x : X) (i : Fin 3) := x (perm i 0)^2 - x (perm i 1)^2
def w (x : X) (i : Fin 3) := x (perm i 0)^2 + x (perm i 1)^2
def p (x : X) (i : Fin 3) := (u x i)^2
def d (x : X) (i : Fin 3) := S x * (S x - w x i)

def cross (f g : Triple) : Triple :=
  ![f 1 * g 2 - f 2 * g 1, f 2 * g 0 - f 0 * g 2, f 0 * g 1 - f 1 * g 0]

def c (x : X) := cross (p x) (d x)
def D (x : X) := ∑ i, c x i
def coeff (x : X) (i : Fin 3) := -D x * c x i

theorem cancel (f g : Triple) (A B V : ℝ) :
    ∑ i, cross f g i * (f i*A + g i*B - V) = -(∑ i, cross f g i)*V := by
  simp [Fin.sum_univ_three,cross]
  ring

def F (s : FaceRay.Shell) (x : X) (i : Fin 3) :=
  s.pair (u x i / S x) (w x i / S x)

theorem table (s : FaceRay.Shell) (x : X) (h : 0 < S x) (i : Fin 3) :
    F s x i = p x i*((s.P+s.V)/S x^2) + d x i*((s.Z+s.V)/S x^2) - s.V := by
  rw [F,FaceRay.Shell.pair,p,d]
  field_simp
  ring

theorem project (s : FaceRay.Shell) (x : X) (h : 0 < S x) :
    ∑ i, coeff x i * F s x i = D x^2 * s.V := by
  simp_rw [coeff,table s x h,mul_assoc (-D x),← mul_sum]
  rw [D,c,cancel]
  ring

def center : X := ![0,1/2,1/2,0]

theorem key : S center = 1/2 ∧ D center ≠ 0 := by
  have a : S center = 1/2 := by
    rw [S,Fin.sum_univ_four]
    change (0:ℝ)^2+(1/2)^2+(1/2)^2+0^2 = _
    norm_num
  have x : u center = ![0^2-(1/2)^2,(1/2)^2-(1/2)^2,0^2-0^2] := by
    funext i
    fin_cases i <;> rfl
  have y : w center = ![0^2+(1/2)^2,(1/2)^2+(1/2)^2,0^2+0^2] := by
    funext i
    fin_cases i <;> rfl
  refine ⟨a,?_⟩
  rw [D,Fin.sum_univ_three]
  simp only [c,cross,Matrix.cons_val_zero,Matrix.cons_val_one,p,d,x,y,a]
  have third (r s t : ℝ) : ![r,s,t] 2 = t := rfl
  norm_num [third]

#print axioms cancel
#print axioms table
#print axioms project
#print axioms key
end ObliqueWilson.Time.Angular
