import Mathlib

/-! Exact control on a ring of sixteen signs. The one-step transition
matrix has diagonal 3/4 and off-diagonal 1/4. The observation is the
sign at time i+1. We test half-period 8, retreat 2, two increments. -/

namespace TorusRedraw.Binary

def p (n : ℕ) (x y : ℚ) : ℚ := (1 + x*y*(1/2 : ℚ)^n)/2

def signs (g : ℚ → ℚ) : ℚ := g (-1) + g 1

def forecast (a b : ℕ) (x y : ℚ) : ℚ :=
  signs (fun z => p a x z * z * p b z y) / p (a+b) x y

def moment (H : ℕ) (g : ℚ → ℚ → ℚ) : ℚ :=
  signs (fun x => signs (fun y => p H x y * p (16-H) y x * g x y ^ 2)) /
    signs (fun x => p 16 x x)

def f (i : ℕ) := forecast (i+1) (7-i)
def g (i : ℕ) := forecast (i+3) (7-i)
def N (i : ℕ) := moment 8 (f i)
def loss (i : ℕ) := N i - N (i+1)

-- Independent enumeration of the three wall values at -2, 0 and 8.
def redraw (u v : ℚ → ℚ → ℚ) :=
  signs (fun z => signs (fun x => signs (fun y =>
    p 2 z x * p 8 x y * p 6 y z * (u x y - v z y)^2))) /
    signs (fun z => p 16 z z)

def paid (i : ℕ) := redraw (fun x y => f i x y - f (i+2) x y)
    (fun z y => g i z y - g (i+2) z y)

set_option maxRecDepth 4000
set_option maxHeartbeats 2000000

theorem control :
    loss 0 - 2 * loss 2 + loss 4 < paid 0 + paid 1 ∧
    paid 0 + paid 1 < loss 0 - loss 2 ∧
    loss 0 + loss 1 < redraw (f 0) (g 0) := by
  decide +kernel

#print axioms control
#eval Lean.versionString
end TorusRedraw.Binary
