import WilsonBandWitness

/-!
A static comparison on the two disjoint groups of layers.
The right side need only control the overlap of the mark with
observables which can be approximated by the other group.
-/
noncomputable section
open MeasureTheory YangMills.Wilson StressCharge
namespace ObliqueWilson.Wave.Band
open Fold

variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (d : Depth N) (ct : Continuous G.normalizedRealTrace) (β : ℝ)
  [IsProbabilityMeasure (law G N β)] (s : SymmTrace G)

def price (r : ℕ → ℕ) (k : ℕ) (B : ℝ) : Prop :=
  let q := (square (law G N β)).q
  ∀ g h : Obs G N, Kept d (mask r k 0) g → Kept d (mask r k 1) h →
    antisymmetric g → antisymmetric h →
    R k^2 * q (g-h) < 1024 * q g → readout β g ^ 2 ≤ B * q g

include ct in
theorem inner {r : ℕ → ℕ} (inc : StrictMono r) {k : ℕ}
    {g : Obs G N} (hg : Kept d (mask r k 0) g) :
    readout β g ^ 2 ≤ powerAt d β G (r 0) * (square (law G N β)).q g := by
  rw [read_inner d ct β inc hg]
  let f := probe d ct β (r 0)
  have a : powerAt d β G (r 0) = test (law G N β) f f := by
    change (∫ U, f U ^ 2 ∂law G N β) = ∫ U, f U * f U ∂law G N β
    simp only [sq]
  rw [a]
  exact Orbit.cs β f g

include ct in
theorem upper {r : ℕ → ℕ} (inc : StrictMono r) (k : ℕ) :
    price (G := G) d β r k (powerAt d β G (r 0)) := by
  intro g _ hg _ _ _ _
  exact inner d ct β inc hg

include ct s in
theorem alternative {r : ℕ → ℕ} (inc : StrictMono r) (a : 2 < r 0)
    {k z : ℕ} (far : r (2*2^k) ≤ z) {B : ℝ} (bound : price (G := G) d β r k B) :
    powerAt d β G z ≤ B ∨ 1024 * powerAt d β G z ≤ powerAt d β G (r 0) := by
  let p := powerAt d β G z
  let q := (square (law G N β)).q
  have nn := power_nn d β G (r 0)
  by_cases pos : 0 < p
  · obtain ⟨g,h,kg,kh,e,b,_,l,odd⟩ := witness d ct β inc a far
    obtain ⟨og,oh⟩ := odd s
    by_cases small : R k^2 * q (g-h) < 1024 * q g
    · left
      have c := bound g h kg kh og oh small
      rw [e] at c
      have bp : 0 ≤ B := by
        by_contra! lt
        exact (not_lt_of_ge c) (lt_of_le_of_lt
          (mul_nonpos_of_nonpos_of_nonneg lt.le ((square _).pos g)) (sq_pos_of_pos pos))
      exact le_of_mul_le_mul_right (by rw [← sq]; exact c.trans (mul_le_mul_of_nonneg_left b bp)) pos
    · right
      have t := inner d ct β inc kg
      rw [e] at t
      have x : 1024 * q g ≤ p := (le_of_not_gt small).trans l
      apply le_of_mul_le_mul_right _ pos
      unfold p q at *
      linarith only [t,mul_le_mul_of_nonneg_left x nn]
  · exact Or.inr (by change 1024 * p ≤ _; linarith only [nn,not_lt.mp pos])

include ct s in
theorem step {r : ℕ → ℕ} (inc : StrictMono r) (a : 2 < r 0)
    {k z : ℕ} (far : r (2*2^k) ≤ z) {B : ℝ} (bp : 0 ≤ B)
    (bound : price (G := G) d β r k B) :
    powerAt d β G z ≤ B + powerAt d β G (r 0) / 1024 := by
  rcases alternative d ct β s inc a far bound with h|h <;>
    linarith only [h,bp,power_nn d β G (r 0)]

#print axioms inner
#print axioms upper
#print axioms alternative
#print axioms step
end ObliqueWilson.Wave.Band
