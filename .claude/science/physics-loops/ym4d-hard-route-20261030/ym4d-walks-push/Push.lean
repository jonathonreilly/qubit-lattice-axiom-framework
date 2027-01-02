import Init

set_option autoImplicit false
set_option maxRecDepth 16000
set_option maxHeartbeats 4000000

namespace YMWalksPush

-- Lean 4.36.0. The four endpoint theorems check the finite four-step
-- histogram on a 24-period graph, including positive overlaps at 6 and 8.
-- A four-step endpoint difference has norm at most eight, so these overlaps
-- have their cover values. The other theorems check only integer arithmetic.
-- The note proves the covering, submultiset, Haar and KP arguments on paper.

abbrev Arc := Nat × Nat
abbrev Counts := List (Nat × Nat)

def shiftSite (site axis amount : Nat) : Nat :=
  let place : Nat := 24 ^ axis
  let digit : Nat := site / place % 24
  site - place * digit + place * ((digit + amount) % 24)

def link (site axis : Nat) : Nat := 4 * site + axis

def neighbours (node : Nat) : List Nat :=
  let site : Nat := node / 4
  let axis : Nat := node % 4
  let digits : Nat := site % 24 + site / 24 % 24
    + site / (24^2) % 24 + site / (24^3)
  let other : Nat := shiftSite site axis 1
  let evenEnd : Nat := if digits % 2 = 0 then site else other
  let oddEnd : Nat := if digits % 2 = 0 then other else site
  let eAxis : Nat := axis ^^^ 1
  let oAxis : Nat := axis ^^^ 2
  let pAxis : Nat := axis ^^^ 3
  [link evenEnd eAxis, link (shiftSite evenEnd eAxis 23) eAxis,
   link oddEnd oAxis, link (shiftSite oddEnd oAxis 23) oAxis,
   link (shiftSite site pAxis 1) axis, link (shiftSite site pAxis 23) axis]

def nextArcs (arc : Arc) : List Arc :=
  ((neighbours arc.2).filter (fun (v : Nat) => v != arc.1)).map
    (fun (v : Nat) => (arc.2, v))

def firstArcs : List Arc := (neighbours 0).map (fun (v : Nat) => (0, v))
def fourArcs : List Arc := ((firstArcs.flatMap nextArcs).flatMap nextArcs).flatMap nextArcs

def addHit (site : Nat) (counts : Counts) : Counts :=
  match counts with
  | [] => [(site, 1)]
  | p :: tail =>
    if p.1 = site then (site, p.2 + 1) :: tail else p :: addHit site tail

def countAt (site : Nat) (counts : Counts) : Nat :=
  match counts with
  | [] => 0
  | p :: tail => if p.1 = site then p.2 else countAt site tail

def axisCounts (axis : Nat) : Counts :=
  fourArcs.foldl (fun (acc : Counts) (arc : Arc) =>
    if arc.2 % 4 = axis then addHit (arc.2 / 4) acc else acc) []

def shifted (n : Nat) (counts : Counts) : Nat :=
  counts.foldl (fun (acc : Nat) (p : Nat × Nat) =>
    acc + p.2 * ((List.range 4).foldl (fun (subtotal dir : Nat) =>
      subtotal + countAt (shiftSite p.1 dir n) counts) 0)) 0

def endpointRow (axis : Nat) : List Nat :=
  let counts : Counts := axisCounts axis
  let total : Nat := counts.foldl (fun (a : Nat) (p : Nat × Nat) => a + p.2) 0
  let norm : Nat := counts.foldl (fun (a : Nat) (p : Nat × Nat) => a + p.2^2) 0
  [total, norm, shifted 6 counts, shifted 8 counts]

theorem axisZero : endpointRow 0 = [174,754,0,1] := by decide
theorem axisOne : endpointRow 1 = [192,992,4,0] := by decide
theorem axisTwo : endpointRow 2 = [192,992,4,0] := by decide
theorem axisThree : endpointRow 3 = [192,1008,0,0] := by decide

theorem shortWordArithmetic :
    (754 : Nat) + 2*992 + 1008 + 2*(4+4+1) = 3764 ∧
    (750 : Nat) + 8*170 + 56*4 + 1430 = 3764 ∧
    (6 : Nat)*5^5 + 16*(3*25*4+2*5*170+1430) = 73630 ∧
    (2 : Nat)*180 + 4*(12*6+2*12) = 744 ∧
    (5 : Nat)^6 + 4*(3*25*24+2*5*4+1000) = 26985 := by decide

-- For x=n/d this denominator is d^8 times the positive integer d^2-25n^2.
def wordDen (n d : Nat) : Nat := d^8 * (d^2 - 25*n^2)
def wordNum (n d : Nat) : Nat :=
  2*((4*n^4*d^4 + 170*n^6*d^2 + 1430*n^8)*(d^2-25*n^2) + 73630*n^10)

-- The old rooted budget and its face discount at beta=601/1000, and
-- the tangent and Bessel comparisons bounding the old scalar test above.
theorem chargedFalsifier :
    wordNum 1 6 * 1154736 = 26713 * wordDen 1 6 ∧
    (26713 : Nat)*1250 < 29*1154736 ∧
    (29*6^4 - 8*(1250-20*29) : Nat)*50625 = 1007*1250*6^4 ∧
    (1007 : Nat)*50 < 50625 ∧
    (601*24455*200 : Nat)*19835772 = 2939491*4000*23727*209 ∧
    (2939491 : Nat)*10000 < 1482*19835772 ∧
    (10000 - 2*201 - 3*29*8 : Nat)*30000 = 4451*60000 ∧
    (1482 : Nat)*30000 < 4451*10000 ∧
    (5^8+24*5^4+1700*5^2+14280 : Nat)*78125 = 92481*5^8 ∧
    (96*5^4+10200*5^2+114240 : Nat)*15625 = 85848*5^7 ∧
    (7*1249*2351 : Nat)*96000 = 16457*40*1200*2498 ∧
    (92481 : Nat)*17 > 20*78125 ∧ (85848 : Nat)*2 < 11*15625 ∧
    (16457 : Nat)*100 > 17*96000 := by decide

-- All four final return bounds use x=9/50 and 1-25x^2=19/100.
def common : Nat := 19*50^12
def monomial (m : Nat) : Nat := 19*9^m*50^(12-m)
def liftedTail : Nat := 100*27000*9^12
def zeroSelected : Nat :=
  48*monomial 6 + 8*monomial 8 + 2000*monomial 10 + 12*liftedTail
def zeroUnselected : Nat :=
  48*monomial 6 + 16*monomial 8 + 24000*monomial 10 + 24*liftedTail
def prescribed : Nat :=
  16*monomial 4 + 680*monomial 6 + 5720*monomial 8
  + 4*73630*monomial 10 + 24*liftedTail

theorem returnPrices :
    1000 * wordNum 9 50 < 51 * wordDen 9 50 ∧
    10000 * zeroSelected < 37 * common ∧
    10000 * zeroUnselected < 65 * common ∧
    16 * prescribed < common := by decide

-- Both block prices, the total exponent 77/2000, and the two strict
-- face-price comparisons at beta=7/10 with a=3/400 and b=1/1000.
theorem physicalPrices :
    (37*(16*898) + 51*10000 : Nat) < 73*(16*898) ∧
    (73 : Nat)*400 < 3*10000 ∧
    (65*(16*898) + 2*51*10000 : Nat)*500 < 7*10000*(16*898) ∧
    (2*(15+2) + 15 + 28 : Nat) = 77 ∧
    (7*197*50 : Nat)*400 < 69*40*189*53 ∧
    (69 : Nat)*50*2000 < 9*(2000-77)*400 := by decide

#print axioms axisZero
#print axioms axisOne
#print axioms axisTwo
#print axioms axisThree
#print axioms shortWordArithmetic
#print axioms chargedFalsifier
#print axioms returnPrices
#print axioms physicalPrices

end YMWalksPush
