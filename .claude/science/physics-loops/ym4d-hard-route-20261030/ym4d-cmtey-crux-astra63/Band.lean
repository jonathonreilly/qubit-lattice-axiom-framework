import Std

namespace Band

-- x = a/b.  Replace the tail after n denominators by zero.
def frac (a b j : Nat) : Nat → Nat × Nat
  | 0 => (0, 1)
  | n+1 =>
    let z := frac a b (j+1) n
    (a * z.2, 2 * (j+1) * b * z.2 + a * z.1)

def below (a b n p q : Nat) : Prop :=
  (frac a b 1 n).1 * q < (frac a b 1 n).2 * p

instance (a b n p q : Nat) : Decidable (below a b n p q) :=
  inferInstanceAs (Decidable (_ < _ : Prop))

theorem visit :
    (24^2 - 2*24 - 1) * (160 - 30 + 3) > 24^2 * 120 := by decide
#print axioms visit

theorem cutoff : 816009490 * 20 < 19 * 10^9 := by decide
#print axioms cutoff

theorem r19 : below 19 20 5 2292 10000 := by decide
#print axioms r19

theorem u19 : below 114 20 11 753 1000 := by decide
#print axioms u19

theorem rate19 :
    750 ≤ 753 ∧ (5*2292)^2 * 753 * 200^2 < 10000^2 * 1000 * 199^2 := by decide
#print axioms rate19

theorem tree : below 411 500 3 1 5 := by decide
#print axioms tree

theorem failsOne :
    3 * (5 * (frac 1 1 1 2).1)^2 > 4 * (frac 1 1 1 2).2^2 := by decide
#print axioms failsOne

end Band
