import Init

set_option autoImplicit false
set_option maxRecDepth 16000
set_option maxHeartbeats 2000000

namespace GapInequalitySearch

-- The finite theorems check the order-32 Taylor bounds for all eight torus
-- twist tests, including the sign reversal at area two. Other theorems check
-- the indicated rational constants in the written proofs. The kernel is
-- not asked to construct Haar measure, identify a character or prove decay.

private def fact (n : Nat) : Nat :=
  Nat.rec 1 (fun (i acc : Nat) => (i+1)*acc) n

private def binom (n k : Nat) : Nat :=
  if k ≤ n then fact n / (fact k * fact (n-k)) else 0

private def cm (m n : Nat) : Nat :=
  if n ≤ m ∧ (m-n)%2 = 0 then
    let j := (m-n)/2
    binom m j - (if j = 0 then 0 else binom m (j-1))
  else 0

theorem haar_checks :
    cm 2 0 = 1 ∧ cm 10 0 = 42 ∧ (42:Rat)/2^10 = 21/512 ∧
    (1:Rat)/4 + 1/12 = 1/3 ∧ (4:Rat)/4^6 = 1/1024 := by decide +kernel

private def terms : Nat := 32
private def common : Nat := 10^terms * 2^(terms+2) * (fact (terms+2))^2

-- Magnitude of the coefficient of b^m, as a numerator and denominator.
-- In area one the odd powers change sign in the twisted sector.
private def torusCoefficient (area m : Nat) (twisted : Bool) : Nat × Nat :=
  if area = 1 then
    let k := m+1
    let sub := if k%2 = 0 then binom k (k/2) else 0
    (2^k - sub, 2^k * fact k)
  else if m%2 = 1 then (0,1)
  else
    let k := m/2 + 1
    let middle := binom (2*k) k
    (if twisted then middle else 4^k-middle, 2*(fact k)^2*4^(k-1))

private structure Box where
  lo : Rat
  hi : Rat

private def divBox (a b : Box) : Box :=
  let x := a.lo/b.lo
  let y := a.lo/b.hi
  let z := a.hi/b.lo
  let w := a.hi/b.hi
  ⟨min (min x y) (min z w), max (max x y) (max z w)⟩

private def subBox (a b : Box) : Box := ⟨a.lo-b.hi, a.hi-b.lo⟩

private def squareBox (a : Box) : Box :=
  let low := if a.lo ≤ 0 ∧ 0 ≤ a.hi then 0 else min (a.lo^2) (a.hi^2)
  ⟨low, max (a.lo^2) (a.hi^2)⟩

private def derivative (area b ord : Nat) (twisted : Bool) : Box :=
  let part := (List.range (terms+1-ord)).foldl (fun (acc : Int) (j : Nat) =>
    let m := j+ord
    let c := torusCoefficient area m twisted
    let denom := c.2 * 10^j
    let value : Int := (c.1 * (fact m / fact j) * b^j * (common / denom) : Nat)
    if area = 1 ∧ twisted = true ∧ m%2 = 1 then acc-value else acc+value) 0
  let mid : Rat := (part : Rat)/(common : Rat)
  let k := terms+1-ord
  let err : Rat := ((2*area^ord*4^k : Nat) : Rat)/(fact k : Rat)
  ⟨mid-err, mid+err⟩

-- All denominator clearings above must be exact for the registered orders.
theorem denominators :
    ([1,2] : List Nat).all (fun (a : Nat) =>
      ([false,true] : List Bool).all (fun (tw : Bool) =>
        ([0,1,2] : List Nat).all (fun (s : Nat) =>
          (List.range (terms+1-s)).all (fun (j : Nat) =>
            decide (common % ((torusCoefficient a (j+s) tw).2 * 10^j) = 0))))) = true := by
  decide +kernel

private def micro (lo : Int) (x : Box) : Bool :=
  decide ((lo : Rat) < 1000000*x.lo ∧ 1000000*x.hi < ((lo+1 : Int) : Rat))

-- The three integer arguments are lower bin endpoints in millionths of
-- raw twisted curvature, relative slope and relative curvature, in order.
private def row (area b : Nat) (raw slope curvature : Int) : Bool :=
  let zp := derivative area b 0 false
  let zm := derivative area b 0 true
  let lp := divBox (derivative area b 1 false) zp
  let lm := divBox (derivative area b 1 true) zm
  let hp := subBox (divBox (derivative area b 2 false) zp) (squareBox lp)
  let hm := subBox (divBox (derivative area b 2 true) zm) (squareBox lm)
  decide (0 < zp.lo ∧ 0 < zm.lo) && micro raw hm &&
    micro slope (subBox lm lp) && micro curvature (subBox hm hp)

theorem d05a : row 1 5 292651 (-484800) 59146 = true := by decide +kernel
theorem d05b : row 2 5 374151 (-119950) (-220316) = true := by decide +kernel
theorem d07a : row 1 7 295163 (-470969) 78594 = true := by decide +kernel
theorem d07b : row 2 7 372986 (-161538) (-194548) = true := by decide +kernel
theorem d10a : row 1 10 291666 (-443844) 100736 = true := by decide +kernel
theorem d10b : row 2 10 369502 (-213010) (-147425) = true := by decide +kernel
theorem d20a : row 1 20 231179 (-329908) 113379 = true := by decide +kernel
theorem d20b : row 2 20 332033 (-281093) 32 = true := by decide +kernel

-- A lower bound for the cap-volume excess, a single-star mean test, and
-- the tube majorant at the two largest grid values.
theorem cap_excess :
    4^36 * 12^5 * 5^15 < (2:Nat)^192 ∧
    4^648 * 12^5 * 5^15 < (2:Nat)^1536 := by decide +kernel

theorem book_counts :
    11*10*(2:Nat)^9 = 56320 ∧
    2*31*5+10+10*(31*5+9+10) = (2060:Nat) ∧
    56320-2060 = (54260:Nat) := by decide +kernel

theorem fan_loss :
    (1/5 : Rat) < (2/15)*(6/8) + (3/10)*(15/64+6/192) +
      (2/5)*(20/512+30/(8*192)+6/9216) := by decide +kernel

theorem tube_margins :
    (1/64 : Rat)+1/(143*256) < 1/63 ∧ (1/4 : Rat)+1/143 < 1 ∧
    (2/63 : Rat)/(1+1/63) = 1/32 := by decide +kernel

theorem pearson_margins :
    (11/2 : Rat)+2-30/11 > 8/3 ∧
    4*(1-3*(44/100:Rat)/2-(44/100:Rat)^2) > 1/2+1/15 ∧
    6*(72/100:Rat)+2-2*(130/100:Rat)/(72/100:Rat) > 8/3 := by decide +kernel

-- These bounds compare the higher projective-plane modes to the first
-- one and compare r_1 at each consecutive pair of grid couplings.
private def gridRatio (b c : Rat) : Prop := c/(4+c^2/6) > (4/3)*(b/4)

theorem projective_margins :
    (12:Rat)/3^92 < 1/100 ∧ (4/9:Rat)-1/100 > 1/3 ∧
    (101/100:Rat)/(9/10)+(1/10)*((101/100:Rat)/(9/10))^2 < 2 ∧
    gridRatio (1/2) (7/10) ∧ gridRatio (7/10) 1 ∧ gridRatio 1 2 ∧
    (4/3:Rat)^92 > 3072 := by
  unfold gridRatio
  decide +kernel

#print axioms haar_checks
#print axioms denominators
#print axioms d05a
#print axioms d05b
#print axioms d07a
#print axioms d07b
#print axioms d10a
#print axioms d10b
#print axioms d20a
#print axioms d20b
#print axioms cap_excess
#print axioms book_counts
#print axioms fan_loss
#print axioms tube_margins
#print axioms pearson_margins
#print axioms projective_margins

end GapInequalitySearch
