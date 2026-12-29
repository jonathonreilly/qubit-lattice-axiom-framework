import Mathlib

/-! From a conditional four-point bound on the good part to a
quadratic form comparison for all states. -/
open MeasureTheory
namespace Collective
noncomputable section

theorem averageRatio {X : Type*} [MeasurableSpace X] (μ : Measure X)
    {a b : X → ℝ} (ia : Integrable a μ) (ib : Integrable b μ)
    {A B : ℝ} (h : ∀ x, A * a x ≤ B * b x) :
    A * (∫ x, a x ∂μ) ≤ B * (∫ x, b x ∂μ) := by
  rw [← integral_const_mul, ← integral_const_mul]
  exact integral_mono (ia.const_mul _) (ib.const_mul _) h

/-- Z is the full normalizer. l and r are the two unnormalized marginals.
No assumption that the two base measures coincide. -/
theorem densityRatio {X Y : Type*} [MeasurableSpace X] [MeasurableSpace Y]
    (μ : Measure X) (ν : Measure Y)
    (K : X → Y → ℝ) (l : X → ℝ) (r : Y → ℝ) {Z ε : ℝ} (he : 0 ≤ ε)
    (row : ∀ x, Integrable (K x) ν) (col : ∀ y, Integrable (fun x => K x y) μ)
    (left : ∀ x, (∫ y, K x y ∂ν) = l x)
    (right : ∀ y, (∫ x, K x y ∂μ) = r y)
    (il : Integrable l μ) (mass : (∫ x, l x ∂μ) = Z)
    (cross : ∀ x u y v, K x y * K u v ≤ (1+ε)*K x v * K u y)
    (x : X) (y : Y) :
    |K x y * Z - l x * r y| ≤ ε * (l x * r y) := by
  have a (u : X) : K x y * l u ≤ ((1+ε)*l x) * K u y := by
    have p := averageRatio ν (row u) (row x) (A := K x y) (B := (1+ε)*K u y)
      (fun v => by linarith only [cross x u y v])
    rw [left, left] at p
    linarith
  have b (u : X) : l x * K u y ≤ ((1+ε)*K x y) * l u := by
    have p := averageRatio ν (row x) (row u) (A := K u y) (B := (1+ε)*K x y)
      (fun v => by linarith only [cross x u v y])
    rw [left, left] at p
    linarith
  have m := averageRatio μ il (col y) a
  have n := averageRatio μ (col y) il b
  rw [mass, right] at m n
  rw [abs_le]
  constructor
  · rcases le_total (K x y * Z) (l x * r y) with d | d
    · linarith [mul_le_mul_of_nonneg_left d he]
    · linarith
  · linarith

/-- On a good exterior, ρ is the density of the two ends against
the product of their own marginals. This space may also integrate over
good exteriors. F and H may have either sign. -/
theorem productError {X : Type*} [MeasurableSpace X] (μ : Measure X)
    (ρ F H : X → ℝ) {ε : ℝ} (he : 0 ≤ ε)
    (e : ∀ x, |ρ x-1| ≤ ε)
    (ij : Integrable (fun x => ρ x * (F x*H x)) μ)
    (ip : Integrable (fun x => F x*H x) μ)
    (if2 : Integrable (fun x => (F x)^2) μ)
    (ih2 : Integrable (fun x => (H x)^2) μ) :
    |(∫ x, ρ x*(F x*H x) ∂μ) - (∫ x, F x*H x ∂μ)| ≤
      ε/2 * ((∫ x, (F x)^2 ∂μ) + (∫ x, (H x)^2 ∂μ)) := by
  rw [← integral_sub ij ip, ← integral_add if2 ih2, ← integral_const_mul]
  refine (abs_integral_le_integral_abs).trans ?_
  refine integral_mono (ij.sub ip).abs ((if2.add ih2).const_mul _) ?_
  intro x
  change |ρ x*(F x*H x) - F x*H x| ≤ ε/2 * ((F x)^2 + (H x)^2)
  rw [← sub_one_mul, abs_mul]
  have s : |F x * H x| ≤ ((F x)^2 + (H x)^2)/2 := by
    rw [abs_le]
    constructor <;> nlinarith [sq_nonneg (F x-H x), sq_nonneg (F x+H x)]
  exact (mul_le_mul (e x) s (abs_nonneg _) he).trans_eq (by ring)

/-- U is the true endpoint pairing, M the pairing of the conditional
means on good exteriors only, and bad the pairing on the complement.
The second conclusion keeps the cost of changing the retained mean. -/
theorem loss {U M bad N L R change ε δ : ℝ}
    (good : |(U-bad) - M| ≤ ε*N) (exceptional : |bad| ≤ δ*N)
    (ident : change = L + R - 2*M) :
    |U - M| ≤ (ε+δ)*N ∧
      (N-L + (N-R) + change)/2 ≤ (N-U)+(ε+δ)*N := by
  rw [abs_le] at good exceptional
  constructor
  · rw [abs_le]
    constructor <;> linarith
  · linarith

#print axioms averageRatio
#print axioms densityRatio
#print axioms productError
#print axioms loss
end
end Collective
