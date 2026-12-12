-- Supplement to Walk85.Falsifier85. Core-only closed arithmetic, to be replayed.
-- The coefficients are the printed inputs of row 2169, SheetChecks.bounds.
namespace Walk85Check

set_option maxRecDepth 4000
set_option maxHeartbeats 2000000

def shortCounts : List (Nat × Nat) :=
  [(6,4), (10,60), (12,256), (14,4107), (16,78368), (18,2766060),
   (20,81092480), (22,2191162615), (24,55748854576),
   (26,1556595577334), (28,67644649055070),
   (30,5463279212402040), (32,548770771551315392)]

-- At R=2040/9889, R/z=8500/9889. For each even split A, store
-- 12*[sum_{F<A} N_F R^F + (33282/296875)(R/z)^A] on one denominator.
def denom : Nat := 296875 * 9889^34

def priceNum (cut : Nat) : Nat :=
  let short := shortCounts.foldl (fun s p =>
    if p.1 < cut then s + p.2 * 2040^p.1 * 9889^(34-p.1) else s) 0
  12 * (296875*short + 33282 * 8500^cut * 9889^(34-cut))

theorem bestSplit :
    (List.range 11).all (fun i => decide (priceNum 34 < priceNum (12+2*i))) = true := by
  decide

theorem baseline :
    12772130 * denom < 10^9 * priceNum 34 ∧
    10^9 * priceNum 34 < 12772131 * denom := by decide

theorem previousPole :
    8004241 * 500000 = 40008810 * 100027 + 159262130 := by decide

#print axioms bestSplit
#print axioms baseline
#print axioms previousPole

end Walk85Check
