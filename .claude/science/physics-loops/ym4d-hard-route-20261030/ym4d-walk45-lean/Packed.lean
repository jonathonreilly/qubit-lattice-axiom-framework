import Init

namespace Walk45
set_option autoImplicit false

-- Coordinates of a reversed arc and of its two complementary links, relative
-- to the translating cell of the tail. Cell displacements are signed.
structure Rule where
  rev : Nat
  jump : Int
  l₁ : Nat
  s₁ : Int
  l₂ : Nat
  s₂ : Int
  deriving Inhabited, DecidableEq, BEq

def mask (bits : Nat) : Nat := (1 <<< bits) - 1

def rot (word width distance : Nat) : Nat :=
  ((word &&& mask (width-distance)) <<< distance) + (word >>> (width-distance))

def imod (z : Int) (q : Nat) : Nat := (z % Int.ofNat q).toNat

end Walk45
