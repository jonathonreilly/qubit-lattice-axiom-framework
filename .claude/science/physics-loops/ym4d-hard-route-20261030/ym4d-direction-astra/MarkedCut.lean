import Mathlib

/-! Exact algebra for FINISH row 1968. The marked Wilson transfer and the
    infinite-cutoff arguments are the hand proofs in the companion note. -/

namespace MarkedCut

noncomputable section

structure QuaternionCoords where
  re : ℝ
  x : ℝ
  y : ℝ
  z : ℝ

def multiply (a b : QuaternionCoords) : QuaternionCoords :=
  ⟨a.re * b.re - a.x * b.x - a.y * b.y - a.z * b.z,
   a.re * b.x + a.x * b.re + a.y * b.z - a.z * b.y,
   a.re * b.y + a.y * b.re + a.z * b.x - a.x * b.z,
   a.re * b.z + a.z * b.re + a.x * b.y - a.y * b.x⟩

def orient (s : ℝ) (a : QuaternionCoords) : QuaternionCoords :=
  ⟨a.re, s * a.x, s * a.y, s * a.z⟩

def traceThree (a b c : QuaternionCoords) : ℝ :=
  2 * (multiply (multiply a b) c).re

def imagDet (a b c : QuaternionCoords) : ℝ :=
  a.x * (b.y * c.z - b.z * c.y) + a.y * (b.z * c.x - b.x * c.z)
    + a.z * (b.x * c.y - b.y * c.x)

theorem orderDifference (a b c : QuaternionCoords) (s t : ℝ) :
    traceThree a (orient s b) (orient t c) -
      traceThree a (orient t c) (orient s b) = -4 * s * t * imagDet a b c := by
  simp only [traceThree, orient, multiply, imagDet]
  ring

theorem splitOrderPair (a b u v : ℝ) :
    (a + u) * (b + v) + (a - u) * (b - v) = 2 * a * b + 2 * u * v := by
  ring

def oddPairKernel (s left right : ℝ) : ℝ :=
  2 * (2 * s * left) * (2 * s * right)

theorem chiralCoefficient (left right : ℝ) :
    oddPairKernel 1 left right + oddPairKernel (-1) left right +
      oddPairKernel (-1) left right + oddPairKernel 1 left right = 32 * left * right := by
  unfold oddPairKernel
  ring

theorem fourEndVarianceNumerator (a b c : ℝ) :
    2 * ((a * b - c ^ 2) +
      ((a + 2 * c + b) * a - (a + c) ^ 2) +
      ((a + 2 * c + b) * b - (b + c) ^ 2)) = 6 * (a * b - c ^ 2) := by
  ring

/-- The finite weighted sum in the low-energy estimate (13a). -/
theorem bandLeakage {ι : Type*} (band : Finset ι) (weight leak error : ι → ℝ)
    (δ ε : ℝ) (hδ : 0 ≤ δ)
    (hweight : ∀ i ∈ band, 0 ≤ weight i) (hmass : band.sum weight ≤ 1)
    (hpoint : ∀ i ∈ band, leak i ≤ δ + error i)
    (herr : band.sum (fun i => weight i * error i) ≤ ε) :
    band.sum (fun i => weight i * leak i) ≤ δ + ε := by
  calc
    _ ≤ band.sum (fun i => weight i * (δ + error i)) :=
      Finset.sum_le_sum fun i hi => mul_le_mul_of_nonneg_left (hpoint i hi) (hweight i hi)
    _ = band.sum weight * δ + band.sum (fun i => weight i * error i) := by
      simp only [mul_add, Finset.sum_add_distrib, Finset.sum_mul]
    _ ≤ 1 * δ + ε := add_le_add (mul_le_mul_of_nonneg_right hmass hδ) herr
    _ = δ + ε := by rw [one_mul]

theorem rationalArctanBudget :
    (47 : ℚ) / 60 < 1 / 2 - 1 / 24 + 1 / 160 - 1 / 896 + (1 / 3 - 1 / 81) := by
  norm_num

theorem spatialExponentBudget : (88 : ℚ) < 9 * (47 / 15) ^ 2 := by
  norm_num

theorem purityBudget : (457 : ℚ) / 625 < (99 / 100) ^ 2 * (3 / 4) := by
  norm_num

#print axioms orderDifference
#print axioms splitOrderPair
#print axioms chiralCoefficient
#print axioms fourEndVarianceNumerator
#print axioms bandLeakage
#print axioms rationalArctanBudget
#print axioms spatialExponentBudget
#print axioms purityBudget

end

end MarkedCut
