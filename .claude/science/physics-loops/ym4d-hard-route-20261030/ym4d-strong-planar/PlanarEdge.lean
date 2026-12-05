import Init

/- Closed integer checks for the analytic comparison in FINISH row 1889.
   Q represents a nonnegative fraction. Every denominator used below is
   positive. The subtractions in the displayed tests have ordered operands. -/
namespace PlanarEdge

set_option Elab.async false
set_option maxHeartbeats 0
set_option maxRecDepth 8192

structure Q where
  n : Nat
  d : Nat

instance {n : Nat} : OfNat Q n := ⟨⟨n,1⟩⟩
instance : Add Q := ⟨fun a b => ⟨a.n*b.d + b.n*a.d, a.d*b.d⟩⟩
instance : Sub Q := ⟨fun a b => ⟨a.n*b.d - b.n*a.d, a.d*b.d⟩⟩
instance : Mul Q := ⟨fun a b => ⟨a.n*b.n, a.d*b.d⟩⟩
instance : Div Q := ⟨fun a b => ⟨a.n*b.d, a.d*b.n⟩⟩

def q (n d : Nat) : Q := ⟨n,d⟩
def sq (a : Q) : Q := a*a
def le (a b : Q) : Bool := 0 < a.d && 0 < b.d && a.n*b.d ≤ b.n*a.d
def lt (a b : Q) : Bool := 0 < a.d && 0 < b.d && a.n*b.d < b.n*a.d
def hi (a b : Q) : Q := if le a b then b else a
def lo (a b : Q) : Q := if le a b then a else b

def eta := q 7 90
def bMax := q 64 125
def ordinary := q 59 5000
def smallField := q 11 2500
def previousPrice := q 29090793258785186118200000000000000000000
                          (4*57935406997525775571031979165207758882207)

def price (n D err : Q) : Q :=
  (1 + eta*(n*D + err)) / (1 - n*D/4 - err)

def refined (b : Q) (m : Nat) (raw : Q) : Q :=
  if le (q 1279 2500) b && le b (q 53 100) && 2 ≤ m && m ≤ 4 then
    if le (q 519 1000) b && le b (q 21 40) then
      lo raw (q ([9975,10011,10047][m-2]?.getD 20000) 10000)
    else
      let high := if le b (q 513 1000) then [1001,1006,1010] else [1003,1008,1012]
      lo raw (q (high[m-2]?.getD 2000) 1000)
  else raw

def refinementCase (narrow : Bool) (n : Nat) : Bool :=
  let b := if narrow then q 513 1000 else q 53 100
  let D := if narrow then q 119 10000 else q 132 10000
  let ds := if narrow then q 45 10000 else q 48 10000
  let err := if narrow then q 1 1200 else q 1 1000
  let s0 := if narrow then q 509 1000 else q 1 2
  let k := if narrow then q 7 5 else q 142 100
  let tight := narrow && n==1
  let T := q (if tight then 15 else if narrow then 39 else 43) 1000
  let cy := q (if tight then 166 else if narrow then 171 else 173) 1000
  let cr := q (if tight then 246 else if narrow then 252 else 256) 1000
  let gamma := q (if tight then 330 else 332) 1000
  let nn := q n 1
  let target := refined b (n+1) 2
  let c0 := 1+gamma*nn*D-sq s0/26
  let lin := cy*b/3
  let penalty := gamma*sq b/96+cr*b*(1+b)/24
  let raw := price nn D 0*price 1 ds (nn*err)
  le (25*sq (sq b)) (D*(96+192*sq b)) &&
  le (sq b*sq (b+q 3 4)) (96*ds) && le (sq b*D) (4*err*(1-3*D)) &&
  le (b+q 3 4+b/4) k && lt (24+q 3 2*(1+sq b)) 26 &&
  le (q 3 4+b*(b+q 3 4)/4+b*3*D/(1-3*D)) 1 &&
  le (nn*D+sq b/96) T && le (eta+q 1 4) (gamma*(1-T/4)) &&
  le (2+q 3 5*sq k) (sq cy*96*(1+sq k/8)*sq (1-T)) &&
  le (q 1 8+q 3 64*sq k) (sq cr*3*(1+sq k/8)*sq (1-T)) &&
  lt penalty (q 1 26) && lt (c0+sq lin/(4*(q 1 26-penalty))) target &&
  lt (q 99 100*price nn D 0*price 1 D (nn*err)) target &&
  lt (q 99 100*raw) target && lt (sq s0*raw) (sq (q 1279 2500)*target)

def allRefinements : Bool :=
  le (sq (q 142 100)) (q 1 10*24*(1-sq (q 142 100)/30)) &&
  [false,true].all fun narrow => [1,2,3].all (refinementCase narrow)
def A (m : Nat) := price (q m 1) ordinary 0
def C (m : Nat) := A (m-1) * price 1 smallField (q (m-1) 1200)

def analytic : Bool :=
  le (25*sq (sq bMax)) (ordinary * (96 + 192*sq bMax)) &&
  le (sq bMax*sq (bMax + q 3 4)) (96*smallField) &&
  le (sq bMax*ordinary) ((4*(1 - 3*ordinary))/1200) &&
  le 4 (3*sq (1+2*eta)) && le (4*ordinary) (q 1 20) &&
  (List.range 4).all (fun n => le (ordinary + q n 1200) (q 1 20) &&
      le (price 1 ordinary (q n 1200)) (q 100 99)) &&
  le (q 7 1000 + q 27 100 * q 1 16 / 16) (q 31 32 / 120) &&
  lt ((1+eta/16)/(4*(1-q 1 16))) (q 27 100) &&
  lt ((q 13 60 + q 3 10 / 32)/(q 15 16)) (q 121 500) &&
  le (q 27 10000) (q 7 1000 * q 9 16)

def g (m : Nat) (y : Q) := 1 - q m 1 * sq y
def normal3 (y : Q) := g 3 y * hi (A 3) (C 3)
def normal4 (y : Q) := g 4 y * hi (A 4) (C 4)
def axial (y : Q) := g 2 y * A 2
def via (y : Q) := g 2 y * C 2

/-- At the active root bound the local price ratio is 1/sqrt(normal3 y). -/
def activeRoot (y : Q) : Bool :=
  let a := normal3 y
  le (normal4 y) a && le (normal4 y * via y) (sq a) &&
  le (sq (axial y)) a && lt a 1 && lt 1 (sq (q 51 50)*a) &&
  le (via y) (q 51 50 * a) && le (sq (4*y)) (sq bMax*a)

def brackets (y lo hiB : Q) : Bool :=
  let a := normal3 y
  le (sq lo*a) (sq (4*y)) && lt (sq (4*y)) (sq hiB*a)

def absolute : Bool :=
  let t := q 2 15
  let ret := q 11 10
  let launch := 20*t
  le (1+t*(4*10+16+10)) 10 && le (1+t*((4+ret)*10+16)) 10 &&
  le (5+t*(5*10+2*16)) 16 && le (t*(5*10+2*10)) 10 &&
  le (t*(1+t*hi (4*10+10) ((4+ret)*10))) ret &&
  le (1+7*t*20) 20 && le (1+launch+t*(5+ret)*20) 20 &&
  (List.range 3).all (fun n => let k := q n 1
                                le (1+k*launch+t*(6-k+k*ret)*50) 50) &&
  le (1+7*t*50) 50 && le (3*t*50) 20

def alternateAbsolute : Bool :=
  let t := q 27 200
  let a := (11 : Q)
  let p := q 1703 100
  let o := q 102 10
  let ret := q 118 100
  let budget := fun z => 2976+496/(1-z/(q 54 100))
  le (1+t*(4*a+p+o)) a && le (1+t*((4+ret)*a+p)) a &&
  le (5+t*(5*a+2*p)) p && le (t*(5*a+2*o)) o &&
  le (t*(1+t*hi (4*a+o) ((4+ret)*a))) ret &&
  le (1+7*t*34) 34 && le (1+t*(6+ret)*34) 34 &&
  (List.range 3).all (fun n => let k := q n 1
                                le (1+k*34*t+t*(6-k+k*ret)*75) 75) &&
  le (1+7*t*75) 75 && lt (3*t*75) 31 &&
  le (budget (q 528 1000)) 25296 && lt (budget (q 529 1000)) 27326 &&
  lt (q 25296 (2^27)) (q 1 5000) && lt (q 25296 (2^32)) (q 9 (10^6)) &&
  lt (q 27326 (2^53)) (q 345 (10^14)) &&
  le (budget (q 513 1000)) 12896 && lt (q 12896 (2^26)) (q 1 5000) &&
  lt (q 12896 (2^31)) (q 9 (10^6)) && lt (q 12896 (2^52)) (q 345 (10^14))

def finiteBudget : Bool :=
  let y := q 12553 100000
  let r := q 1279 2500/(4*y)
  let tau := q 10118 10000
  let error := fun (z : Q) (k : Nat) =>
    q 960 (2^k) * (5+1/(1-z/(q 8 15)))
  let qold := q 2353346738694267667384213424905051914403738161281464087553401171972752313401079
    2353346738702479319799999641014566966823254454947326752512650278303833176145920
  le (bMax * sq (q 51 50)) (q 533 1000) &&
  le (q 409 800*q 1019 1000*q 1012 1000) (q 528 1000) &&
  lt (error (q 528 1000) 29) (q 1 5000) &&
  lt (q 502 1000) (4*previousPrice*(1-q 1 5000)) &&
  le r (q 101888 100000) && le (sq r*tau*normal4 y) 1 &&
  le (r*axial y) 1 && le (sq r*via y) tau && le (q 1279 2500*r*tau) (q 528 1000) &&
  lt (error (q 528 1000) 34) (q 9 (10^6)) &&
  lt (4*y) (4*previousPrice*(1-q 9 (10^6))) &&
  le (sq (q 1019 1000)*via previousPrice) (q 1013 1000) &&
  le (bMax*q 1019 1000*q 1013 1000) (q 529 1000) &&
  lt (error (q 529 1000) 55) (q 345 (10^14)) && lt qold (1-q 345 (10^14))

def sourceFirstHand : Bool :=
  let x := bMax/4
  let xlo := q 511 4000
  let fourth := sq (sq x)
  let tail := q 1 500
  let upper := [q 10123 10000, q 10182 10000, q 10245 10000]
  let l := 1-sq (q 131 1000)
  let r := q 1279 2500/(4*previousPrice)
  let tau := q 10118 10000
  le 1 (sq (q 1432 1000)*(1-4*x)) &&
  le 1 (sq (q 1035 1000)*(1-4*sq x)) &&
  le 1 (sq (q 814 1000)*(1+4*x)) &&
  le (1-4*sq x-22*fourth) (tail+q 1000 1079) &&
  ([2,3,4].zip ([8,15,22].zip upper)).all (fun f =>
    let m := f.1
    let priceBound := f.2.2
    let ret := q f.2.1 1*fourth+tail
    lt (C m*ret) 1 && le (A m) (priceBound*(1-C m*ret))) &&
  le (q 1019 1000*q 10123 10000) (1+2*l*sq xlo) &&
  le (q 1019 1000*q 10182 10000) (1+3*l*sq xlo) &&
  le (q 1019 1000*q 10182 10000) (1+3*sq xlo) &&
  le (q 1019 1000*q 10245 10000) (1+4*sq xlo) &&
  le (q 10182 10000*x) (q 131 1000) &&
  le r (q 1019 1000) && le (sq r*tau*normal4 previousPrice) 1 &&
  le (r*axial previousPrice) 1 && le (sq r*via previousPrice) tau

def lowerWalk : Bool :=
  let x := q 11 80
  let x2 := sq x
  let x3 := x2*x
  let x4 := sq x2
  let x5 := x4*x
  let x6 := sq x3
  let x7 := x6*x
  let l := x+4*x2+12*x3+36*x4+98*x5+254*x6+254*x7
  let b := 2*x3+12*x4+42*x5+128*x6
  let hv := fun (h r : Q) => h*(h+4*r)
  let h0 := q 26395 100000
  let b0 := q 1241 100000
  let first := hv h0 b0
  let second := hv (q 2857 10000) (q 1283 100000)
  let third := hv (q 2893 10000) (q 1290 100000)
  let h := q 2899 10000
  let r := q 1292 100000
  let keep := x+3*x2+10*x3+26*x4+86*x5+206*x6+62*x7
  let m := keep+7*b/2+(l-x+6*x3)*q 990 10000
  let u := x+3*x2+9*x3+24*x4+62*x5+98*x6
  let z := q 2655 10000
  lt h0 l && lt b0 b &&
  lt (q 2857 10000) (l*(1+first)) && lt (q 1283 100000) (b+2*x3*first) &&
  lt (q 2893 10000) (l*(1+second)) && lt (q 1290 100000) (b+2*x3*second) &&
  lt h (l*(1+third)) && lt r (b+2*x3*third) && lt (q 990 10000) (hv h r) &&
  lt (q 2351 10000) keep && lt (x2+2*x3+10*x4+12*x5+48*x6+192*x7) (2*x2) &&
  lt (q 2925 10000) m && lt (q 22990 100000) u &&
  lt (z*(1-2*q 22990 100000*q 2925 10000)) (q 22990 100000) &&
  lt (1-h) (2*z*(1+h)+8*z*r)

def sharpHand : Bool :=
  let b := q 513 1000
  let x := b/4
  let xlo := q 1279 10000
  let rmax := q 10205 10000
  let upper := [q 10125 10000,q 10184 10000,q 10247 10000]
  let p2 := q 10125 10000
  let p3 := q 10184 10000
  let p4 := q 10247 10000
  let D := q 119 10000
  let b0 := q 5123 10000
  let tau := q 100925 100000
  le 1 (sq (q 1434 1000)*(1-4*x)) && le 1 (sq (q 1035 1000)*(1-4*sq x)) &&
  le 1 (sq (q 814 1000)*(1+4*x)) &&
  le (1-4*sq x-22*sq (sq x)) (q 10000 10795+q 22 10000) &&
  ([2,3,4].zip ([8,15,22].zip upper)).all (fun f =>
    let m := f.1
    let loss := refined b m 2*(q 22 10000+q f.2.1 1*sq (sq x))
    lt loss 1 && le (price (q m 1) D 0) (f.2.2*(1-loss))) &&
  le (rmax*p2) (1+2*p2*p3*sq xlo) && le (rmax*p3) (1+3*(1-sq (q 131 1000))*sq xlo) &&
  le (rmax*p3) (1+3*sq xlo) && le (rmax*p4) (1+4*sq xlo) && lt (p3*x) (q 131 1000) &&
  [previousPrice,q 12553 100000].all (fun y =>
    let r := b0/(4*y)
    le r (q 102028 100000) && le (sq r*tau*g 4 y*price 4 D 0) 1 &&
    le (r*g 2 y*price 2 D 0) 1 && le (sq r*g 2 y*q 1001 1000) tau) &&
  le (b0*q 102028 100000*tau) (q 528 1000) &&
  le (sq rmax*q 9686 10000*q 1001 1000) (q 1010 1000) &&
  le (b*rmax*q 1010 1000) (q 529 1000)

def rungLift : Bool :=
  let beta := q 513 1000
  let y := q 5021 40000
  let R := beta/(4*y)
  let C0 := q 994 1000
  let D0 := q 1006 1000
  let d4 := price 4 (q 119 10000) 0
  let d2 := price 2 (q 119 10000) 0
  let c4 := q 1010 1000
  let c2 := q 1001 1000
  let scale := q 997 1000
  let xlo := q 1279 10000
  lt C0 R && lt D0 R && le (sq R*g 4 y*d4) C0 &&
  le (sq R*g 4 y*c4) 1 && le (hi (R*g 4 y*d4) (sq R*g 4 y*c4)*D0) C0 &&
  le (hi (R*g 2 y*d2) (sq R*g 2 y*c2)*C0) D0 && le (R*g 2 y*d2) 1 &&
  le (scale*R*q 10125 10000) (1+2*q 10125 10000*q 10184 10000*sq xlo) &&
  le (R*q 10184 10000) (scale*(1+3*(1-sq (q 131 1000))*sq xlo)) &&
  le (R*q 10184 10000) (1+3*sq xlo) && le (R*q 10247 10000) (scale*(1+4*sq xlo)) &&
  lt (q 12896 (2^28)) (q 485 (10^7)) && lt (y/previousPrice) (1-q 485 (10^7))

theorem rung_lift : rungLift = true := by decide +kernel
#print axioms rung_lift

theorem scalar_prices : analytic = true := by decide +kernel
theorem leaf_refinements : allRefinements = true := by decide +kernel
theorem locally_active :
    (activeRoot previousPrice && activeRoot (q 251 2000)) = true := by decide +kernel
theorem included_rational :
    (brackets previousPrice (q 409 800) (q 64 125) &&
     brackets (q 251 2000) (q 409 800) (q 64 125)) = true := by decide +kernel
theorem finite_squares : (absolute && alternateAbsolute && finiteBudget) = true := by decide +kernel
theorem source_first_hand : sourceFirstHand = true := by decide +kernel
theorem simple_path_floor : lowerWalk = true := by decide +kernel
theorem sharp_hand : sharpHand = true := by decide +kernel

#print axioms scalar_prices
#print axioms leaf_refinements
#print axioms locally_active
#print axioms included_rational
#print axioms finite_squares
#print axioms source_first_hand
#print axioms simple_path_floor
#print axioms sharp_hand

end PlanarEdge
