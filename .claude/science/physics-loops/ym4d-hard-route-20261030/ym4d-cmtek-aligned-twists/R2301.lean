/-! Row 2301. Exact finite parts of the hand proofs in
.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtek-aligned-twists.md.
Three-bit vectors use the least significant bit for the exchanged spatial axis.
Only core Lean, structural evaluation and plain decide are used. -/

namespace R2301

private def bits : List Nat := [0, 1, 2, 3, 4, 5, 6, 7]
private def pairs : List (Nat × Nat) :=
  bits.flatMap (fun e => bits.map (fun m => (e, m)))

private def bit (x i : Nat) : Nat := (x / 2^i) % 2
private def dot (a b : Nat) : Nat :=
  (bit a 0 * bit b 0 + bit a 1 * bit b 1 + bit a 2 * bit b 2) % 2

private def x16 (p : Nat × Nat) : Bool := bit p.1 0 == 0 && bit p.2 0 == 0
private def diag (p : Nat × Nat) : Bool := p.1 == p.2
private def wt (m : Nat) : Nat := bit m 0 + bit m 1 + bit m 2

theorem crossed_counts :
    (pairs.filter x16).length = 16 ∧
    (pairs.filter (fun p => x16 p && diag p)).length = 4 ∧
    (pairs.filter (fun p => !x16 p && diag p)).length = 4 ∧
    (pairs.filter (fun p => x16 p && p.1 != 0 && p.2 != 0 && !diag p)).length = 6 ∧
    ([1,2,3].map (fun w => (bits.filter (fun m => wt m == w)).length)) = [3,3,1] ∧
    (pairs.filter (fun p => p.2 != 0 && dot p.1 p.2 == 0)).length = 28 ∧
    (pairs.filter (fun p => dot p.1 p.2 == 1)).length = 28 := by decide
#print axioms crossed_counts

private def transverse : List Nat := [0, 1, 2, 3]
private def swap (p : Nat) : Nat := bit p 1 + 2 * bit p 0

/- In a fixed normal slice, a raw transverse basis vector crosses by
   swapping each bit pair. The sum over the free transverse character is
   four for equal labels and zero (two signs of each kind) otherwise. -/
theorem crossed_fourier_kernel :
    transverse.all (fun p => swap (swap p) == p) = true ∧
    transverse.all (fun s => transverse.all (fun u =>
      dot s (swap u) == dot (swap s) u)) = true ∧
    transverse.all (fun s => transverse.all (fun u =>
      (transverse.filter (fun q => dot q (swap s) == dot q (swap u))).length ==
        (if s = u then 4 else 2))) = true := by decide
#print axioms crossed_fourier_kernel

/- On k.m=1 the slope in F(k,m) is -2. Count its two Fourier signs
   in natural numbers after moving the negative summands across equality. -/
theorem pfaffian_direction :
    pairs.all (fun p =>
      let chi := p.1
      let m := p.2
      let odd := bits.filter (fun k => dot k m == 1)
      (odd.filter (fun k => dot k chi == 1)).length + (if chi = 0 then 4 else 0) ==
      (odd.filter (fun k => dot k chi == 0)).length + (if chi = m then 4 else 0)) = true := by
  decide
#print axioms pfaffian_direction

/- One plus four times the crossed functional in (1).
   The four prices 3, -1, 4, 0 are encoded by 4, 0, 5, 1. -/
private def shiftedPrice (p : Nat × Nat) : Nat :=
  1 + (if diag p then 4 else 0) - (if x16 p then 1 else 0)

theorem crossed_price :
    (pairs.filter (fun p => shiftedPrice p == 4)).length = 4 ∧
    (pairs.filter (fun p => shiftedPrice p == 0)).length = 12 ∧
    (pairs.filter (fun p => shiftedPrice p == 5)).length = 4 ∧
    (pairs.filter (fun p => shiftedPrice p == 1)).length = 44 := by decide
#print axioms crossed_price

theorem wilson_seam_budget :
    7688 - 5041 = 2647 ∧ 4 * 50000 = 200000 ∧
    (7688+1) * 5041 * (3*50000^2 + 3*50000 + 1) < 2647 * 50000^3 := by decide
#print axioms wilson_seam_budget

/- (even numerator, odd numerator), with common denominator q^M
   for M independent sheets of odd/even single-sheet weight 1/q. -/
private def parityNumerators (q : Nat) : Nat → Nat × Nat
  | 0 => (1, 0)
  | M + 1 =>
    let (even, odd) := parityNumerators q M
    (q * even + odd, q * odd + even)

theorem sheet_parities :
    ([0,1,2,3,4].map (fun w =>
      ((List.range 16).filter (fun x => wt x + bit x 3 == w)).length)) = [1,4,6,4,1] ∧
    ([0,1,2].map (fun w =>
      ((List.range 4).filter (fun x => wt x == w)).length)) = [1,2,1] := by decide
#print axioms sheet_parities

private def coarseSides : List (Nat × Nat × Nat) :=
  [(1,1,1), (2,1,1), (2,2,1), (2,2,2)]

/- Exact neutral premise at the upper endpoint z=1/220.
   For smaller positive z the even polynomials have nonnegative coefficients. -/
private def neutralData (s : Nat × Nat × Nat) : Nat × Nat :=
  let (a,b,c) := s
  let e₁ := (parityNumerators (220^a) (b*c)).1
  let e₂ := (parityNumerators (220^b) (a*c)).1
  let e₃ := (parityNumerators (220^c) (a*b)).1
  let den := 220^(3*a*b*c)
  (e₁*e₂*e₃, den)

theorem four_neutral_traces :
    coarseSides.all (fun s =>
      let (num, den) := neutralData s
      den ≤ num && 7688*(num-den) < den) = true := by decide
#print axioms four_neutral_traces

theorem compatible_grid_margins :
    220 ≤ 225 ∧ 49 ≤ 220^2 ∧ 28 ≤ 220^2 ∧
    25*7688 < 4*220^2 ∧ 31 ≤ 220^4 ∧
    8*15^2 > 7*16^2 ∧ 21*5041 > 2*225^2 ∧
    48*5042 < 220^8 := by decide
#print axioms compatible_grid_margins

/- At the lower endpoint z=1/225, the exact one-bit term is
   (odd4 * even4^2)/(q^12) times ((q^2-1)/(q^2+1))^2, q=225^2. -/
theorem three_twisted_traces :
    let q := 225^2
    let (even, odd) := parityNumerators q 4
    3 * 5041 * odd * even^2 * (q^2 - 1)^2 > q^12 * (q^2 + 1)^2 := by
  decide
#print axioms three_twisted_traces

theorem photon_margin : 3^4 < 7688 := by decide
#print axioms photon_margin

end R2301
