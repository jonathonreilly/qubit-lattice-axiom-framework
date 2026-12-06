import Prices
namespace Walk45
set_option maxRecDepth 32000
set_option maxHeartbeats 0

-- In units of one millionth. On each interval we check every pair of
-- ordinary and marked half-depths in [4,12] × [4,11] except (12,11).
def cuts : Array Nat := #[194000,195500,197000,197375,197562,197656,197750,
  197843,197890,197937,197960,197984,198007,198031,198054,198078,198101,
  198125,198148,198171,198194,198218,198241,198265,198288,198312,198359,
  198406,198500,198593,198687,198875,199250,200000]

def trialPrice (i : Nat) : Prices := { mainPrice with xn := i, xd := 10^6 }

def tailNumerator (p : Prices) (r : Nat) (C : Nat → Nat) : Nat :=
  collision r C * mon p (2*r) * tn p

def ordinaryU (p : Prices) (r : Nat) : Nat :=
  2*(poly p ordinary 2 r * td p + tailNumerator p r ordinary) - cube p

def excludes (i : Nat) : Bool :=
  let lo := cuts[i]!
  let hi := cuts[i+1]!
  let p := trialPrice lo
  let d := den p
  lo < hi && (td p == 0 || (List.range 9).all (fun j =>
    let ro := j+4
    let u := ordinaryU p ro
    let rem := d-2*u
    2*u ≥ d || (List.range 8).all (fun k =>
      let rz := k+4
      let dt := tailNumerator p rz zeroCount
      let z := 2*(poly p zeroCount 2 rz * td p + dt)
      let h := 4*((mon p 4 + poly p peakCount 4 rz)*td p + dt)
      let jd := d*rem*p.xd^14
      let jn := (z*rem+u*h)*p.xd^14+p.xn^14*d*rem
      (ro == 12 && rz == 11) || 77*hi*kd p*jd < 15*10^6*(kd p*jd+kn p*jn))))

theorem ends :
    cuts.size = 34 ∧ cuts[0]! = 194000 ∧ cuts[33]! = 200000 ∧ 77*194000 < 15*10^6 ∧
    77*(6*4*5) = 15*(24*5^2+4^2) ∧
    0 < td (trialPrice 200000) ∧ (List.range 9).all (fun j =>
      den (trialPrice 200000) ≤ 2*ordinaryU (trialPrice 200000) (j+4)) = true := by decide
#print axioms ends
theorem cut0 : (List.range 3).all (fun j => excludes (0+j)) = true := by decide
#print axioms cut0
theorem cut1 : (List.range 3).all (fun j => excludes (3+j)) = true := by decide
#print axioms cut1
theorem cut2 : (List.range 3).all (fun j => excludes (6+j)) = true := by decide
#print axioms cut2
theorem cut3 : (List.range 3).all (fun j => excludes (9+j)) = true := by decide
#print axioms cut3
theorem cut4 : (List.range 3).all (fun j => excludes (12+j)) = true := by decide
#print axioms cut4
theorem cut5 : (List.range 3).all (fun j => excludes (15+j)) = true := by decide
#print axioms cut5
theorem cut6 : (List.range 3).all (fun j => excludes (18+j)) = true := by decide
#print axioms cut6
theorem cut7 : (List.range 3).all (fun j => excludes (21+j)) = true := by decide
#print axioms cut7
theorem cut8 : (List.range 3).all (fun j => excludes (24+j)) = true := by decide
#print axioms cut8
theorem cut9 : (List.range 3).all (fun j => excludes (27+j)) = true := by decide
#print axioms cut9
theorem cut10 : (List.range 3).all (fun j => excludes (30+j)) = true := by decide
#print axioms cut10

end Walk45
