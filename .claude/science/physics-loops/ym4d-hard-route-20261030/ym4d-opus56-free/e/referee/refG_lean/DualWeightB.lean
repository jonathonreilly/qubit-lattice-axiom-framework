namespace R2456.DualWeightB
set_option maxHeartbeats 0
set_option maxRecDepth 30000
def reps : List (Nat × Nat) := [(0, 2), (64, 18), (72, 18), (73, 6), (136, 36), (137, 36), (192, 18), (200, 72), (201, 36), (209, 36), (216, 18), (273, 12), (280, 36), (281, 72), (283, 18), (344, 36), (448, 6), (456, 36)]
def p0 : List Nat := [2,0,0,54,0,162,594,648,3402,6516,17496,44226,106488,277668,713124,1786536,3898206,7761096,13183056,19828962,23901480,23851530,18244602,11577168,5813046,2347380,703080,151206,0,0,0]
def p1 : List Nat := [0,0,0,6,0,108,342,1728,4482,17802,48384,137862,380744,992520,2448738,5676984,10738548,17310564,22385592,24560442,21018528,14653548,7910946,3702888,1476666,535842,163080,41562,8424,1296,102]
def choose (s i j k : Nat) :=
    ((s >>> i)%2) + 2*((s >>> j)%2) + 4*((s >>> k)%2)
def sort3 (a b c : Nat) :=
    let lo := min (min a b) c
    let hi := max (max a b) c
    lo+8*(a+b+c-lo-hi)+64*hi
def col (s i j k : Nat) :=
    let a := choose s i j k
    let b := choose (s >>> 3) i j k
    let c := choose (s >>> 6) i j k
    min (sort3 a b c) (sort3 (7-a) (7-b) (7-c))
def canon (s : Nat) := min
    (min (min (col s 0 1 2) (col s 0 2 1)) (col s 1 0 2))
    (min (min (col s 1 2 0) (col s 2 0 1)) (col s 2 1 0))
def hist := (List.range 512).foldl (fun r s => r+(1 <<< (10*canon s))) 0
theorem classes : hist=reps.foldl (fun r p => r+(p.2 <<< (10*p.1))) 0 ∧
    reps.length=18 ∧ (reps.map Prod.snd).sum=512 ∧ 512<2^10 := by decide +kernel
#print axioms classes
def bits : Nat := 30*31
def ne (s i j : Nat) := ((s >>> i) ^^^ (s >>> j)) % 2
def row (s i j k : Nat) := ne s i j + ne s i k + ne s j k
def h (t s : Nat) :=
  let a := row s 0 1 2 + row s 3 4 5 + row s 6 7 8
  let b := row s 0 3 6 + row s 1 4 7 + row s 2 5 8
  ((if t=0 then a else 9-a)+b)/2
def mask (i : Nat) := ((1 <<< (bits*512))-1) / ((1 <<< (bits*2^i))+1)
def update (v s i : Nat) :=
    let x := bits*2^i
    let m := mask i
    let l := v &&& m
    let r := (v >>> x) &&& m
    let common := (l+r) <<< 30
    if (s >>> i)%2=1 then common+((r+(l <<< 30)) <<< x) else
       (l+(r <<< 30))+(common <<< x)
def layer (t : Nat) :=
  (List.range 512).foldl (fun v s => (v <<< bits) + (1 <<< (30*h t s))) 0
def entry (t v s : Nat) :=
    let z := (List.range 9).foldl (fun x i => update x s i) v
    let w := ((z*v) >>> (bits*511)) &&& ((1 <<< bits)-1)
    w <<< (30*h t s)
def eval (t : Nat) :=
    let v := layer t
    reps.foldl (fun a p => a+p.2 * entry t v p.1) 0
def pack (a : List Nat) : Nat := a.foldr (fun x y => x+(y <<< 30)) 0
def digits (l : List Nat) : Bool := l.all (fun x => x < 2^30)
theorem packing : 2^9=512 ∧ 2^27<2^30 ∧ 512^2<2^30 ∧
    3*((9+6)/2)+9<31 ∧ 511+1=512 ∧
    p0.length=31 ∧ p1.length=31 ∧ digits p0=true ∧ digits p1=true := by decide +kernel
#print axioms packing
theorem zero : eval 0 = pack p0 := by decide +kernel
#print axioms zero
theorem one : eval 1 = pack p1 := by decide +kernel
#print axioms one
def co (n d : Nat) : Int :=
    let b : Int := 81-2*(d:Int)
    let pair := (List.range (n-1)).foldl (fun v i =>
        let k := Int.ofNat i + 1
        (v.2,(b*v.2-(82-k)*v.1)/(k+1))) ((1:Int),b)
    pair.2
def count (n : Nat) :=
    ((p0.zip p1).zipIdx).foldl (fun r x =>
      r+x.1.1*co n (2*x.2)+3*x.1.2*co n (2*x.2+3)) (0:Int)
theorem short : count 4 = 81*2^29 ∧ count 6=702*2^29 ∧
    count 8=10449*2^29 ∧ count 10=138510*2^29 ∧
    count 12=1804734*2^29 := by decide +kernel
#print axioms short
end R2456.DualWeightB
