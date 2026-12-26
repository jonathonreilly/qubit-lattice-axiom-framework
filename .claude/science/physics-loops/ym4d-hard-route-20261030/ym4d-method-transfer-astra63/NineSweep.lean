namespace R2456.NineSweep
set_option maxRecDepth 100000
set_option maxHeartbeats 0
def B : Nat := 2^80
def bit (h i : Nat) := h / 2^i % 2
def pop (h : Nat) := bit h 0 + bit h 1 + bit h 2
def price (a b : Nat) :=
  if a+b=1 then 0 else
  if a=0 ∧ b=4 then 9 else
  if (a=1 ∧ (b=1 ∨ b=2)) ∨ (a=2 ∧ b=1) ∨ (a=3 ∧ b=1) then 1 else 3
def charges (t u v i : Nat) : Nat × Nat :=
  let a := bit u i
  let b := bit v i
  if t=0 then (0,a+b) else
  if t=1 then (a,b) else (a+b,0)
def vertex (t u v h i : Nat) :=
  let z := charges t u v i
  let p := bit h 0
  let q := bit h 1
  let r := bit h 2
  if i=0 then price z.1 (z.2+p+q)
  else if i=1 then price (z.1+p) (z.2+r)
  else price (z.1+q+r) z.2
def bag (m n : Nat) := B^n * 3^(m-n)
def row (t u v : Nat) :=
  let w := if t=0 then bag 6 (pop u + pop v) else
           if t=1 then bag 3 (pop v) else 1
  w * ((List.range 8).map (fun h => (bag 3 (pop h)) *
      vertex t u v h 0 * vertex t u v h 1 * vertex t u v h 2)).sum
def sweep : Nat :=
  let A := (List.range 192).toArray.map (fun k => row (k/64) (k/8%8) (k%8))
  (List.range 512).foldl (fun s k =>
      let u := k/64
      let v := k/8%8
      let w := k%8
      s+A[8*u+v]! * A[64+8*u+w]! * A[128+8*v+w]!) 0
def report (s : Nat) :=
  s%B^3 = 3^27 ∧ s/B^3%B*27=2*3^27 ∧ s/B^4%B*81=3^27 ∧
  (List.range 13).foldl (fun z k => z+s/B^(6+k)%B) 0 * 1000 < 34*3^27 ∧
  (List.range 19).foldl (fun z k => z+s/B^k%B) 0 * 1000 < 1141*3^27
instance (s : Nat) : Decidable (report s) := by unfold report; infer_instance
theorem sums : report sweep := by decide +kernel
#print axioms sums
theorem safe : 2^18 * 3^(9+9+18) < B ∧ 8^2*3=192 ∧ 8^3=512 := by decide +kernel
#print axioms safe
end R2456.NineSweep
