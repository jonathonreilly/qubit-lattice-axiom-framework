import Init

set_option autoImplicit false

namespace SiteDilutionSign

-- The recurrence is an input from the written Haar calculation.
private def haarMoment (j : Nat) : Rat :=
  match j with
  | 0 => 1
  | k + 1 => haarMoment k * ((2 * k + 1 : Nat) : Rat) / ((2 * k + 4 : Nat) : Rat)

theorem haarChecks : haarMoment 1 = 1 / 4 ∧ haarMoment 5 = 21 / 512 := by
  decide +kernel

private def capSite (height x y t : Nat) : Bool :=
  decide (x < 3 ∧ y < 3 ∧ t ≤ height) && (x != 1 || y != 1 || t == height)

private def square (a b c d : Bool) : Nat := if a && b && c && d then 1 else 0

private def facesAt (height x y t : Nat) : Nat :=
  let v := capSite height
  let xy := square (v x y t) (v (x+1) y t) (v x (y+1) t) (v (x+1) (y+1) t)
  let xt := square (v x y t) (v (x+1) y t) (v x y (t+1)) (v (x+1) y (t+1))
  let yt := square (v x y t) (v x (y+1) t) (v x y (t+1)) (v x (y+1) (t+1))
  xy + xt + yt

private def capFaces (height : Nat) : Nat :=
  ((List.range (height+1)).map (fun (t : Nat) =>
    ((List.range 3).map (fun (x : Nat) =>
      ((List.range 3).map (fun (y : Nat) => facesAt height x y t)).sum)).sum)).sum

theorem inducedDiskCounts : capFaces 1 = 12 ∧ capFaces 2 = 20 := by
  decide +kernel

-- Two rational comparisons for the annulus min-max bound of row 2146.
theorem windingLowerMargin :
    1 + ((1 : Rat) / 4)^4 * (1 + 3 / 24) + 10 * ((1 : Rat) / 24)^4 < 201 / 200 ∧
    ((29 : Rat) / 125)^4 * ((201 : Rat) / 200)^2 <
      ((6 : Rat) / 25)^4 * (1 + 3 * (6 / 25) * (8 / 49) - 4 * ((49 : Rat) / 204)^2) := by
  decide +kernel

-- These are the rational comparisons in the analytic log contrast estimate.
theorem contrastMargin :
    (25 : Rat) / 36 < 3 / 4 ∧ (9 : Rat) / (1 - 1 / 36) < 10 ∧
    10 * ((3 : Rat) / 4)^8 - 8 * ((3 : Rat) / 4)^2 + (500 / 3) * ((1 : Rat) / 4)^8
      < -(3 / 2 : Rat) := by
  decide +kernel

-- This comparison uses the hand lower bound on the first Wilson eigenvalue.
theorem wideScreenMargin : 4 < 4 * ((5 : Rat)^12)^2 * ((6 : Rat) / 25)^24 := by
  decide +kernel

end SiteDilutionSign

#print axioms SiteDilutionSign.haarChecks
#print axioms SiteDilutionSign.inducedDiskCounts
#print axioms SiteDilutionSign.windingLowerMargin
#print axioms SiteDilutionSign.contrastMargin
#print axioms SiteDilutionSign.wideScreenMargin
