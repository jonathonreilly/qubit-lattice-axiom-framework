import Init

set_option autoImplicit false
set_option maxRecDepth 8192
set_option maxHeartbeats 1000000

namespace TreeThreshold

-- Lean 4.36.0, Init, ordinary kernel reduction. The four statements below
-- test rational polynomial coefficients at two specified couplings. They
-- check the upper and lower cavity and spine inequalities of the note.
-- The tree enumeration, summation of the positive tails, and passage to
-- the spectral radius are written arguments. No lattice sum is evaluated.

private def scale : Nat := 10^16
private def zDen : Nat := 200000000

private def fact (n : Nat) : Nat :=
  Nat.rec 1 (fun (i acc : Nat) => (i + 1) * acc) n

private def addPoly : List Nat → List Nat → List Nat
  | [], q => q
  | p, [] => p
  | a :: xs, b :: ys => (a + b) :: addPoly xs ys

private def mulPoly : List Nat → List Nat → List Nat
  | [], _ => []
  | a :: xs, q =>
    addPoly (q.map (fun (b : Nat) => a * b)) (0 :: mulPoly xs q)

private def fourth (p : List Nat) : List Nat :=
  let p2 := mulPoly p p
  mulPoly p2 p2

private def coeff : List Nat → Nat → Nat
  | [], _ => 0
  | a :: _, 0 => a
  | _ :: xs, n + 1 => coeff xs n

-- The coefficient convolution has degree at most 25 and k starts at most
-- five. Thus every consecutive product in the denominator divides 32!.
private def momentNum : List Nat → Nat → Nat
  | [], _ => 0
  | a :: xs, k =>
    a * (fact 32 / ((k + 1) * (k + 2))) + momentNum xs (k + 1)

-- In the upper polynomial the term of degree five also bounds all later
-- terms on the unit interval. The geometric ratios are z^2/30 and z^2/36.
private def tailRatio (upper : Bool) (b k divisor : Nat) : Nat × Nat :=
  if upper && (k == 5) then
    let top := divisor * zDen^2
    (top, top - b^2)
  else (1, 1)

private def checkCavity (upper : Bool) (b : Nat) (p : List Nat) : Bool :=
  let p5 := mulPoly (fourth p) p
  let common := fact 32 * scale^5
  (coeff p 0 == scale) && decide (8 * p.sum ≤ 9 * scale) &&
    [1, 2, 3, 4, 5].all (fun (k : Nat) =>
      let r := tailRatio upper b k 30
      let lhs := scale * b^(2*k) * momentNum p5 (k-1) * r.1
      let rhs := coeff p k * zDen^(2*k) * fact k * fact (k-1) * common * r.2
      if upper then decide (lhs ≤ rhs) else decide (rhs ≤ lhs))

private def checkSpine (upper : Bool) (b : Nat) (p h : List Nat) : Bool :=
  let weight := mulPoly (fourth p) h
  let common := fact 32 * scale^5
  (coeff h 0 == scale) &&
    [0, 1, 2, 3, 4, 5].all (fun (k : Nat) =>
      let r := tailRatio upper b k 36
      let lhs := scale * 5 * b^(2*k+1) * momentNum weight k * r.1
      let rhs := coeff h k * zDen^(2*k+1) * (fact k)^2 * common * r.2
      if upper then decide (lhs < rhs) else decide (rhs < lhs))

private def pUpper : List Nat :=
  [10000000000000000, 720976205561647, 16253805323917,
   178850777001, 1166985435, 5064187]
private def hUpper : List Nat :=
  [10000000000000000, 448914252141934, 7390612172978,
   64189170428, 346294561, 1280805]
private def pLower : List Nat :=
  [10000000000000000, 720976228652481, 16253806329746,
   178850793266, 1166985570, 5042658]
private def hLower : List Nat :=
  [10000000000000000, 448914265476533, 7390612606623,
   64189175835, 346294400, 1276068]

-- At beta = 71417877 / 10^8 the polynomial is a supersolution and
-- every coefficient of the upper spine image is strictly below the test.
theorem passingCavity : checkCavity true 71417877 pUpper = true := by decide
theorem passingSpine : checkSpine true 71417877 pUpper hUpper = true := by decide

-- At beta = 71417878 / 10^8 the polynomial is a subsolution and
-- every coefficient of the lower spine image is strictly above the test.
theorem failingCavity : checkCavity false 71417878 pLower = true := by decide
theorem failingSpine : checkSpine false 71417878 pLower hLower = true := by decide

#print axioms passingCavity
#print axioms passingSpine
#print axioms failingCavity
#print axioms failingSpine

end TreeThreshold
