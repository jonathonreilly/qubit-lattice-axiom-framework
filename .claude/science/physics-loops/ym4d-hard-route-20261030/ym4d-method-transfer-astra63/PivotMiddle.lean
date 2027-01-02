namespace R2456.Price
set_option maxRecDepth 100000
set_option maxHeartbeats 0
set_option exponentiation.threshold 10000
def beta : Rat := 8245/10000
def x : Rat := 2033/10000
def s : Rat := 74/100
def rho : Rat := 687/1000
def depth := 39
def TW (a b : Rat) (w : Array Rat) : Array Rat :=
  let p := w[0]!
  let i := w[1]!
  let j := w[2]!
  let k := w[3]!
  let l := w[4]!
  let m := w[5]!
  #[p+4*i, 2*b*(p+i)+j, 2*a*(p+i)+k, 2*b*(p+i)+l,
    2*p+3*i, 2*(p+i)+m]
def q := (x^2+x^4)/((1+x^2)*(1+x^4))
abbrev schur (t delta a b : Rat) (w : Array Rat) (z : Rat) :=
  let u := TW a b (TW a b w)
  1/2 ≤ t ∧ t < 1 ∧ rho < delta ∧ delta < 1 ∧ delta^26 ≥ t^12 ∧
  delta^2 ≤ a ∧ 0 < a ∧ a < 1 ∧ a^2 ≥ delta^2*rho ∧ a^2 ≥ rho^3 ∧
  0 < b ∧ b ≤ 1 ∧ b ≥ 1-q*(1+delta-2*delta^2) ∧
  w.size = 6 ∧ w[0]! ≤ z ∧ w[5]! ≤ z ∧
  (List.range 6).all (fun i => 0 < w[i]! && 1+x^2*u[i]! ≤ w[i]!) = true
theorem first : schur s (87025276/100000000) (75733987/100000000) (98532892/100000000)
    #[4429729867/100000000,4277840460/100000000,3644509684/100000000,4445570720/100000000,4460188265/100000000,4506369705/100000000] (45064/1000) := by decide +kernel
#print axioms first
theorem single : schur (1/2) (72621143/100000000) (60192371/100000000) (97229590/100000000)
    #[1677624575/100000000,1581036148/100000000,1205434956/100000000,1684008696/100000000,1696618983/100000000,1725579585/100000000] (17256/1000) := by decide +kernel
#print axioms single
theorem last : schur (1/(2*s)) (83448334/100000000) (69636245/100000000) (98177287/100000000)
    #[2781000940/100000000,2662303934/100000000,2170951792/100000000,2793504026/100000000,2804604465/100000000,2840477933/100000000] (28405/1000) := by decide +kernel
#print axioms last
end R2456.Price
