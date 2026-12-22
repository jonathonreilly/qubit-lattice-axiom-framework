import Tables
namespace Walk45
set_option maxRecDepth 16000

structure Prices where
  betaN : Nat
  betaD : Nat
  xn : Nat
  xd : Nat
  cn : Nat
  cd : Nat

def mainPrice : Prices := ⟨4,5,991,5000,26541,5000000⟩
def extraPrice : Prices := ⟨800053,1000000,4955413,25000000,2667067453,500000000000⟩

def coeff (i : Nat) (c₁ c₂ : Counts) (peak : Bool) : Nat :=
  let f := fun (v : Nat × Nat) => if peak then v.2 else v.1
  4*f c₁[i-1]! + 2*f c₂[i-1]!

def ordinary (i : Nat) := coeff i counts0 counts1 false
def zeroCount (i : Nat) := coeff i counts2 counts3 false
def peakCount (i : Nat) := coeff i counts2 counts3 true
def collision (r : Nat) (C : Nat → Nat) : Nat :=
  6*5^r + 16*((List.range (r-2)).foldl (fun acc j =>
    let i := j+2
    acc+(r-i)*5^(r-i-1)*C i) 0)

theorem collisionCaps :
    collision 12 ordinary = 52213455096838 ∧ collision 11 zeroCount = 17928105998 := by decide
#print axioms collisionCaps

-- rho=(2/3)(1+beta^2/24), alpha=1-3(1-rho)/625, kappa=2+7(1+rho)/10.
def rn (p : Prices) := 2*(24*p.betaD^2+p.betaN^2)
def rd (p : Prices) := 72*p.betaD^2
def ad (p : Prices) := 625*rd p
def an (p : Prices) := ad p-3*(rd p-rn p)
def kn (p : Prices) := 20*rd p + 7*(rd p+rn p)
def kd (p : Prices) := 10*rd p
def td (p : Prices) := ad p*p.xd^6 - an p*15625*p.xn^6
def tn (p : Prices) := ad p*(p.xd^6+25*p.xn^2*p.xd^4+625*p.xn^4*p.xd^2)
def den (p : Prices) := p.xd^24*td p
def mon (p : Prices) (n : Nat) := p.xn^n*p.xd^(24-n)

def poly (p : Prices) (C : Nat → Nat) (start finish : Nat) :=
  (List.range (finish-start)).foldl (fun acc j =>
    let i := start+j
    acc + C i * mon p (2*i)) 0

def sNum (p : Prices) :=
  2*(poly p ordinary 2 12 * td p + collision 12 ordinary * mon p 24 * tn p)
def cube (p : Prices) := 48*mon p 6*td p
def uNum (p : Prices) := sNum p-cube p
def zNum (p : Prices) :=
  2*(poly p zeroCount 2 11 * td p + collision 11 zeroCount * mon p 22 * tn p)
def hNum (p : Prices) :=
  4*((mon p 4 + poly p peakCount 4 11)*td p + collision 11 zeroCount * mon p 22 * tn p)

def budgetOK (p : Prices) : Prop :=
  let d := den p
  let u := uNum p
  let rem := d-2*u
  let pn := zNum p * rem + u * hNum p
  0 < p.xn ∧ p.xn < p.xd ∧ 0 < p.betaN ∧ p.betaN ≤ p.betaD ∧
    0 < rn p ∧ rn p < rd p ∧ 0 < an p ∧ an p < ad p ∧
    96*p.xn^2 ≤ 4*p.xd^2 ∧ an p*15625*p.xn^6 < ad p*p.xd^6 ∧
    cube p ≤ sNum p ∧ 2*u < d ∧
    p.cd*(pn*p.xd^14 + p.xn^14*d*rem) < p.cn*d*rem*p.xd^14

-- Positive Bessel recurrence. Start with q5 ≤ beta/12 and make four
-- decreasing substitutions. The result is an upper bound on q1=I2/I1.
def besselHi (p : Prices) : Nat × Nat :=
  [4,3,2,1].foldl (fun (v : Nat × Nat) (j : Nat) =>
     (p.betaN*v.2, 2*(j+1)*p.betaD*v.2+p.betaN*v.1)) (p.betaN,12*p.betaD)

def fugacityOK (p : Prices) : Prop :=
  let n := kn p*p.cn
  let d := kd p*p.cd
  let plus := 6*d^3+3*n^2*d
  let minus := 6*n*d^2+n^3
  let (a,b) := besselHi p
  0 < n ∧ n < d ∧ minus < plus ∧ 0 < a ∧ 0 < b ∧
    a*p.xd*(6*d^3) < b*p.xn*(plus-minus)

theorem budget45 : budgetOK mainPrice := by unfold budgetOK; decide
#print axioms budget45
theorem fugacity45 : fugacityOK mainPrice := by unfold fugacityOK; decide
#print axioms fugacity45
theorem budgetExtra : budgetOK extraPrice := by unfold budgetOK; decide
#print axioms budgetExtra
theorem fugacityExtra : fugacityOK extraPrice := by unfold fugacityOK; decide
#print axioms fugacityExtra

-- Outward bounds for the human-readable margin table. The two price
-- margins have denominator 10^15, the special-function bounds 10^12.
def margins (p : Prices) (priceGap fugacityGap rUpper expLower twiceU : Nat) : Prop :=
  let d := den p
  let u := uNum p
  let rem := d-2*u
  let sum := (zNum p*rem+u*hNum p)*p.xd^14 + p.xn^14*d*rem
  let pd := d*rem*p.xd^14
  let n := kn p*p.cn
  let k := kd p*p.cd
  let en := (6*k^3+3*n^2*k) - (6*n*k^2+n^3)
  let ed := 6*k^3
  let (a,b) := besselHi p
  10^15*p.cd*sum + priceGap*p.cd*pd < 10^15*p.cn*pd ∧
    10^15*a*p.xd*ed + fugacityGap*b*p.xd*ed < 10^15*b*p.xn*en ∧
    10^12*a < rUpper*b ∧ expLower*ed < 10^12*en ∧ 2*u*10^7 < twiceU*d

theorem margins45 : margins mainPrice 6085368 12091073886 194871275771 983266230292 2654052 := by
  unfold margins
  decide
#print axioms margins45
theorem marginsExtra : margins extraPrice 987 7497265 194883532378 983185154671 2671694 := by
  unfold margins
  decide
#print axioms marginsExtra

end Walk45
