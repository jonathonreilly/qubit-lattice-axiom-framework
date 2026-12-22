import Heat
import HeatCounts
import Endpoint

namespace WalkRepair2186.Ordinary
open E85Price

set_option maxRecDepth 100000
set_option maxHeartbeats 0

def sumNat (lo hi : Nat) (f : Nat → Nat) :=
  (List.range (hi-lo)).foldl (fun acc k => acc+f (lo+k)) 0

def wrap (j : Nat) := sumNat 0 4 (fun axis => Heat.values[axis]![j]!)
def folded (j : Nat) := Heat.values[4]![j]!
def vertex (j : Nat) := folded j + wrap j

def liftCyclic (j : Nat) :=
  let recent := folded j - discarded 0 j
  if j ≤ 28 then
    let earlier := E85.pathsO[2*j]! - discarded 0 j
    if j ≤ 11 then min recent (min earlier (Walk45.ordinary j)) else min recent earlier
  else recent

def prefixCap (d : Nat) := 6*5^(d-1) + vertex d +
  4*sumNat 1 d (fun k => 5^(k-1)*vertex (d-k))

-- Split the collision according to whether the two endpoint lifts agree.
def collision (r : Nat) :=
  let equal := 6*5^r + 16*sumNat 2 r (fun j => (r-j)*5^(r-j-1)*liftCyclic j)
  let n := r-1
  let unequal := 30*(wrap n + 4*sumNat 1 n (fun k => 5^(k-1)*wrap (n-k)))
  equal + unequal

def coefficient (j : Nat) : Rat :=
  let direct : Rat := liftCyclic j + 6*wrap j
  if j ≤ 28 then min direct (finite 0 j)
  else if 55 ≤ j then min direct (collision j) else direct

def ordinaryMass (v middle : Rat) := 2*(
  sumI 2 60 (fun i => coefficient i * v^(2*i)) + collision 60 * v^120 * middle)

theorem shortAgreement : (List.range 6).all (fun j =>
    folded j == E85.pathsO[2*j]! && wrap j == 0) = true := by decide +kernel
#print axioms shortAgreement

end WalkRepair2186.Ordinary
