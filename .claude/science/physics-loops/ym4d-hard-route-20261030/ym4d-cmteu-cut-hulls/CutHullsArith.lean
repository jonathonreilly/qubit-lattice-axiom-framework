-- Row 2349. Integer sublemmas for the hand proof in .claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteu-cut-hulls.md.
-- In the designated Mini replay folder run
-- ~/.elan/bin/lean -j1 -M 4000 CutHullsArith.lean
set_option maxRecDepth 8192

namespace CutHullsArith

-- The release's offsetFromCentre, written over the integers.
def centeredOffset (side coord : Int) : Int :=
  (coord + (side - 1) / 2) % side - (side - 1) / 2

theorem periodic_face_example :
    let side : Int := 2 ^ 40 + 1
    let circumference := 8 * side
    centeredOffset side (circumference - 1) = -1 ∧
      centeredOffset side circumference = 0 ∧
      centeredOffset side (circumference + 1) = 1 ∧
      centeredOffset side (-1) = -1 := by
  decide
#print axioms periodic_face_example

theorem half_width (u : Int) (lower : 16384 ≤ 2 * u + 1) (upper : 2 * u + 1 < 32768) :
    8192 ≤ u ∧ u ≤ 16383 := by omega
#print axioms half_width

-- A retained point at zero with both adjacent sites deleted.
theorem corridor_step (s : Int) (sign : s = 1 ∨ s = -1) :
    ∃ h : Int, 0 ≤ s * h ∧ -1 ≤ h ∧ h ≤ 1 ∧ (h = -1 ∨ h = 1) := by
  cases sign with
  | inl h =>
    subst s
    exact ⟨1, by decide⟩
  | inr h =>
    subst s
    exact ⟨-1, by decide⟩
#print axioms corridor_step

theorem farther_change (r radius spacing side d : Nat)
    (large : 8 ≤ radius) (separate : 16 * radius < spacing) (aligned : spacing ≤ side)
    (far : spacing ≤ 2 * d) (torus : 2 * d ≤ side) (range_le : r ≤ radius) :
    d / 2 + radius < d ∧ 2 * (d / 2) + 2 < side ∧ r ≤ 64 * (d / 2) := by omega
#print axioms farther_change

theorem outside_near_set (r d side : Nat) (large : 65536 ≤ r)
    (outside : r ≤ 4 * d) (torus : 2 * d ≤ side) :
    r ≤ 64 * (d / 2) ∧ d / 2 < d ∧ 2 * (d / 2) + 2 < side := by omega
#print axioms outside_near_set

theorem two_endpoint_costs (r edges : Nat) :
    4 * r + (9 * r) * edges + 4 * r + r = (9 * r) * (edges + 1) := by
  rw [Nat.mul_succ]
  omega
#print axioms two_endpoint_costs

theorem assigned_centers (r spacing : Nat) (wide : 32 * r ≤ spacing) :
    2 * (spacing / 8 + 4 * r) ≤ spacing / 2 := by omega
#print axioms assigned_centers

theorem first_chain_tail_radius (r : Nat) (large : 64 ≤ r) :
    r - 1 ≤ 64 * ((r + 62) / 64) ∧ 32 * ((r + 62) / 64) ≤ r := by omega
#print axioms first_chain_tail_radius

theorem constants_in_the_bounds :
    (129 * 9) ^ 4 + 10 ^ 4 + 9 ^ 4 + 8 * 19 ≤ (2 : Nat) ^ 50 ∧
      (2 : Nat) ^ 50 ≤ ((2 : Nat) ^ 16) ^ 4 ∧
      15 * 4096 = (120 : Nat) * (16 * 32) ∧
      2 * (4 - 1) = (6 : Nat) := by decide
#print axioms constants_in_the_bounds

end CutHullsArith
