namespace R2456.Corner
set_option maxRecDepth 20000
set_option maxHeartbeats 4000000

def tri (i : Nat) := i == 0 || i == 2 || i == 4
def nextTo (avoid : Bool) (i j : Nat) : Bool :=
  i / 2 != j / 2 && !(avoid && tri i && tri j)

def paths (avoid : Bool) (i mask hit : Nat) : Nat → Nat
  | 0 => if hit == 0 && nextTo avoid i 0 then 1 else 0
  | n+1 => (List.range 8).foldl (fun s j =>
    if !(mask.testBit j) && nextTo avoid i j && (!tri j || hit != 0)
    then s + paths avoid j (mask ||| (1 <<< j)) (if tri j then hit-1 else hit) n
    else s) 0
def raw (n k : Nat) : Nat := paths true 0 1 (k-1) (n-1)
def row (n : Nat) : List Nat := [1,2,3].map (fun k => raw n k * 3 / (2*k))
def verify (n : Nat) (xs : List Nat) := [1,2,3].all (fun k =>
    raw n k * 3 == 2*k*xs[k-1]!)
theorem trios : verify 3 [15,0,0] = true ∧ verify 4 [42,9,0] = true ∧
    verify 5 [78,57,0] = true := by decide +kernel
#print axioms trios
theorem hexes : verify 6 [72,168,13] = true := by decide +kernel
#print axioms hexes
theorem sevens : verify 7 [0,210,78] = true := by decide +kernel
#print axioms sevens
theorem eights : verify 8 [0,0,150] = true := by decide +kernel
#print axioms eights
end R2456.Corner
