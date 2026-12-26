import Init

namespace SheetFourier

set_option maxRecDepth 12000
set_option maxHeartbeats 8000000

-- A base-10^9 evaluation determines these monic degree-eight polynomials:
-- all signed coefficients of a matrix with spectral radius six are below half that base.

def cp : List (List Int) :=
  [[1,0,-32,-64,160,512,0,-1024,-768],
   [1,0,-32,0,352,0,-1536,0,2304],
   [1,0,-32,64,160,-512,0,1024,-768],
   [1,0,-29,-48,160,408,-60,-720,-432],
   [1,0,-29,16,256,-200,-732,400,720],
   [1,0,-29,-16,256,200,-732,-400,720],
   [1,0,-29,48,160,-408,-60,720,-432],
   [1,0,-26,-32,145,256,-168,-512,-240],
   [1,0,-26,0,193,0,-456,0,288],
   [1,0,-26,32,145,-256,-168,512,-240],
   [1,0,-26,-40,145,392,120,-352,-240],
   [1,0,-26,-24,193,312,-168,-288,144],
   [1,0,-26,24,193,-312,-168,288,144],
   [1,0,-26,40,145,-392,120,352,-240],
   [1,0,-23,-24,127,204,-114,-324,-135],
   [1,0,-23,-8,151,100,-234,-92,105],
   [1,0,-23,8,151,-100,-234,92,105],
   [1,0,-23,24,127,-204,-114,324,-135],
   [1,0,-20,-16,112,128,-192,-256,0],
   [1,0,-20,0,124,0,-240,0,144],
   [1,0,-20,16,112,-128,-192,256,0]]

def types : List (List Nat) :=
  [[0,1,1,2],
   [3,4,5,6],
   [3,5,4,6],
   [7,8,8,9],
   [3,5,4,6],
   [7,8,8,9],
   [10,11,12,13],
   [14,15,16,17],
   [3,4,5,6],
   [10,12,11,13],
   [7,8,8,9],
   [14,16,15,17],
   [7,8,8,9],
   [14,16,15,17],
   [14,15,16,17],
   [18,19,19,20]]

def weights : List Nat := [4,8,4,32,32,32,32,64,128,64,32,32,32,32,128,128,128,128,64,128,64]

def counts : List Nat :=
  [6,
   0,
   4,
   170,
   1428,
   30480,
   562126,
   11223632,
   233350004,
   5034445730,
   111834495844,
   2545974087008,
   59118638808030,
   1394903697018624,
   33336807200732004,
   804848120837868170,
   19587317553832923828,
   479675927416757528784,
   11803919456008511767990,
   291561457626573471650448,
   7222431023214028036138068,
   179305424658381936590960762,
   4458963034108106239952282820,
   111027513158736979659351887616,
   2767261705769153717897508517758,
   69022523822766956322146383338080,
   1722561711660993799145886235925380,
   43007388756416222606749906200477746]

def component (mask axis : Nat) : Int :=
  if mask / 2^axis % 2 = 1 then 1 else 2

def sizeWeight (mask : Nat) : Nat :=
  4 * 2^((List.range 4).filter (fun (i : Nat) => component mask i == 1)).length

def entry (mask signs row col : Nat) : Int :=
  let i : Nat := row/2
  let j : Nat := col/2
  let e : Int := if signs/2 = 0 then 1 else -1
  let f : Int := if signs%2 = 0 then 1 else -1
  let diagonal : Int := (if i = 0 ∨ i = 3 then e else f) * component mask (3-i)
  let twist : Int := if i = 1 ∨ i = 3 then e*f else 1
  let evenAxis : Nat := if i%2 = 0 then i+1 else i-1
  let oddAxis : Nat := (i+2)%4
  if i = j then (if row%2 = col%2 then 0 else diagonal)
  else if row%2 = 0 ∧ j = evenAxis then
    if col%2 = 0 then 2 else component mask j
  else if row%2 = 1 ∧ j = oddAxis then
    if col%2 = 0 then twist*component mask j else 2*twist
  else 0

abbrev Mat := Array (Array Int)
def base : Int := 1000000000

def shifted (m s : Nat) : Mat :=
  ((List.range 8).map (fun (i : Nat) => ((List.range 8).map (fun (j : Nat) =>
    (if i = j then base else 0) - entry m s i j)).toArray)).toArray

def det (matrix : Mat) (prev : Int) (dim : Nat) : Int :=
  match dim with
  | 0 => 1
  | 1 => matrix[0]![0]!
  | n+2 =>
    let piv : Int := matrix[0]![0]!
    let cells : List Nat := List.range (n+1)
    let next : Mat := (cells.map (fun (i : Nat) => (cells.map (fun (j : Nat) =>
      (piv*matrix[i+1]![j+1]! - matrix[i+1]![0]!*matrix[0]![j+1]!)/prev)).toArray)).toArray
    det next piv (n+1)

def checkCell (m s : Nat) : Bool :=
  let idx : Nat := types[m]![s]!
  let z : Int := cp[idx]!.foldl (fun (a b : Int) => a*base+b) 0
  det (shifted m s) 1 8 == z

def four (m : Nat) : Bool := (List.range 4).all (checkCell m)

theorem cells1 :
    (List.range 4).all (fun (i : Nat) => four (i+0)) = true := by decide

theorem cells2 :
    (List.range 4).all (fun (i : Nat) => four (i+4)) = true := by decide

theorem cells3 :
    (List.range 4).all (fun (i : Nat) => four (i+8)) = true := by decide

theorem cells4 :
    (List.range 4).all (fun (i : Nat) => four (i+12)) = true := by decide

theorem multiplicities :
    (List.range cp.length).all (fun (k : Nat) =>
      ((List.range 16).foldl (fun (a m : Nat) =>
        a + sizeWeight m * (types[m]!.filter (fun (v : Nat) => v == k)).length) 0)
        == weights[k]!) = true := by decide

def sumI (xs : List Int) : Int := xs.foldl (fun (a b : Int) => a+b) 0

-- Newton power sums, indexed from the zeroth sum of eight.
def powerSums (poly : List Int) (n : Nat) : Array Int :=
  (List.range n).foldl (fun (values : Array Int) (k : Nat) =>
    let j : Nat := k+1
    let low : Int := if j ≤ 8 then Int.ofNat j * poly[j]! else 0
    let high : Int := sumI ((List.range (min 8 k)).map (fun (i : Nat) =>
      poly[i+1]! * values[k-i]!))
    values.push (0-low-high)) #[8]

def moments : Array Int :=
  let allValues : Array (Array Int) := (cp.map (fun (p : List Int) => powerSums p 54)).toArray
  ((List.range 28).map (fun (n : Nat) => sumI ((List.range cp.length).map (fun (j : Nat) =>
    Int.ofNat weights[j]! * allValues[j]![2*n]!)))).toArray

def grow (old cur : List Int) : List Int :=
  (List.range (cur.length+1)).map (fun (j : Nat) =>
    (if j=0 then 0 else cur.getD (j-1) 0) - 10*cur.getD j 0 - 25*old.getD j 0)

def polys : Array (List Int) :=
  (List.range 26).foldl (fun (a : Array (List Int)) (k : Nat) =>
    a.push (grow a[k]! a[k+1]!)) #[[2],[-10,1]]

theorem cyclicCounts :
    (List.range 28).all (fun (i : Nat) =>
      let q : List Int := polys[i]!
      10368*(Int.ofNat counts[i]!-4) ==
        sumI ((List.range q.length).map (fun (k : Nat) => q[k]!*moments[k]!))) = true := by decide

-- Fixed scalar certificate, with all three polynomials put over one denominator.
def xnum : Nat := 49239
def xden : Nat := 250000
def wd : Nat := 25^26
def cd : Nat := 105*wd
def core (i : Nat) : Nat := xnum^i*xden^(56-i)
def wind (j : Nat) : Nat := if j<26 then 0 else 240*8^j*4^26
def td : Nat := 46875*xden^6-46804*25^3*xnum^6
def tn : Nat := 46875*(xden^6+25*xnum^2*xden^4+625*xnum^4*xden^2)
def den : Nat := cd*xden^56*td

def s0 : Nat :=
  (List.range 26).foldl (fun (acc j : Nat) =>
    let i : Nat := j+2
    let n : Nat := if i=3 then 168 else counts[i]!
    acc+210*(wd*n+wind (2*i))*core (2*i)) 0

def collision : Nat :=
  let k : Nat := (List.range 26).foldl (fun (a j : Nat) =>
    let i : Nat := j+2
    a+(28-i)*5^(27-i)*counts[i]!) 0
  cd*(6*5^28+16*k)+105*1200*8^56*4^26

def u : Nat := s0*td + 2*collision*core 56*tn - 48*cd*core 6*td
def z : Nat :=
  cd*((48*core 6+8*core 8+720*core 10+10228*core 12+220000*core 14)*td +
    2*6585990*core 16*tn)
def h : Nat :=
  (cd*(4*core 4+712*core 8) + 42*wd*counts[5]!*core 10 +
    35*wd*counts[6]!*core 12+30*wd*counts[7]!*core 14)*td + cd*4*6585990*core 16*tn

theorem fixedBlock :
    0 < td ∧ 2*u < den ∧
    10^9*(z*(den-2*u)+u*h) < 6732281*den*(den-2*u) ∧
    10^9*xnum^14 < xden^14 := by decide

abbrev Fr := Nat × Nat
def add (a b : Fr) : Fr := (a.1*b.2+b.1*a.2,a.2*b.2)
def mul (a b : Fr) : Fr := (a.1*b.1,a.2*b.2)
def sub (a b : Fr) : Fr := (a.1*b.2-b.1*a.2,a.2*b.2)
def divF (a b : Fr) : Fr := (a.1*b.2,a.2*b.1)
def powF (v : Fr) (n : Nat) : Fr := (v.1^n,v.2^n)
abbrev below (a b : Fr) : Prop := a.1*b.2<b.1*a.2
def expLo (v : Fr) : Fr :=
  sub (add (1,1) (add (mul (powF v 2) (1,2)) (mul (powF v 4) (1,24))))
    (add v (add (mul (powF v 3) (1,6)) (mul (powF v 5) (1,120))))
def fact (n : Nat) : Nat := (List.range n).foldl (fun (a i : Nat) => a*(i+1)) 1
def term (n j : Nat) (v : Fr) : Fr := mul (powF v j) (fact n,fact j*fact (j+n))
def lo (n : Nat) (v : Fr) : Fr :=
  (List.range 6).foldl (fun (a : Fr) (j : Nat) => add a (term n j v)) (0,1)
def upperR (b : Fr) : Fr :=
  let v : Fr := mul (powF b 2) (1,4)
  let nr : Fr := add (lo 2 v) (divF (term 2 6 v) (sub (1,1) (mul v (1,63))))
  mul (mul b (1,4)) (divF nr (lo 1 v))

theorem fixedFugacity :
    below (192785405,10^9) (mul (xnum,xden) (expLo (7153*6732282,2250*10^9))) ∧
    below (upperR (790988,10^6)) (192785403,10^9) := by decide

end SheetFourier

#print axioms SheetFourier.cells1
#print axioms SheetFourier.cells2
#print axioms SheetFourier.cells3
#print axioms SheetFourier.cells4
#print axioms SheetFourier.multiplicities
#print axioms SheetFourier.cyclicCounts
#print axioms SheetFourier.fixedBlock
#print axioms SheetFourier.fixedFugacity
