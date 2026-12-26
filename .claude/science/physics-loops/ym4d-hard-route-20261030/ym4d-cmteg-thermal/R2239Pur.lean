/-! Row 2239. Exact arithmetic behind Fact PUR (seed 457/625 gives s <= 4/21).
Polynomials over Int are coefficient lists, lowest degree first. -/

def padd : List Int → List Int → List Int
  | [], q => q
  | p, [] => p
  | a :: p, b :: q => (a + b) :: padd p q

def pscale (c : Int) (p : List Int) : List Int := p.map (fun a => c * a)

def pmul : List Int → List Int → List Int
  | [], _ => []
  | a :: p, q => padd (pscale a q) (0 :: pmul p q)

-- 625 (1 + s^2) - 457 (1 + s)^2 = 2 (21 s - 4) (4 s - 21)
theorem pur_factor :
    padd (pscale 625 [1, 0, 1]) (pscale (-457) (pmul [1, 1] [1, 1])) =
      pscale 2 (pmul [-4, 21] [-21, 4]) := by decide

-- the value of (1 + s^2)/(1 + s)^2 at s = 4/21 is (21^2 + 4^2)/(21 + 4)^2 = 457/625
theorem pur_value : 21^2 + 4^2 = 457 ∧ (21 + 4)^2 = 625 := by decide

-- branch s > 1: 625 (1 + s) >= 457 (1 + s)^2 forces 1 + s <= 625/457 < 2
theorem pur_large : 625 < 457 * 2 := by decide

-- derivative sign of (1 + s^2)/(1 + s)^2: numerator 2 s (1+s)^2 - 2 (1+s)(1+s^2) = 2 (1+s)(s - 1)
-- (the left list carries a zero cubic coefficient)
theorem pur_deriv :
    padd (pscale 2 (pmul [0, 1] (pmul [1, 1] [1, 1]))) (pscale (-2) (pmul [1, 1] [1, 0, 1])) =
      [-2, 0, 2, 0] ∧ pscale 2 (pmul [1, 1] [-1, 1]) = [-2, 0, 2] := by decide

#print axioms pur_factor
#print axioms pur_value
#print axioms pur_large
#print axioms pur_deriv
