namespace R2456.BinaryLayer
set_option maxHeartbeats 0
set_option maxRecDepth 100000
def B : Nat := 2^24
def ne (s i j : Nat) := ((s >>> i) ^^^ (s >>> j)) % 2
def row (s i j k : Nat) := ne s i j + ne s i k + ne s j k
def h (t s : Nat) :=
  let a := row s 0 1 2 + row s 3 4 5 + row s 6 7 8
  let b := row s 0 3 6 + row s 1 4 7 + row s 2 5 8
  (if t=0 then a else 9-a) + (if t=2 then 9-b else b)
def ids := (List.range 512).toArray
def weigh (t : Nat) := ids.map fun i => B^(h t i)
def step (old : Array Nat) (i : Nat) :=
  ids.map (fun s => old[s]!+B^2*old[s ^^^ (1 <<< i)]!)
def pack (t : Nat) :=
  let v := weigh t
  let u := (List.range 9).foldl step v
  let a := v.foldl (·+·) 0
  B^9*a*a + ids.foldl (fun z s => z + v[s]!*u[s]!) 0
def test (q r a b : Nat) :=
  ((List.range 55).foldl (fun s j => s+q/B^j%B * r^j * 1000^(54-j)) 0)*b <
    2*a*1000^54
instance (q r a b : Nat) : Decidable (test q r a b) := by unfold test; infer_instance
theorem bin : 9+36≤54 ∧ 2*18+2*9=54 ∧ 2*512^2<B ∧ 9*2=18 := by decide +kernel
#print axioms bin
theorem f0 : test (pack 0) 430 11474 10000 ∧ test (pack 0) 415 1115 1000 := by decide +kernel
#print axioms f0
theorem f1 : test (pack 1) 430 396 10000 ∧ test (pack 1) 415 29 1000 := by decide +kernel
#print axioms f1
theorem f2 : test (pack 2) 430 62 10000 ∧ test (pack 2) 415 37 10000 := by decide +kernel
#print axioms f2
end R2456.BinaryLayer
