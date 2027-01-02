namespace R2456.HarmonicSweep
set_option maxRecDepth 300000
set_option maxHeartbeats 0
def B : Nat := 2^256
def D : Nat := 500^18*6^9
def trit (h i : Nat) := h / 3^i % 3
def piece (i : Nat) := if i=0 then 500 else if i=1 then 147*B else 16*B^2
def bag (h : Nat) := piece (trit h 0) * piece (trit h 1) * piece (trit h 2)
def price (i j k l : Nat) :=
  let a := i+j
  let b := k+l
  -- Input i,j and output k,l are counts of odds and evens.
  if (i+k)%2=1 ∨ (a+b)=1 then 0 else
  if a=0 then (if b=4 then (if k>0 then 12 else 18) else 6)
  else if a=1 then
    if b=3 then (if (j>0 ∧ k>0) then 4 else 6)
    else (if i=1 then 3 else 2)
  else if b=1 then (if k=1 then 3 else 2)
  else 6
def one (val x : Nat) := if val=x then 1 else 0
def choices (t i x y p q val : Nat) :=
  let a := one val x
  let b := one val y
  let c := one val p
  let d := one val q
  let m := (if t=0 then 0 else if t=1 then a else a+b)
  let n := (if i=0 then 0 else if i=1 then c else c+d)
  (m+n,a+b+c+d)
def vertex (t i x y p q : Nat) :=
  let a := choices t i x y p q 1
  let b := choices t i x y p q 2
  price a.1 b.1 (a.2-a.1) (b.2-b.1)
def look (t i u v a b : Nat) :=
  vertex t i (trit u i) (trit v i) a b
def row (t u v : Nat) :=
  let w := if t=0 then bag u*bag v else if t=1 then bag v else 1
  let h := (List.range 27).foldl (fun c k =>
    let a := trit k 0
    let b := trit k 1
    let d := trit k 2
    c+look t 0 u v a b * look t 1 u v a d * look t 2 u v b d * bag k) 0
  w * h
def sweep : Nat :=
  let P := (List.range 2187).toArray.map (fun k => row (k/729) (k/27%27) (k%27))
  (List.range 19683).foldl (fun s k =>
    let u := k/729
    let v := k/27%27
    let w := k%27
    let a := P[27*u+v]!
    if a=0 then s else
    s+a * P[729+27*u+w]! * P[1458+27*v+w]!) 0
def report (s : Nat) :=
  s%B^3 = D ∧
  (List.range 30).foldl (fun z k => z+s/B^(7+k)%B) 0 * 10000 < 61*D ∧
  (List.range 15).foldl (fun z k => z+s/B^(8+2*k)%B) 0 * 10000 < 21*D ∧
  (List.range 15).foldl (fun z k => z+s/B^(7+2*k)%B) 0 * 10000 < 41*D ∧
  (List.range 37).foldl (fun z k => z+s/B^k%B) 0 * 1000 < 1132*D
instance (s : Nat) : Decidable (report s) := by unfold report; infer_instance
theorem safe : 3^18 * 18^9 * 500^18 < B ∧ 27^2*3=2187 ∧ 27^3=19683 ∧
    8+2*14=36 ∧ 7+2*14=35 ∧ 7+29=36 := by decide +kernel
#print axioms safe
theorem sums : report sweep := by decide +kernel
#print axioms sums
end R2456.HarmonicSweep
