import Std
namespace S2520
-- Integral two-forms before division by sqrt 2, in source order.
def wedge (i j a b : Fin 4) : Int :=
  (if i = a ∧ j = b then 1 else 0) - (if i = b ∧ j = a then 1 else 0)
def H (s : Bool) (i : Fin 3) (a b : Fin 4) : Int :=
  wedge 0 i.succ a b + (if s then 1 else -1) * wedge (i+1).succ (i+2).succ a b

def row (s : Bool) (i j : Fin 3) (a b : Fin 4) : Int :=
  H s i a 0 * H s j b 0 + H s i a 1 * H s j b 1 +
  H s i a 2 * H s j b 2 + H s i a 3 * H s j b 3
set_option maxHeartbeats 1700000 in
theorem sameChirality : ∀ s i j a b,
    row s i j a b + row s i j b a = if i=j ∧ a=b then 2 else 0 := by
  decide +kernel
#print axioms sameChirality
def component (s : Bool) (a b c d : Fin 4) : Int :=
  H s 0 a b * H s 0 c d + H s 1 a b * H s 1 c d + H s 2 a b * H s 2 c d
def alt (a b c d : Fin 4) :=
  component true a b c d - component false a b c d
set_option maxHeartbeats 1700000 in
theorem decomposition : ∀ a b c d,
    component true a b c d + component false a b c d = 2 * wedge a b c d ∧
    alt a b c d = -alt a c b d := by
  decide +kernel
#print axioms decomposition
-- If a trivalent bulk is present, f=(# lines from bulk to T),
-- l and r count lines to U and U'. No same-mark contractions and no U-U'.
theorem cubicStar (f l r a b : Nat) (hf : f+l+r=3) (ht : f+a+b=3)
    (hl : l+a=2) (hr : r+b=2) (pl : l<2) (pr : r<2) :
    f=1 ∧ l=1 ∧ r=1 ∧ a=1 ∧ b=1 := by omega
#print axioms cubicStar
-- Scalar IR induction in dimensions. No assumption on a gap.
theorem powers (i j d u v : Int) (h : u+v=d) :
    -i-j+(d+i+j-1)=d-1 ∧
    -i-j+(u+i-1)+(v+j-1)=d-2 ∧
    4-i-j+(u+i-4)+(v+j-1)=d-1 := by omega
#print axioms powers
end S2520
