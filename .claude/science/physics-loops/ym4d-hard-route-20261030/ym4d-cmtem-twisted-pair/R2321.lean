/-! Finite checks for row 2321. A raw field is a six-bit delta function in
lexicographic plane order (01, 02, 03, 12, 13, 23). The two transfer frames
are read from their ordered axes. All arithmetic here is exact. -/

namespace R2321

set_option maxRecDepth 16000
set_option maxHeartbeats 12000000

private def bit (n j : Nat) : Nat := (n / 2^j) % 2

private def plane (n a b : Nat) : Nat :=
  let i := min a b
  let j := max a b
  let place := if i == 0 then j - 1 else if i == 1 then j + 1 else 5
  bit n place

private def frame (n t a b c : Nat) : Nat × Nat :=
  (plane n t a + 2 * plane n t b + 4 * plane n t c,
   plane n b c + 2 * plane n c a + 4 * plane n a b)

private def sign (parity : Nat) : Int := if parity % 2 == 0 then 1 else -1

private def charSign (c k : Nat) : Int :=
  sign (bit c 0 * bit k 0 + bit c 1 * bit k 1 + bit c 2 * bit k 2)

private def crossedCoefficient (electric magnetic newK newM : Nat) : Int :=
  if bit magnetic 0 != bit newM 0 then 0 else
    let clock := sign (bit electric 1 * bit newM 2 + bit electric 2 * bit newM 1)
    let seam := 2 * bit magnetic 2 + 4 * bit magnetic 1
    (([0, 1, 2, 3] : List Nat).map (fun transverse =>
      let newChar := bit electric 0 + 2 * transverse
      clock * charSign newChar seam * charSign newChar newK)).sum

/- Coefficients are multiplied by 32. On a raw delta only one magnetic
background contributes. This tests all 64 old projections on all 64 deltas,
including the signed as well as both unsigned normal slices. -/
theorem raw_projector_exchange :
    (List.range 64).all (fun raw =>
      let (oldK, oldM) := frame raw 0 1 2 3
      let (newK, newM) := frame raw 1 0 2 3
      (List.range 8).all (fun electric =>
        (List.range 8).all (fun magnetic =>
          decide (crossedCoefficient electric magnetic newK newM =
            (if magnetic == oldM then 4 * charSign electric oldK else 0))))) = true := by
  decide
#print axioms raw_projector_exchange

theorem normal_slice_counts :
    ((List.range 8).filter (fun n => bit n 0 == 0)).length ^ 2 = 16 ∧
    ((List.range 8).filter (fun n => bit n 0 == 1)).length ^ 2 = 16 ∧
    3 + 3 + 1 = 7 := by decide
#print axioms normal_slice_counts

theorem budget_margin :
    5041 + 2647 = 7688 ∧ 7 * 5041 = 35287 ∧
    35287 < 31 * 2647 ∧ 35287 < 256 * 2647 ∧
    5041 * (256 + 7) < 7688 * 256 := by decide
#print axioms budget_margin

private def signMeanNumerator (mask : Nat) : Int :=
  (([0, 1, 2, 3] : List Nat).map (charSign mask)).sum

/- A sign squared has mask zero, and the product of two distinct signs
has mask three. Subtract the squared mean, in common denominator 16. -/
theorem projected_sign_norms :
    (16 : Int) - signMeanNumerator 0 ^ 2 = 0 ∧
    (16 : Int) - signMeanNumerator 3 ^ 2 = 16 := by decide
#print axioms projected_sign_norms

theorem unordered_sheet_pairs :
    ((List.range 64).map (fun a =>
      ((List.range 64).filter (fun b => a < b)).length)).sum = 2016 ∧
    64 * 63 = 2 * 2016 ∧
    2 * 31 * 7688 < 63 * 7688 - 6 := by decide
#print axioms unordered_sheet_pairs

/- The eight signed coordinate units have the same quadratic moments as
Haar measure on the unit quaternions. These are eight times the moments. -/
private def unitCoordinate (vertex axis : Nat) : Int :=
  if vertex / 2 == axis then sign vertex else 0

theorem quaternion_second_moments :
    (List.range 4).all (fun i => (List.range 4).all (fun j =>
      decide (((List.range 8).map (fun v =>
        unitCoordinate v i * unitCoordinate v j)).sum =
          (if i == j then (2 : Int) else 0)))) = true := by decide
#print axioms quaternion_second_moments

theorem local_link_counts :
    1 + 4 * (4 - 1) = 13 ∧ 2 * 13 + 4 = 30 ∧
    4 * (6 - 1) = 20 ∧ 4 * 20 = 80 ∧ 6 * 2^3 = 48 := by decide
#print axioms local_link_counts

theorem winding_bound_constants :
    2 * 30 ≤ 2^20 ∧ 2 * 4^4 = 2^9 ∧
    16 * 2 * 2 = 64 ∧ 64 * 48 ≤ 2^12 ∧ 2 * 80 ≤ 2^8 ∧
    5^2 ≤ 2 * 4^2 := by decide
#print axioms winding_bound_constants

theorem uniform_window_margin :
    2 * (20 - 8) = 24 ∧ 4 * 20 + 9 + 2 = 91 ∧
    24 * 4 = 91 + 5 ∧ 5 * 4 = 12 + 8 ∧ 2^8 = 256 := by decide
#print axioms uniform_window_margin

end R2321
