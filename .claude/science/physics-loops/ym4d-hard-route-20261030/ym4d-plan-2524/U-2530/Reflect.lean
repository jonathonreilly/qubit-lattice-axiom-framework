import Std

/- An independent order-three test at 0,e₀. Flip one transverse axis. -/
namespace Reflect
inductive Axis | t | x | y | z deriving DecidableEq
open Axis

def sig (a b : Axis) : Int := if a = b then -1 else 1
def curl (a b c : Axis) := sig a b * sig a c
def quad (a : Axis) := curl a t x * curl a t x
def tri (a : Axis) := curl a t x * curl a t y * curl a t z
def factor (a i j : Axis) := quad a * tri a * sig a i * sig a j

def missed (i j : Axis) : Axis :=
  if i ≠ x ∧ j ≠ x then x else if i ≠ y ∧ j ≠ y then y else z

theorem test (i j : Axis) :
    missed i j ≠ t ∧ sig (missed i j) t = 1 ∧ factor (missed i j) i j = -1 := by
  cases i <;> cases j <;> decide +kernel
#print axioms test

-- Same grade but a different triple. This argument alone cannot handle it.
def cycle (a : Axis) := curl a t x * curl a x y * curl a y t
theorem insensitive (a i : Axis) : quad a * cycle a * sig a i * sig a i = 1 := by
  cases a <;> cases i <;> decide +kernel
#print axioms insensitive

theorem odd_grade : (2+3)%2 = 1 ∧ (2+3+3)%2 = 0 ∧
    (2+2)+(2+2+2) = 10 := by decide
#print axioms odd_grade
end Reflect

