import Init

/- Row 2055. Endpoint and uniform integer arithmetic for the written
   marked-return and angular projection proofs. -/
namespace CalibratedDrift

/-- The same lattice times work for every positive integer slab length. -/
theorem physicalTimes (b : Nat) :
    (2 ^ 16 * b) / 512 = 128 * b ∧
    2 * (32 * b) = 64 * b ∧ 128 * b - 64 * b = 64 * b := by
  change (65536 * b) / 512 = 128 * b ∧ _
  omega

/-- The return count contains three tangents on each of three link types. -/
theorem thermalBudget :
    4 * (1 / 4 : Rat) ^ 2 = 1 / 4 ∧
    (3 / 2 : Rat) ^ 2 < 3 ∧ 3 < (2 : Rat) ^ 2 ∧
    (9 : Rat) * (2 ^ 16) ^ 3 * (1 / 2) ^ 64 = 9 / 65536 ∧
    (9 / 65536 : Rat) / (1 - 9 / 65536) = 9 / 65527 ∧
    (9 / 65527 : Rat) < 1 ∧ (1 / 2 : Rat) ^ 64 < 1 / 6 ∧
    (36 / 49 : Rat) > 457 / 625 := by decide +kernel

/-- All positive sizes obey the dyadic exponent bound in (12). -/
theorem angularExponent (s : Nat) (hs : 0 < s) :
    2048 * s + 5 ≤ 4096 * s ∧ 72 * s ≤ 2048 * s ∧
    36 + 52 * s ≤ 88 * s ∧ 13 * (36 + 52 * s) ≤ 2048 * s := by
  omega

/-- The Taylor remainder starts after the retained degree. -/
theorem projectionConstants :
    (1 / 6 : Rat) / (1 - 1 / 6) = 1 / 5 ∧
    25 + 11 = (36 : Nat) ∧ 2 + 1 + 1 + 48 = (52 : Nat) ∧
    (1 / 4 : Rat) / (1 - 1 / 4) = 1 / 3 ∧
    (16 / 2048 : Rat) = 1 / 128 := by decide +kernel

/-- A strict reserve on the grid and a residual at every output link. -/
theorem fluxReserve :
    (6 / 2 ^ 14 : Rat) ≤ 1 ∧ (96 / 2 ^ 14 : Rat) ≤ 1 / 64 ∧
    (36 / 2 ^ 15 : Rat) ≤ 1 / 256 ∧ 2 * (1 / 256 : Rat) + 1 / 256 < 1 / 64 ∧
    2 * (1 / 64 : Rat) + 1 / 64 < 1 / 16 ∧
    2 * (1 / 16 : Rat) + 1 / 128 = 17 / 128 ∧
    (17 / 128 : Rat) < 1 / 4 := by decide +kernel

/-- Four-dimensional spherical Haar moments, with half-degrees as inputs. -/
def oddProduct : Nat → Nat
  | 0 => 1
  | n + 1 => (2 * n + 1) * oddProduct n

def momentNumerator : List Nat → Nat
  | [] => 1
  | a :: rest => oddProduct a * momentNumerator rest

def radialDenominator : Nat → Nat
  | 0 => 1
  | n + 1 => (2 * n + 4) * radialDenominator n

def haarEvenMoment (a b c d : Nat) : Rat :=
  (momentNumerator [a,b,c,d] : Rat) / radialDenominator (a + b + c + d)

/-- Numerator of the Euclidean Laplacian integrated at the next lower degree. -/
def laplaceNumerator : List Nat → Nat
  | [] => 0
  | a :: rest =>
    2 * a * (2 * a - 1) * oddProduct (a - 1) * momentNumerator rest
      + oddProduct a * laplaceNumerator rest

private theorem oddStep (a : Nat) :
    2 * a * (2 * a - 1) * oddProduct (a - 1) = 2 * a * oddProduct a := by
  cases a with
  | zero => rfl
  | succ n =>
    have h : 2 * (n + 1) - 1 = 2 * n + 1 := by omega
    rw [h, Nat.succ_sub_one, oddProduct, Nat.mul_assoc]

/-- The closed numerator satisfies the moment recurrence at every even degree.
    The sphere identity that gives this recurrence is proved in the note. -/
theorem sphericalMomentRecurrence (powers : List Nat) :
    laplaceNumerator powers = 2 * powers.sum * momentNumerator powers := by
  induction powers with
  | nil => rfl
  | cons a rest ih =>
    simp only [laplaceNumerator, oddStep, ih, List.sum_cons, momentNumerator]
    rw [Nat.mul_add, Nat.add_mul]
    ac_rfl

theorem sphericalMomentValues :
    haarEvenMoment 1 0 0 0 = 1 / 4 ∧ haarEvenMoment 2 0 0 0 = 1 / 8 ∧
    haarEvenMoment 1 1 0 0 = 1 / 24 ∧ haarEvenMoment 1 1 1 1 = 1 / 1920 :=
  by decide +kernel

theorem compressedTraceAndComparator :
    (3 / 2 : Rat) / (1 - 2 * (1 / 8)) = 2 ∧
    2 / (16 : Rat) = 1 / 8 ∧ (7 / 8 : Rat) > 1 / 4 ∧
    (1 / 4 : Rat) ^ 128 < 1 / 6 :=
  by decide +kernel

/-- A generic rational version of the absorption in (2), cross-multiplied.
    The analytic application to real traces is the inequality in the text. -/
theorem absorb (x y g h : Nat) (hg : 0 < g) (hsmall : 2 * g ≤ h)
    (hreturn : h * x ≤ g * (x + y)) : x ≤ y := by
  have bound := Nat.le_trans (Nat.mul_le_mul_right x hsmall) hreturn
  rw [Nat.mul_add] at bound
  have twice : 2 * g * x = g * x + g * x := by
    rw [Nat.mul_assoc, Nat.two_mul]
  rw [twice] at bound
  have hxy : g * x ≤ g * y := by omega
  exact Nat.le_of_mul_le_mul_left hxy hg

#print axioms physicalTimes
#print axioms thermalBudget
#print axioms angularExponent
#print axioms projectionConstants
#print axioms fluxReserve
#print axioms sphericalMomentRecurrence
#print axioms sphericalMomentValues
#print axioms compressedTraceAndComparator
#print axioms absorb

end CalibratedDrift
