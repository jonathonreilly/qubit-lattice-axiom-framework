namespace R2456.Corner
set_option maxRecDepth 20000
set_option maxHeartbeats 4000000
def path (i mask : Nat) : Nat → Nat
  | 0 => if i / 2 == 0 then 0 else 1
  | n+1 => (List.range 8).foldl (fun s j =>
    if !(mask.testBit j) && i / 2 != j / 2
    then s + path j (mask ||| (1 <<< j)) n
    else s) 0
def single (n : Nat) := path 2 5 (n-2)
theorem singles : [3,4,5,6,7,8].map single =
  [4,17,60,160,280,248] := by decide +kernel
#print axioms singles
def u : Rat := 15/77
def m : Rat := 27/25
def z := m*u
def comb (a b c : Rat) : Rat := a+2*b+4*c/3
def cs : Array Rat := #[comb 15 0 0, comb 42 9 0, comb 78 57 0,
    comb 72 168 13, comb 0 210 78, comb 0 0 150]
def edge : Array Rat := #[4,17,60,160,280,248]
def sum (f : Nat → Rat) := (List.range 6).foldl (fun s i => s + f i) (0:Rat)
theorem bounds : (4/5:Rat)/(4+(4/5:Rat)^2/6) = u ∧
    2*sum (fun i => edge[i]! * z^(2+i)) > m ∧
    1+4*sum (fun i => cs[i]! * z^(3+i)) > 2*m^3 ∧
    4*sum (fun i => i * cs[i]! * z^(3+i)) < 3 := by decide +kernel
#print axioms bounds
theorem moments : (1:Rat)+1=2 ∧ (1:Rat)+1/3=4/3 ∧ (2:Nat)^3=8 ∧
    (4:Nat)*2=8 := by decide +kernel
#print axioms moments
end R2456.Corner
