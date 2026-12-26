import Std

/- Cumulative coordinates for a simultaneous rotation on any chosen
   subword. The cancellation hypothesis is right inverse cancellation
   in a group. The order of the factors matters. -/
namespace Prefix

structure Law (G : Type) where
  op : G → G → G
  inv : G → G
  one : G
  assoc : ∀ x y z, op (op x y) z = op x (op y z)
  one_mul : ∀ x, op one x = x
  cancel : ∀ x y, op x (op (inv x) y) = y

variable {G : Type} (g : Law G)

def readWord : G → List G → G
  | a, [] => a
  | a, x :: xs => readWord (g.op a x) xs

def moveWord (r : G) : G → List G → List G
  | _, [] => []
  | a, x :: xs =>
      g.op (g.inv a) (g.op r (g.op a x)) :: moveWord r (g.op a x) xs

def times (r : G) : Nat → G
  | 0 => g.one
  | n+1 => g.op r (times r n)

theorem leftFactor (r a : G) (xs : List G) :
    readWord g (g.op r a) xs = g.op r (readWord g a xs) := by
  induction xs generalizing a with
  | nil => rfl
  | cons x xs ih => rw [readWord, readWord, g.assoc, ih]
#print axioms leftFactor

theorem distributed (r a : G) (xs : List G) :
    readWord g a (moveWord g r a xs) =
      g.op (times g r xs.length) (readWord g a xs) := by
  induction xs generalizing a with
  | nil => rw [moveWord, readWord, List.length_nil, times, g.one_mul]
  | cons x xs ih =>
    rw [moveWord, readWord, g.cancel, leftFactor, ih, List.length_cons, times,
        g.assoc, readWord]
#print axioms distributed

-- Exact transport of any fixed subword, even with an arbitrary suffix.
theorem distributed_suffix (r a : G) (xs ys : List G) :
    readWord g (readWord g a (moveWord g r a xs)) ys =
      g.op (times g r xs.length) (readWord g (readWord g a xs) ys) := by
  rw [distributed, leftFactor]
#print axioms distributed_suffix
end Prefix
