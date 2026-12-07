import Std

namespace R2327

inductive Axis | one | i | j | k
open Axis

-- A signed quaternion basis unit. True in the first coordinate means minus.
abbrev BasisQ := Bool × Axis

def sameAxis : Axis → Axis → Bool
  | one, one | i, i | j, j | k, k => true
  | _, _ => false

def basisMul : Axis → Axis → BasisQ
  | one, b => (false,b)
  | a, one => (false,a)
  | i, i | j, j | k, k => (true,one)
  | i, j => (false,k)
  | j, i => (true,k)
  | j, k => (false,i)
  | k, j => (true,i)
  | k, i => (false,j)
  | i, k => (true,j)

def qm (a b : BasisQ) : BasisQ :=
  let p := basisMul a.2 b.2
  ((a.1 != b.1) != p.1, p.2)

def qc (a : BasisQ) : BasisQ :=
  if sameAxis a.2 one then a else (!a.1, a.2)

-- Encode the three possible scalar values -1, 0, 1 by 0, 1, 2.
def realQ (a : BasisQ) : Nat :=
  if sameAxis a.2 one then (if a.1 then 0 else 2) else 1

def dotQ (a b : BasisQ) : Nat :=
  if sameAxis a.2 b.2 then (if a.1 == b.1 then 2 else 0) else 1

def basis : List BasisQ :=
  [one,i,j,k].map fun axis => (false,axis)

theorem transportedTrace :
    basis.all (fun hx => basis.all (fun hy => basis.all (fun x => basis.all (fun c =>
      realQ (qm (qm (qm hx c) (qc hy)) (qc x)) ==
      dotQ (qm (qm (qc hx) x) hy) c)))) = true := by decide
#print axioms transportedTrace

-- The two gradient marks are in units of the Ising bond coupling.
def spin (bits t sheet : Nat) : Int :=
  if (bits / 2^(4*sheet + t%4))%2 = 0 then -1 else 1

def bond (bits t sheet equalWeight : Nat) (cross : Bool) : Nat :=
  let arrival := if cross then 1-sheet else sheet
  if spin bits t sheet = spin bits (t+1) arrival then equalWeight else 1

def layer (bits t equalWeight : Nat) (cross : Bool) : Nat :=
  bond bits t 0 equalWeight cross * bond bits t 1 equalWeight cross

def partition (first second : Bool) : Nat :=
  ((List.range 256).map fun bits =>
    layer bits 0 9 first * layer bits 1 9 false *
    layer bits 2 9 second * layer bits 3 9 false).sum

set_option maxRecDepth 8192 in
set_option maxHeartbeats 8000000 in
theorem spinCorners :
    [partition false false, partition true false,
     partition false true, partition true true] =
    [(10^4+8^4)^2, 10^8+8^8, 10^8+8^8, (10^4+8^4)^2] := by decide
#print axioms spinCorners

-- At each half-tilted seam the product of the straight and crossed
-- square roots has exact integer weights because the equal-spin weight is 9.
def tiltedWeight (bits : Nat) : Nat :=
  layer bits 0 3 false * layer bits 0 3 true *
    layer bits 1 9 false * layer bits 2 3 false * layer bits 2 3 true *
    layer bits 3 9 false

-- Add 2 to the incident score and 4 to the opposite score. Constants
-- disappear under (1-P_e) or against an update of conditional mean zero.
def incident (bits : Nat) : Nat :=
  (if spin bits 0 0 ≠ spin bits 1 0 then 2 else 0) +
  (if spin bits 0 1 = spin bits 1 0 then 2 else 0)

def opposite (bits : Nat) : Nat :=
  (if spin bits 2 0 ≠ spin bits 3 0 then 2 else 0) +
  (if spin bits 2 0 = spin bits 3 1 then 2 else 0) +
  (if spin bits 2 1 = spin bits 3 0 then 2 else 0) +
  (if spin bits 2 1 ≠ spin bits 3 1 then 2 else 0)

-- Insert a free bit at vertex (time 1, sheet 0). Check the integral of
-- (h - P_e h) times the *opposite* score on every exterior fiber.
def fiberTest (exterior : Nat) : Bool :=
  let low := (exterior/2)*4 + exterior%2
  let high := low+2
  let a := tiltedWeight low
  let b := tiltedWeight high
  let num := a*incident low + b*incident high
  (a+b)*(a*incident low*opposite low + b*incident high*opposite high) ==
    num*(a*opposite low + b*opposite high)

set_option maxRecDepth 8192 in
set_option maxHeartbeats 8000000 in
theorem fractionalUpdate : (List.range 128).all fiberTest = true := by decide
#print axioms fractionalUpdate

-- All four colors on one face, including either periodic-wrap parity.
-- Sheet labels do not enter this color.
def faceColors (i j p : Nat) : List (Nat × Nat) :=
  [(i,p), (j,1-p), (i,1-p), (j,p)]

theorem distinctFaceColors :
    (List.range 4).all (fun i => (List.range 4).all (fun j =>
      (List.range 2).all (fun p => decide (i = j ∨ (faceColors i j p).Nodup)))) =
    true := by decide
#print axioms distinctFaceColors

theorem placementAndBudget :
    ([2*8, 2*4-8, 2*2-4, 2*1-2, -1] : List Int) = [16,0,0,0,-1] ∧
    8+4+2+1 = 15 ∧ 15*100 < 2*1000 ∧
    2*3*(8*1 + 4*2 + 2*4 + 1*8) = 192 ∧
    2*8-1 = 15 := by decide
#print axioms placementAndBudget

theorem controlMargins :
    (3:Nat)^4 + 1 = 82 ∧ 82 < 100 ∧ 99 + 1 = 100 := by decide
#print axioms controlMargins

end R2327
