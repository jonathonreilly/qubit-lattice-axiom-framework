namespace R2456.BinaryBits
set_option maxHeartbeats 0
set_option maxRecDepth 100000
def bits : Nat := 600
def ne (s i j : Nat) := ((s >>> i) ^^^ (s >>> j)) % 2
def row (s i j k : Nat) := ne s i j + ne s i k + ne s j k
def h (t s : Nat) :=
  let a := row s 0 1 2 + row s 3 4 5 + row s 6 7 8
  let b := row s 0 3 6 + row s 1 4 7 + row s 2 5 8
  (if t=0 then a else 9-a) + (if t=2 then 9-b else b)
def mask (i : Nat) := ((1 <<< (bits*512))-1) / ((1 <<< (bits*2^i))+1)
def swapPairs (v i : Nat) :=
  let m := mask i
  ((v &&& m) <<< (bits*2^i)) + ((v >>> (bits*2^i)) &&& m)
def layer (t r : Nat) :=
  (List.range 512).foldl (fun v s =>
    let k := h t s
    (v <<< bits) + r^k * 1000^(18-k)) 0
def paired (t r : Nat) :=
  let v := layer t r
  let m := (1 <<< bits) - 1
  let w := (List.range 9).foldl (fun z i => 1000^2*z+r^2*swapPairs z i) v
  let a := v % m
  ((v*w >>> (bits*511)) &&& m) + a^2 * r^9 * 1000^9
theorem safety : 2*512^2 * 1000^54 < (1:Nat) <<< bits ∧
    512 * 1000^18 < ((1:Nat) <<< bits)-1 ∧
    9+36+9=54 ∧ 2*18+2*9=54 ∧ 512=2^9 ∧ 511+1=512 := by decide +kernel
#print axioms safety
theorem f0 : paired 0 415 * 1000 < 2*1115*1000^54 := by decide +kernel
#print axioms f0
theorem f1 : paired 1 415 * 1000 < 2*29*1000^54 := by decide +kernel
#print axioms f1
theorem f2 : paired 2 415 * 10000 < 2*37*1000^54 := by decide +kernel
#print axioms f2
end R2456.BinaryBits
