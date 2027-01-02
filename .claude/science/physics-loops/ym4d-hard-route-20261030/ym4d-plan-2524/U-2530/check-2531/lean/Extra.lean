/- Check 2531, file 3 (own encoding; plain `decide` and `omega` only).
   Part 1: the reflection example of INPUT section 12.
   Part 2: exponent bookkeeping of INPUT sections 5, 6 and 8 to 10.
   These are finite facts.  They decide nothing about kernels, limits or integrals. -/
namespace X2531

/-- A curvature component `F_{ab}` is a pair of axes; a mark is a product of them. -/
abbrev Mark := List (Nat × Nat)

def mark1 : Mark := [(0,1),(0,1)]          -- F01 . F01, at the origin
def mark2 : Mark := [(0,1),(0,2),(0,3)]    -- F01 . [F02, F03], at e_0
def mark3 : Mark := [(0,1),(1,2),(2,0)]    -- F01 . [F12, F20]
def axes : List Nat := [0,1,2,3]

/-- Number of index slots of the mark that equal the axis `k`. -/
def occ (k : Nat) (m : Mark) : Nat :=
  (m.map fun p => (if p.1 = k then 1 else 0) + (if p.2 = k then 1 else 0)).foldl (· + ·) 0

/-- The reflection of the axis `k` multiplies the product by `(-1)^(occ k m)`. -/
def flips (k : Nat) (m : Mark) : Bool := occ k m % 2 == 1

/-- `k` fixes both positions `0`, `e_0` (`k ≠ 0`) and both outer gauge
    components `A_mu`, `A_nu` (`k ≠ mu`, `k ≠ nu`). -/
def admissible (k mu nu : Nat) : Bool := k != 0 && k != mu && k != nu

/-- For every pair of outer axes there is an admissible reflection that keeps
    `mark1` and reverses `mark2`. -/
theorem reflection_test :
    (axes.all fun mu => axes.all fun nu =>
      axes.any fun k => admissible k mu nu && !flips k mark1 && flips k mark2) = true := by
  decide
#print axioms reflection_test

/-- With `mark3` in place of `mark2` no reflection of a spatial axis reverses anything. -/
theorem reflection_blind :
    (axes.all fun k => k == 0 || (!flips k mark1 && !flips k mark3)) = true := by
  decide
#print axioms reflection_blind

theorem occurrences :
    (occ 1 mark1, occ 2 mark1, occ 3 mark1) = (2, 0, 0) ∧
    (occ 1 mark2, occ 2 mark2, occ 3 mark2) = (1, 1, 1) ∧
    (occ 1 mark3, occ 2 mark3, occ 3 mark3) = (2, 2, 0) := by
  decide
#print axioms occurrences

/-- Grades 2 and 3, heights 4 and 6 (no derivatives), odd total grade. -/
theorem grades :
    mark1.length = 2 ∧ mark2.length = 3 ∧ (mark1.length + mark2.length) % 2 = 1 ∧
    2 * mark1.length = 4 ∧ 2 * mark2.length = 6 := by
  decide
#print axioms grades

/-- The control `(1/2) A_mu A_mu`: two assignments of the two legs, times one half. -/
theorem control_value : (2 : Nat) / 2 = 1 := by decide
#print axioms control_value

/-! Part 2.  `d`, `a`, `b`: dimensions of words; `i`, `j`: dimensions of the two
    ends of a line; `H`, `h`: horizon; `w`: weight; `e`: total height. -/

/-- The force on the empty word: a close of a rank-two entry of exponent `d - 4`. -/
theorem empty_force (i j : Int) : (0 + i + j - 4) + (4 - i - j) - 4 = -4 := by omega
#print axioms empty_force

/-- The shift rule behind (20): `rho^(d-e) * rho^(-(d-H-1)) = rho^(H+1-e)`;
    in `t = -log rho` the powers `rho^(w-e)`, `rho^(H+1-e)` are `exp((e-w)t)`, `exp((e-H-1)t)`. -/
theorem shift_powers (d e H w : Int) :
    (d - e) - (d - H - 1) = H + 1 - e ∧ -(w - e) = e - w ∧ -(H + 1 - e) = e - H - 1 := by
  omega
#print axioms shift_powers

/-- With saving `h + 1`: close and bridge of the force, and the gap to the
    `Q` term of a weight-`w` part, `w ≤ h`. -/
theorem horizon_force (d a b i j h w : Int) (hij : i + j = 3) (hab : a + b = d) (hw : w ≤ h) :
    (d + i + j - h - 1) + (4 - i - j) - 4 = d - h - 1 ∧
    (a + i - 4) + (b + j - h - 1) + (4 - i - j) = d - h - 1 ∧
    (d + 3 - h - 1) - 4 = d - h - 2 ∧
    (a + i - 4) + (b + j - h - 1) = d - h - 2 ∧
    (d - h - 1) - 1 = d - h - 2 ∧
    d - h - 2 < d - w - 1 := by
  omega
#print axioms horizon_force

/-- Taylor coefficients of order `k ≤ h - d` converge; higher ones need no limit. -/
theorem taylor_h (d h k : Int) :
    (k ≤ h - d → d - h - 1 + k ≤ -1) ∧ (h - d < k → 0 ≤ d - h - 1 + k) := by
  omega
#print axioms taylor_h

/-- A `Q` substitution of a slot of dimension `a` by one of dimension `a'`
    costs `a + 1 - a'` momentum powers and keeps the weight form. -/
theorem q_cost (a a' d w : Int) : (d + a - w) - (a + 1 - a') = (d + a') - w - 1 := by omega
#print axioms q_cost

/-- Rank bound through a bridge with a bulk kernel of order `i`. -/
theorem rank_bridge (r n i : Nat) (h : i ≤ n) :
    (r + 2 * (n - i)) + (2 + 2 * i) - 2 = r + 2 * n := by
  omega
#print axioms rank_bridge

/-- Long range of the lemma of INPUT section 6: exponents on nonempty and empty words. -/
theorem long_range (w d : Int) (hw : 1 ≤ w) (hd : 1 ≤ d) :
    d - w ≤ d - 1 ∧ 0 ≤ d - 1 ∧ (0 + 3 - 1) - 4 = (-2 : Int) := by
  omega
#print axioms long_range

/-- Long range, empty word: a `J` close of an entry of exponent `d' - 1`, `d' = i + j`. -/
theorem empty_long (i j : Int) : (0 + i + j - 1) + (4 - i - j) - 4 = -1 := by omega
#print axioms empty_long

end X2531
