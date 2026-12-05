import Init

namespace SheetChecks

set_option maxRecDepth 12000
set_option maxHeartbeats 8000000

-- Each proposition is closed arithmetic. No graph or Haar theorem is assumed here.

def sumN (xs : List Nat) : Nat := xs.foldl (fun (a b : Nat) => a + b) 0

def fact (n : Nat) : Nat :=
  (List.range n).foldl (fun (a i : Nat) => a * (i+1)) 1

def choose (n k : Nat) : Nat :=
  (List.range k).foldl (fun (a i : Nat) => a * (n-i)) 1 / fact k

theorem normalizations :
    512 * (1*3*5*7*9) = 21 * (4*6*8*10*12) ∧
    81 * (2*2^8 + 12*2^6 + 2*2^4) = 82 * 6^4 ∧
    81 * (8*2^7 + 8*2^5) = 80 * 6^4 ∧
    81*256 = 20736 ∧ 80 < 81 := by decide

theorem lineContacts :
    3*4^2+6*4 = 72 ∧ 15*4*6*8 = 2880 ∧
    4*75^8 > 3*77^8 ∧ 2*75^12 > 77^12 ∧
    32+25+20+25 = 102 ∧
    8+8+14+36+36 = 102 ∧ 200-98 = 102 := by decide

def rayRows : List (List Nat) :=
  [[0,4,17,60,160,280,248],[1,2,11,42,108,184,160],
   [1,2,12,40,105,182,162],[1,3,10,36,100,180,160],
   [1,3,11,38,98,168,148],[1,4,8,32,96,176,160]]

def localNumer (row : List Nat) (start : Nat) : Nat :=
  sumN ((List.range row.length).map (fun (i : Nat) =>
    row[i]! * 6^(i+start) * 25^(7-i-start)))

theorem cornerPrices :
    rayRows.all (fun (row : List Nat) =>
      decide (50 * localNumer row 1 < 43*25^7)) = true ∧
    localNumer [2,12,63,260,793,1936] 2 < 25^7 ∧
    localNumer [3,14,63,266,804,1904] 2 <
      25^7 + 2*6^3*25^4 + 6^4*25^3 := by decide

def bounds : List Nat :=
  [0,0,0,4,0,60,256,4107,78368,2766060,81092480,2191162615,
   55748854576,1556595577334,67644649055070,5463279212402040,548770771551315392]

def countAt (f : Nat) : Nat := bounds[f/2]!

def projected (span budget m : Nat) : Nat :=
  if m = 2 ∨ m = 4 ∨ m = 8 then 0
  else
    let cells : Nat := span^3
    let supports : Nat := if m = 0 then 1 else
      sumN ((List.range cells).map (fun (i : Nat) =>
        if 216*(i+1)^2 ≤ m^3 then choose cells (i+1) else 0))
    let pos : Nat := 3*span^2*(span+1)
    let repeats : Nat := sumN ((List.range ((budget-m)/2+1)).map (fun (j : Nat) =>
      choose pos j * (2^span-1)^j))
    supports * (span+1)^m * repeats

def boxes (f : Nat) : Nat :=
  128 + 4*sumN ((List.range ((f-4)/6+1)).map (fun (l : Nat) =>
    if l < 2 then 0 else
      let b : Nat := f-6*l
      sumN ((List.range (b/2+1)).map (fun (i : Nat) => projected l b (2*i)))))

def shortBound (f : Nat) : Nat :=
  let pairs : Nat := sumN ((List.range (f/2)).map (fun (i : Nat) =>
    countAt (2*i) * countAt (f-2-2*i)))
  4*f*countAt (f-4) + 2*f*pairs + (f*boxes f+5)/6

theorem shortTable :
    (List.range 11).all (fun (i : Nat) =>
      decide (shortBound (12+2*i) = countAt (12+2*i))) = true := by decide

theorem cyclePrices :
    10^9*sumN ((List.range 17).map (fun (i : Nat) =>
      bounds[i]! * 5^(32-2*i))) < 300105*5^32 ∧
    10^9*6*5^34*43^2*12 < 227758*25*6^34*50^2*19 ∧
    10^9*9*8^104 < 1078*40*9^104 ∧
    300105+227758+1078 < 529000 := by decide

theorem spectrumAndTilt :
    2*220 < 7*63 ∧ 7483799 < 51971*144 ∧
    (3090*1296-690^2)*256*125 < 2*1296*(121^2-18*121*4+42*16)^2 ∧
    4*19^2+4*25 > (121-40)*19 ∧
    25*25 + 16 + 200 <  (8*8+5)*100/8 ∧
    2*90+2*29*10 < (8*8+5)*90/8 ∧
    6*1000+29*90 < (8*8+5)*1000/8 ∧
    5*7 > 2*16 := by decide

-- Coefficients have a common denominator. Only bounded integer powers are used.
def rd : Nat := 1296*125
def wd : Nat := 25^26
def unitDen : Nat := 15*rd*wd

def refNum (i : Nat) : Nat :=
  if i < 6 then ([0,0,4,170,1428,51971] : List Nat)[i]! * rd
  else (4+2*5^i)*rd + (25^i+1)*125 + 2*1296*(19^i+5^i)

def windNum (n : Nat) : Nat := if n < 26 then 0 else 240*8^n*4^26

def ordinary : List (Nat × Nat) :=
  (List.range 27).map (fun (j : Nat) =>
    let i : Nat := j+2
    let r : Nat := if i = 3 then 168*rd else refNum i
    (2*i, 30*(wd*r + rd*windNum (2*i))))

def collision : Nat :=
  let core : Nat := 6*5^29*rd + 16*sumN ((List.range 27).map (fun (j : Nat) =>
    let i : Nat := j+2
    (29-i)*5^(28-i)*refNum i))
  15*(wd*core + rd*1200*8^58*4^26)

def neutral : List (Nat × Nat) :=
  [(6,48*unitDen),(8,8*unitDen),(10,720*unitDen),(12,10228*unitDen),(14,220000*unitDen)]

def marked : List (Nat × Nat) :=
  [(4,4*unitDen),(8,712*unitDen),(10,6*wd*refNum 5),
   (12,5*wd*refNum 6),(14,3219896*unitDen)]

abbrev Grid := Nat × Nat

def wpoly (g : Grid) (i : Nat) : Nat := g.1^i * g.2^(58-i)
def td (g : Grid) : Nat := 46875*g.2^6 - 46804*25^3*g.1^6
def tn (g : Grid) : Nat := 46875*(g.2^6+25*g.1^2*g.2^4+625*g.1^4*g.2^2)
def etn (g : Grid) : Nat :=
  46875*(50*g.1^2*g.2^4+2500*g.1^4*g.2^2)*td g + 6*46804*25^3*g.1^6*tn g
def den (g : Grid) : Nat := unitDen*g.2^58*(td g)^2

def series (g : Grid) (terms : List (Nat × Nat)) (n tail : Nat) : Nat × Nat :=
  let base : Nat := sumN (terms.map (fun (t : Nat × Nat) => t.2*wpoly g t.1))
  let grad : Nat := sumN (terms.map (fun (t : Nat × Nat) => t.1*t.2*wpoly g t.1))
  let w : Nat := tail*wpoly g n
  ((base*td g+w*tn g)*td g, grad*(td g)^2+w*(n*tn g*td g+etn g))

structure Result where
  denom : Nat
  u : Nat
  z : Nat
  h : Nat
  p : Nat
  pd : Nat
  ep : Nat
  ed : Nat

def calculate (g : Grid) : Result :=
  let j : Nat := den g
  let a : Nat × Nat := series g ordinary 58 (2*collision)
  let z : Nat × Nat := series g neutral 16 (2*6585990*unitDen)
  let h : Nat × Nat := series g marked 16 (4*6585990*unitDen)
  let f : Nat := 48*unitDen*wpoly g 6*(td g)^2
  let u : Nat := a.1-f
  let eu : Nat := a.2-6*f
  let d : Nat := j-2*u
  ⟨j,u,z.1,h.1,z.1*d+u*h.1,j*d,
   7153*(z.2*d^2+eu*h.1*j+u*h.2*d),2250*j*d^2⟩

abbrev Fr := Nat × Nat
def plus (a b : Fr) : Fr := (a.1*b.2+b.1*a.2, a.2*b.2)
def times (a b : Fr) : Fr := (a.1*b.1, a.2*b.2)
def minus (a b : Fr) : Fr := (a.1*b.2-b.1*a.2, a.2*b.2)
def over (a b : Fr) : Fr := (a.1*b.2, a.2*b.1)
def power (a : Fr) (n : Nat) : Fr := (a.1^n,a.2^n)
abbrev below (a b : Fr) : Prop := a.1*b.2 < b.1*a.2

def expLo (q : Fr) : Fr :=
  minus (plus (1,1) (plus (times (power q 2) (1,2)) (times (power q 4) (1,24))))
    (plus q (plus (times (power q 3) (1,6)) (times (power q 5) (1,120))))
def expHi (q : Fr) : Fr := plus (expLo q) (times (power q 6) (1,720))

def bessTerm (n j : Nat) (v : Fr) : Fr :=
  times (power v j) (fact n,fact j*fact (n+j))
def bessLo (n : Nat) (v : Fr) : Fr :=
  (List.range 6).foldl (fun (a : Fr) (j : Nat) => plus a (bessTerm n j v)) (0,1)
def bessHi (n : Nat) (v : Fr) : Fr :=
  plus (bessLo n v) (over (bessTerm n 6 v) (minus (1,1) (times v (1,7*(n+7)))))
def ratio (b : Fr) (upper : Bool) : Fr :=
  let v : Fr := times (power b 2) (1,4)
  let nr : Fr := if upper then bessHi 2 v else bessLo 2 v
  let dr : Fr := if upper then bessLo 1 v else bessHi 1 v
  times (times b (1,4)) (over nr dr)

def fixed : Grid := (39363,200000)
def xl : Grid := (1968154555,10^10)
def xr : Grid := (1968154556,10^10)
def cost (p : Fr) : Fr := times (7153,2250) p

theorem fixedPrice :
    let t : Result := calculate fixed
    0 < td fixed ∧ 2*t.u < t.denom ∧
    below (t.p,t.pd) (6998842,10^9) ∧ below (power fixed 14) (1,10^9) := by decide

theorem fixedFugacity :
    below (192484,10^6) (times fixed (expLo (cost (699885,10^8)))) ∧
    below (ratio (789687,10^6) true) (192483987,10^9) ∧
    below (192484218,10^9) (ratio (789688,10^6) false) := by decide

theorem leftSlope :
    let t : Result := calculate xl
    0 < td xl ∧ 2*t.u < t.denom ∧
    below (999999977,10^9) (t.ep,t.ed) ∧ below (t.ep,t.ed) (999999980,10^9) ∧
    below (6999569,10^9) (t.p,t.pd) := by decide

theorem rightSlope :
    let t : Result := calculate xr
    0 < td xr ∧ 2*t.u < t.denom ∧
    below (1000000042,10^9) (t.ep,t.ed) ∧ below (t.ep,t.ed) (1000000045,10^9) ∧
    below (t.p,t.pd) (6999570,10^9) := by decide

theorem optimalFugacity :
    below (192484204,10^9) (times xl (expLo (cost (6999570,10^9)))) ∧
    below (times xr (expHi (cost (6999569,10^9)))) (192484208,10^9) ∧
    below (192484208,10^9) (15,77) := by decide

theorem targetMoment :
    let grid : Grid := (1977,10000)
    let t : Result := calculate grid
    0 < td grid ∧ 2*t.u < t.denom ∧
    below (t.p,t.pd) (899763,10^8) ∧
    below (ratio (4,5) true) (194872,10^6) ∧
    below (194872,10^6) (times grid (minus (1,1) (7081,500000))) := by decide

theorem zeroSector :
    let l : Grid := (1976,10000)
    let r : Grid := (1977,10000)
    let left : Nat × Nat := series l neutral 16 (2*6585990*unitDen)
    let right : Nat × Nat := series r neutral 16 (2*6585990*unitDen)
    below (7153*left.2,2250*den l) (954,1000) ∧
    below (1032,1000) (7153*right.2,2250*den r) ∧
    below (593,100000) (left.1,den l) ∧
    below (over r (plus (1,1) (cost (593,100000)))) (15,77) := by decide

end SheetChecks

#print axioms SheetChecks.normalizations
#print axioms SheetChecks.lineContacts
#print axioms SheetChecks.cornerPrices
#print axioms SheetChecks.shortTable
#print axioms SheetChecks.cyclePrices
#print axioms SheetChecks.spectrumAndTilt
#print axioms SheetChecks.fixedPrice
#print axioms SheetChecks.fixedFugacity
#print axioms SheetChecks.leftSlope
#print axioms SheetChecks.rightSlope
#print axioms SheetChecks.optimalFugacity
#print axioms SheetChecks.targetMoment
#print axioms SheetChecks.zeroSector
