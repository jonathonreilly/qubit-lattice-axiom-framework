import Init

set_option autoImplicit false
set_option maxRecDepth 20000
set_option maxHeartbeats 4000000

namespace GapRadial

-- Finite natural polynomial integrals and rational intervals only. Each
-- radial theorem tests one bin of width 1e-8 for a marked-edge ball to
-- sphere partition ratio. The q and surface theorems test bins for the
-- tube factor and for the scaled negative two-face covariance, respectively.
-- The integral identities and the estimates for all omitted terms are
-- proved in the report. No configurations or floating values are inputs.

private def fact (n : Nat) : Nat :=
  Nat.rec 1 (fun (i acc : Nat) => (i+1)*acc) n

private def den : Nat := 20^29 * fact 12 * fact 18

-- For n at most five, r^n p_n(r^2)/den truncates c_n(b*r) at j=12.
-- The argument b of this code is the integer ten times the coupling.
private def polynomial (b n : Nat) : List Nat :=
  (List.range 13).map (fun (j : Nat) =>
    b^(n+2*j) * 20^(29-(n+2*j)) *
      (fact 12 / fact j) * (fact 18 / fact (n+j+1)))

private def add : List Nat → List Nat → List Nat
  | [], q => q
  | p, [] => p
  | x :: xs, y :: ys => (x+y) :: add xs ys

private def mul : List Nat → List Nat → List Nat
  | [], _ => []
  | x :: xs, ys =>
    add (ys.map (fun (y : Nat) => x*y)) (0 :: mul xs ys)

private def power (p : List Nat) (k : Nat) : List Nat :=
  Nat.rec [1] (fun (_i : Nat) (q : List Nat) => mul p q) k

private def total (p : List Nat) : Nat := p.foldl (fun (a b : Nat) => a+b) 0

private def ballNum : List Nat → Nat → Nat
  | [], _ => 0
  | a :: xs, j => (2*a)*(fact 80 / (j+2)) + ballNum xs (j+1)

private def scaledPoly (b k : Nat) (cube : Bool) : List Nat :=
  let p := polynomial b 0
  if cube then
    let cap := (List.range 6).foldl (fun (acc : List Nat) (n : Nat) =>
      let a := polynomial b n
      let weight := (n+1)^2 * (total a)^4
      let terms := (mul a a).map (fun (x : Nat) => weight*x)
      add acc ((List.replicate n 0) ++ terms)) []
    mul (power p (k-2)) cap
  else power p k

private def coefficientError : Rat := (2:Rat) / ((fact 13 * fact 14 : Nat) : Rat)
private def absoluteError : Rat :=
  91*10*2^9*coefficientError + 2^10*2*49 / ((fact 7 : Rat)^6)

theorem tail_sizes :
    absoluteError < (1/10^12 : Rat) ∧
    (List.range 78).all (fun (j : Nat) => decide (fact 80 % (j+2) = 0)) = true := by
  decide +kernel

private def bin (lower upper : Rat) (v : Nat) : Bool :=
  decide ((v : Rat) < 10^8 * lower ∧ 10^8 * upper < ((v+1 : Nat) : Rat))

private def radial (b k v : Nat) (cube : Bool) : Bool :=
  let p := scaledPoly b k cube
  let divisor := den^(if cube then k+4 else k)
  let z : Rat := (total p : Rat)/(divisor : Rat)
  let a : Rat := (ballNum p 0 : Rat)/((divisor * fact 80 : Nat) : Rat)
  decide (p.length ≤ 78 ∧ 0 < z) && bin (a/(z+absoluteError)) ((a+absoluteError)/z) v

private def qbin (b v : Nat) : Bool :=
  let c := fun (n : Nat) => (total (polynomial b n) : Rat)/(den : Rat)
  let h := c 0
  let s := fun (upper : Bool) => (List.range 5).foldl (fun (acc : Rat) (i : Nat) =>
    let n := i+1
    let r := if upper then (c n+coefficientError)/h else c n/(h+coefficientError)
    acc+((n+1 : Nat) : Rat)^2*r^4) 0
  let lo := s false
  let hi := s true+2*49/(fact 7 : Rat)^4
  decide (0 < h) && bin (2*lo/(1+lo)) (2*hi/(1+hi)) v

private def surfaceBin (b v : Nat) : Bool :=
  let c := fun (n : Nat) => (total (polynomial b n) : Rat)/(den : Rat)
  let beta := (b : Rat)/10
  let err := coefficientError
  let lo := 1+beta*(c 2/(c 1+err)-(c 1+err)/c 0)
  let hi := 1+beta*((c 2+err)/c 1-c 1/(c 0+err))
  let tail : Rat := 12/3^92
  let a : Rat := 1/2^91
  let lower := lo^2-tail
  let upper := (hi^2+tail)/(1-a)+a*((hi+tail)/(1-a))^2
  decide (0 < c 0 ∧ 0 < c 1 ∧ 0 < lo ∧ 0 < lower) && bin lower upper v

theorem fan2b05 : radial 5 2 97964432 false = true := by decide +kernel
theorem cube2b05 : radial 5 2 97963973 true = true := by decide +kernel
theorem fan6b05 : radial 5 6 94076552 false = true := by decide +kernel
theorem cube6b05 : radial 5 6 94076120 true = true := by decide +kernel
theorem qb05 : qbin 5 187266 = true := by decide +kernel

theorem fan2b07 : radial 7 2 96096400 false = true := by decide +kernel
theorem cube2b07 : radial 7 2 96093266 true = true := by decide +kernel
theorem fan6b07 : radial 7 6 88952468 false = true := by decide +kernel
theorem cube6b07 : radial 7 6 88949684 true = true := by decide +kernel
theorem qb07 : qbin 7 690483 = true := by decide +kernel

theorem fan2b10 : radial 10 2 92383905 false = true := by decide +kernel
theorem cube2b10 : radial 10 2 92362134 true = true := by decide +kernel
theorem fan6b10 : radial 10 6 79597394 false = true := by decide +kernel
theorem cube6b10 : radial 10 6 79580148 true = true := by decide +kernel
theorem qb10 : qbin 10 2631953 = true := by decide +kernel

theorem fan2b20 : radial 20 2 75854641 false = true := by decide +kernel
theorem cube2b20 : radial 20 2 75378674 true = true := by decide +kernel
theorem fan6b20 : radial 20 6 48869268 false = true := by decide +kernel
theorem cube6b20 : radial 20 6 48646806 true = true := by decide +kernel
theorem qb20 : qbin 20 25124445 = true := by decide +kernel

theorem surface05 : surfaceBin 5 95960142 = true := by decide +kernel
theorem surface07 : surfaceBin 7 92308520 = true := by decide +kernel
theorem surface10 : surfaceBin 10 85213649 = true := by decide +kernel
theorem surface20 : surfaceBin 20 56448759 = true := by decide +kernel

#print axioms tail_sizes
#print axioms fan2b05
#print axioms cube2b05
#print axioms fan6b05
#print axioms cube6b05
#print axioms qb05
#print axioms fan2b07
#print axioms cube2b07
#print axioms fan6b07
#print axioms cube6b07
#print axioms qb07
#print axioms fan2b10
#print axioms cube2b10
#print axioms fan6b10
#print axioms cube6b10
#print axioms qb10
#print axioms fan2b20
#print axioms cube2b20
#print axioms fan6b20
#print axioms cube6b20
#print axioms qb20
#print axioms surface05
#print axioms surface07
#print axioms surface10
#print axioms surface20

end GapRadial
