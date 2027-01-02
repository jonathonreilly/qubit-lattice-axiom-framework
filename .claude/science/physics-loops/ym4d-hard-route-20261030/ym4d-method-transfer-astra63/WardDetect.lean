namespace R2456.WardDetect
set_option maxHeartbeats 0
set_option maxRecDepth 50000
def X (i : Nat) : Int := 2^(48*i)
def ff (u : Nat) : Nat → Int
 | 0 => 1
 | k+1 => ff u k * Int.ofNat (u-k)
def foldI (f : Nat → Int) : Nat → Int
 | 0 => f 0
 | k+1 => foldI f k+f (k+1)
def bin (n k : Nat) : Int := ff n k / ff k k
def con (a i b j u : Nat) : Int :=
 if i > a || j > b then 0 else
 foldI (fun k => (-1)^k*bin u k*ff (a-i) (u-k)*ff i k*ff (b-j) k*ff j (u-k)) u
def delta (a b : Nat) : Int := if a == b then 1 else 0
def entry (a b i j n x y d f p q ind : Nat) : Int :=
 let h := 2+2*a
 let l := 4-2*a
 let r := 2*b
 let s := 2-2*b
 let e := d*b
 let g := d*(1-b)
 let c := h+r-2*e
 let m := l+s-2*g
 X ind * foldI (fun t =>
    let u := t+a*i
    let v := 2-t+(1-a)*i
    let w := u+b*j
    let z := v+(1-b)*j
    let A := (-1)^t * bin 2 t * con h u r (b*j) e * con l v s ((1-b)*j) g
    A * foldI (fun k =>
      let U := k+f
      let V := 1-k+1-f
      let B : Int := if n == 0 && k == 1 then -1 else 1
      B * con c (w-e) (1+2*f) U p * con m (z-g) (3-2*f) V q *
        delta (x+p+e) (w+U) * delta (y+q+g) (z+V)
    ) 1
 ) 2
def allowed (a b c : Nat) : Bool :=
   decide (c ≤ a+b ∧ a ≤ b+c ∧ b ≤ a+c ∧ (a+b+c)%2 = 0)
def mult (a b : Nat) : Int := foldI (fun d =>
   let c := 2+2*a + 2*b - 2*d*b
   let m := 4-2*a + 2*(1-b) - 2*d*(1-b)
   foldI (fun f => if allowed c (1+2*f) 5 && allowed m (3-2*f) 1 then 1 else 0) 1) 2
theorem sizes : [mult 0 0,mult 0 1,mult 1 0,mult 1 1] = [1,1,4,5] := by decide +kernel
#print axioms sizes
def cg (i j k : Nat) : Bool := allowed (2*i) (2*j) (2*k)
def mysum (xs : List Nat) (f : Nat → Int) := (xs.map f).sum
def tripleCount (s : Bool) (a b c : List Nat) : Int :=
   mysum a fun i => mysum b fun j => mysum c fun k =>
    if cg i j k && (!s || i < j || (i == j && k%2 == (if c == [2,3] then 1 else 0))) then 1 else 0
def four (c : List Nat) : List Int :=
 let a := [0,2]
 let v := [1,3]
 let l := [0,1,2]
 let sym := tripleCount true
 let gen := tripleCount false
 let mix := gen a l c + gen a a c + gen v a c
 [2*sym a a c + gen a a c + sym l l c + gen a l c + gen v l c,
   if c == [2,3] then mix else 2*mix]
theorem ranks : [four [1],four [3], four [0,1,2],four [1,2,3],four [2,3]] =
 [[10,14],[8,12],[41,40],[37,44],[26,15]] := by decide +kernel
#print axioms ranks

def U00r0 : Int := (8)*X 0
theorem U00c0 : entry 0 0 0 0 0 1 0 2 1 0 1 0 = U00r0 := by decide +kernel
#print axioms U00c0
theorem U00i0 : (1)*U00r0 = 8 * X 0 := by decide +kernel
#print axioms U00i0
def U01r0 : Int := (-24)*X 0
theorem U01c0 : entry 0 1 0 0 0 0 1 0 0 0 3 0 = U01r0 := by decide +kernel
#print axioms U01c0
theorem U01i0 : (-1)*U01r0 = 24 * X 0 := by decide +kernel
#print axioms U01i0
def U10r0 : Int := (-24)*X 0 + (16)*X 1 + (-16)*X 2 + (16)*X 3
theorem U10c0 : entry 1 0 0 0 0 0 1 0 0 0 3 0 + entry 1 0 0 0 0 0 1 1 0 0 2 1 + entry 1 0 0 0 0 0 1 1 1 1 1 2 + entry 1 0 0 0 0 0 1 2 1 1 0 3 = U10r0 := by decide +kernel
#print axioms U10c0
def U10r1 : Int := (48)*X 0 + (0)*X 1 + (-24)*X 2 + (-32)*X 3
theorem U10c1 : entry 1 0 0 0 0 1 0 0 0 0 3 0 + entry 1 0 0 0 0 1 0 1 0 0 2 1 + entry 1 0 0 0 0 1 0 1 1 1 1 2 + entry 1 0 0 0 0 1 0 2 1 1 0 3 = U10r1 := by decide +kernel
#print axioms U10c1
def U10r2 : Int := (96)*X 0 + (32)*X 1 + (40)*X 2 + (32)*X 3
theorem U10c2 : entry 1 0 0 0 3 1 0 0 0 0 3 0 + entry 1 0 0 0 3 1 0 1 0 0 2 1 + entry 1 0 0 0 3 1 0 1 1 1 1 2 + entry 1 0 0 0 3 1 0 2 1 1 0 3 = U10r2 := by decide +kernel
#print axioms U10c2
def U10r3 : Int := (12)*X 0 + (8)*X 1 + (-32)*X 2 + (4)*X 3
theorem U10c3 : entry 1 0 0 1 0 1 1 0 0 0 3 0 + entry 1 0 0 1 0 1 1 1 0 0 2 1 + entry 1 0 0 1 0 1 1 1 1 1 1 2 + entry 1 0 0 1 0 1 1 2 1 1 0 3 = U10r3 := by decide +kernel
#print axioms U10c3
theorem U10i0 : (-26)*U10r0 + (-3)*U10r1 + (7)*U10r2 + (24)*U10r3 = 1440 * X 0 := by decide +kernel
#print axioms U10i0
theorem U10i1 : (74)*U10r0 + (37)*U10r1 + (7)*U10r2 + (-56)*U10r3 = 960 * X 1 := by decide +kernel
#print axioms U10i1
theorem U10i2 : (2)*U10r0 + (1)*U10r1 + (1)*U10r2 + (-8)*U10r3 = 240 * X 2 := by decide +kernel
#print axioms U10i2
theorem U10i3 : (-8)*U10r0 + (-9)*U10r1 + (1)*U10r2 + (12)*U10r3 = 240 * X 3 := by decide +kernel
#print axioms U10i3
def U11r0 : Int := (-32)*X 0 + (160)*X 1 + (-16)*X 2 + (16)*X 3 + (0)*X 4
theorem U11c0 : entry 1 1 0 0 0 0 1 0 0 1 2 0 + entry 1 1 0 0 0 0 1 0 1 2 1 1 + entry 1 1 0 0 0 0 1 1 0 0 2 2 + entry 1 1 0 0 0 0 1 1 1 1 1 3 + entry 1 1 0 0 0 0 1 2 1 0 1 4 = U11r0 := by decide +kernel
#print axioms U11c0
def U11r1 : Int := (-48)*X 0 + (-96)*X 1 + (0)*X 2 + (24)*X 3 + (8)*X 4
theorem U11c1 : entry 1 1 0 0 0 1 0 0 0 1 2 0 + entry 1 1 0 0 0 1 0 0 1 2 1 1 + entry 1 1 0 0 0 1 0 1 0 0 2 2 + entry 1 1 0 0 0 1 0 1 1 1 1 3 + entry 1 1 0 0 0 1 0 2 1 0 1 4 = U11r1 := by decide +kernel
#print axioms U11c1
def U11r2 : Int := (16)*X 0 + (-80)*X 1 + (-16)*X 2 + (16)*X 3 + (0)*X 4
theorem U11c2 : entry 1 1 0 0 3 0 1 0 0 1 2 0 + entry 1 1 0 0 3 0 1 0 1 2 1 1 + entry 1 1 0 0 3 0 1 1 0 0 2 2 + entry 1 1 0 0 3 0 1 1 1 1 1 3 + entry 1 1 0 0 3 0 1 2 1 0 1 4 = U11r2 := by decide +kernel
#print axioms U11c2
def U11r3 : Int := (32)*X 0 + (-16)*X 1 + (-32)*X 2 + (-40)*X 3 + (8)*X 4
theorem U11c3 : entry 1 1 0 0 3 1 0 0 0 1 2 0 + entry 1 1 0 0 3 1 0 0 1 2 1 1 + entry 1 1 0 0 3 1 0 1 0 0 2 2 + entry 1 1 0 0 3 1 0 1 1 1 1 3 + entry 1 1 0 0 3 1 0 2 1 0 1 4 = U11r3 := by decide +kernel
#print axioms U11c3
def U11r4 : Int := (-36)*X 0 + (96)*X 1 + (0)*X 2 + (60)*X 3 + (12)*X 4
theorem U11c4 : entry 1 1 0 1 0 1 1 0 0 1 2 0 + entry 1 1 0 1 0 1 1 0 1 2 1 1 + entry 1 1 0 1 0 1 1 1 0 0 2 2 + entry 1 1 0 1 0 1 1 1 1 1 1 3 + entry 1 1 0 1 0 1 1 2 1 0 1 4 = U11r4 := by decide +kernel
#print axioms U11c4
theorem U11i0 : (-5)*U11r0 + (-7)*U11r1 + (3)*U11r2 + (1)*U11r3 + (4)*U11r4 = 432 * X 0 := by decide +kernel
#print axioms U11i0
theorem U11i1 : (4)*U11r0 + (-7)*U11r1 + (-6)*U11r2 + (1)*U11r3 + (4)*U11r4 = 2160 * X 1 := by decide +kernel
#print axioms U11i1
theorem U11i2 : (-19)*U11r0 + (-5)*U11r1 + (-21)*U11r2 + (-7)*U11r3 + (8)*U11r4 = 864 * X 2 := by decide +kernel
#print axioms U11i2
theorem U11i3 : (-1)*U11r0 + (-5)*U11r1 + (15)*U11r2 + (-7)*U11r3 + (8)*U11r4 = 864 * X 3 := by decide +kernel
#print axioms U11i3
theorem U11i4 : (-7)*U11r0 + (1)*U11r1 + (-7)*U11r2 + (7)*U11r3 + (8)*U11r4 = 160 * X 4 := by decide +kernel
#print axioms U11i4

end R2456.WardDetect
