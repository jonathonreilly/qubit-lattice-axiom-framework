import Std
namespace Rectangle

class GroupData (G : Type) extends Mul G, One G where
  inv : G → G
  assoc : ∀ x y z : G, x*y*z = x*(y*z)
  inv_mul : ∀ x y : G, inv x * (x*y) = y
  mul_inv : ∀ x y : G, x * (inv x*y) = y
  reverse : ∀ x y : G, inv (x*y) = inv y * inv x
  twice : ∀ x : G, inv (inv x) = x
  mul_inv_self : ∀ x : G, x * inv x = 1
  inv_mul_self : ∀ x : G, inv x * x = 1
  one_mul : ∀ x : G, 1*x = x
  mul_one : ∀ x : G, x*1 = x
open GroupData

variable {G : Type} [GroupData G]

def F (x y z : G) := x * inv y * z
def S (x y z : G) := inv z * x * inv y * z
def T (x z : G) := inv z * x
def conj (x a : G) := x * a * inv x

macro "words" : tactic =>
  `(tactic| simp [F, S, T, conj, reverse, twice, assoc, inv_mul,
                  mul_inv, mul_inv_self, inv_mul_self, one_mul, mul_one])

theorem single (x y z a : G) :
    inv (F x y z) * F (x*a) y z = conj (inv z * y) a := by words
#print axioms single
theorem doubleStep (x y z a : G) :
    inv (F x (F x y z) z) * F (x*a) (F (x*a) y z) z =
      conj (S x y z) a * conj (T x z) (inv a) := by words
#print axioms doubleStep
theorem change (x y z r : G) :
    S x y (z*r) = conj (inv r) (S x y z) ∧ T x (z*r) = inv r * T x z := by words
#print axioms change
theorem frame (x a r : G) :
    conj (inv r * x) a = inv r * conj x a * r := by words
#print axioms frame
theorem separable (l r s : G) :
    inv (l*r) * (l*s) = inv r * s := by words
#print axioms separable
end Rectangle
