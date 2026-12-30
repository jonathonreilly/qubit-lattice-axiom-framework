import WilsonSandwich
import WilsonWeakest

/-!
Discount the positive transition B=PQP by a fraction of the
squared overlap at the current step. The remaining product is a
continuous observable. All tests below are under the Wilson law.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Wave
open Fold
variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (d : Depth N) (ct : Continuous G.normalizedRealTrace) (β : ℝ)
namespace Orbit
variable (symm : SymmTrace G)
variable (K : ℕ → Bool) (b : ℕ)

def gate (j : ℕ) : Obs G N :=
  let a := weakest d ct β symm K b (2*(j+2)+1)
  1 - (1/256:ℝ) • (a*a)

theorem gate_range (j : ℕ) :
    0 ≤ gate d ct β symm K b j ∧ gate d ct β symm K b j ≤ 1 := by
  have u (i : ℕ) (U : Field G N) : margin d β K b i U ≤ 1 := by
    induction i with
    | zero => exact le_rfl
    | succ i ih => exact (min_le_left _ _).trans ih
  constructor
  · intro U
    let a := margin d β K b (2*(j+2)+1) U
    have h : a^2 ≤ 1^2 := pow_le_pow_left₀ (margin_pos d ct β symm K b _ U).le (u _ _) 2
    change 0 ≤ 1 - (1/256:ℝ) * (a*a)
    linarith only [h]
  intro U
  exact sub_le_self (1:ℝ) (mul_nonneg (by norm_num : (0:ℝ) ≤ 1/256) (mul_self_nonneg _))

def survive : ℕ → ℕ → Obs G N
  | _, 0 => 1
  | j, n+1 => gate d ct β symm K b j * compress d ct β b 1 (survive (j+1) n)

theorem survives (j n : ℕ) :
    0 ≤ survive d ct β symm K b j n ∧ survive d ct β symm K b j n ≤ 1 := by
  induction n generalizing j with
  | zero =>
    rw [survive]
    exact ⟨fun U => zero_le_one,le_rfl⟩
  | succ n ih =>
    rw [survive]
    have a := compress_mono d ct β b 1 (ih (j+1)).1
    have l := compress_mono d ct β b 1 (ih (j+1)).2
    rw [map_zero] at a
    rw [compress_one] at l
    obtain ⟨p,q⟩ := gate_range d ct β symm K b j
    constructor
    · exact fun U => mul_nonneg (p U) (a U)
    · intro U
      exact (mul_le_mul (q U) (l U) (a U) (show (0:ℝ) ≤ 1 by norm_num)).trans (one_mul _).le

variable [IsProbabilityMeasure (law G N β)]

def carried (j n : ℕ) :=
  let g := evolve d ct β b j
  test (law G N β) (g*g) (survive d ct β symm K b j n)

def unmarked (j n : ℕ) :=
  let f := source d ct β b
  test (law G N β) (f*f) (compress d ct β b j (survive d ct β symm K b j n))

variable {K b} (h : Grid K b)
include h

theorem discount (j n : ℕ) :
    carried d ct β symm K b (j+1) n ≤ carried d ct β symm K b j (n+1) +
      (corr d ct β b (2*j) - corr d ct β b (2*(j+1)))/32 := by
  let μ := law G N β
  let g := evolve d ct β b j
  let v := survive d ct β symm K b (j+1) n
  let B := compress d ct β b 1
  let a := weakest d ct β symm K b (2*(j+2)+1)
  let u := gate d ct β symm K b j
  have e : evolve d ct β b (j+1) = B g := by
    unfold B g
    rw [compress,pow_one,Module.End.mul_apply,fixed d ct β (evolve_even d ct β h.pos j)]
    simp only [evolve,pow_succ',Module.End.mul_apply]
  have l : test μ (B g * B g) v ≤ test μ (g*g) (B v) := by
    rw [← compress_adj d ct β b 1]
    apply integral_mono (mul_int μ _ _) (mul_int μ _ _)
    exact fun U => mul_le_mul_of_nonneg_left (compress_sq d ct β b 1 g U)
      ((survives d ct β symm K b (j+1) n).1 U)
  have up : B v ≤ 1 := by
    have c := compress_mono d ct β b 1 (survives d ct β symm K b (j+1) n).2
    rwa [compress_one] at c
  have p : test μ (g*g) (B v - u * B v) ≤
      (1/256:ℝ) * test μ (a*a*g) g := by
    rw [← smul_eq_mul (1/256:ℝ),← map_smul]
    apply integral_mono (mul_int μ _ _) (mul_int μ _ _)
    intro U
    change (B v U - (1 - 1/256 * (a U*a U)) * B v U) * (g U*g U) ≤
      (1/256 * g U) * (a U*a U*g U)
    linarith only [mul_le_mul_of_nonneg_right
      (show B v U ≤ 1 from up U) (sq_nonneg (a U * g U))]
  rw [map_sub] at p
  have c := step d ct β h symm j
  dsimp only at c
  simp only [carried,e]
  rw [show survive d ct β symm K b j (n+1) = u * B v from rfl]
  change test μ (B g * B g) v ≤ test μ (g*g) (u * B v) + _
  linarith only [p,c,l]

theorem block_loss (j n : ℕ) :
    corr d ct β b (2*(j+n)) ≤ carried d ct β symm K b j n +
      (corr d ct β b (2*j) - corr d ct β b (2*(j+n)))/32 := by
  induction n generalizing j with
  | zero =>
    have e : carried d ct β symm K b j 0 = corr d ct β b (2*j) := by
      rw [two_mul,← corr_pair d ct β b h.pos]
      let g := evolve d ct β b j
      change (∫ U, 1 * (g U * g U) ∂law G N β) = ∫ U, g U * g U ∂law G N β
      simp
    simp [e]
  | succ n ih =>
    rw [show j+(n+1) = j+1+n by omega]
    linarith only [ih (j+1),discount d ct β symm h j n]

theorem block_bound (j n : ℕ) :
    corr d ct β b (2*(j+n)) ≤ unmarked d ct β symm K b j n + corr d ct β b (2*j)/32 := by
  let f := source d ct β b
  let C := compress d ct β b j
  have eq : evolve d ct β b j = C f := by
    unfold C f
    rw [compress,Module.End.mul_apply,fixed d ct β (source_even d ct β h.pos)]
    rfl
  have l : carried d ct β symm K b j n ≤ unmarked d ct β symm K b j n := by
    simp only [carried,unmarked,eq]
    rw [← compress_adj d ct β b j]
    apply integral_mono (mul_int _ _ _) (mul_int _ _ _)
    exact fun U => mul_le_mul_of_nonneg_left (compress_sq d ct β b j f U)
      ((survives d ct β symm K b j n).1 U)
  linarith only [block_loss d ct β symm h j n,l,corr_nn d ct β b h.pos (2*(j+n))]

#print axioms gate_range
#print axioms survives
#print axioms discount
#print axioms block_loss
#print axioms block_bound
end Orbit
end ObliqueWilson.Wave
