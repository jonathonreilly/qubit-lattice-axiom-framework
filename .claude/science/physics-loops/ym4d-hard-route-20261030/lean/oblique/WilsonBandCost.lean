import WilsonBandPrice

/-!
At the first radius test all odd observables on the shell.
Subsequent tests involve only near agreement between adjacent
groups of layers. The number of layers and their locations can
be chosen separately in each interval.
-/
noncomputable section
open MeasureTheory YangMills.Wilson StressCharge Finset
namespace ObliqueWilson.Wave.Band
open Fold
variable {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (s : SymmTrace G) (c : Cutoff)

def power (G : GaugeModel) (k : ℕ) :=
  powerAt (box (periodN c)) c.beta G (shell c k)

def initial (B : ℝ) : Prop :=
  letI := probability (N := periodN c) G ct c.beta
  ∀ g : Obs G (periodN c),
    Kept (box (periodN c)) (fun i => decide (i = shell c 0)) g → antisymmetric g →
    readout c.beta g ^ 2 ≤ B * (square (law G (periodN c) c.beta)).q g

def interval (k : ℕ) (B : ℝ) : Prop :=
  letI := probability (N := periodN c) G ct c.beta
  ∃ (r : ℕ → ℕ) (j : ℕ), StrictMono r ∧ r 0 = shell c k ∧
    r (2*2^j) ≤ shell c (k+1) ∧ price (G := G) (box (periodN c)) c.beta r j B

def fits : ℕ → ℝ → Prop
  | 0, B => 0 ≤ B ∧ initial ct c B
  | k+1, B => 0 ≤ B ∧ interval ct c k B

theorem power_nn (G : GaugeModel) (k : ℕ) : 0 ≤ power c G k :=
  Fold.power_nn _ _ _ _

include s in
theorem begin_le {B : ℝ} (bound : fits ct c 0 B) : power c G 0 ≤ B := by
  let := probability (N := periodN c) G ct c.beta
  let d := box (periodN c)
  let z := shell c 0
  let g := probe d ct c.beta z
  have kg : Kept d (fun i => decide (i = z)) g := by
    intro U V
    apply predict_layer d ct c.beta (start c)
    intro x hx
    simp [sew,hx,z]
  have a : readout c.beta g = power c G 0 := by
    rw [readout,test_prediction d ct c.beta z g.continuous (predict_keep d c.beta z)]
    change (∫ U, g U * g U ∂law G (periodN c) c.beta) = ∫ U, (g U)^2 ∂law G (periodN c) c.beta
    simp only [sq]
  have b : (square (law G (periodN c) c.beta)).q g = power c G 0 := by
    change (∫ U, g U * g U ∂law G (periodN c) c.beta) = ∫ U, (g U)^2 ∂law G (periodN c) c.beta
    simp only [sq]
  rw [fits] at bound
  have l := bound.2 g kg (predict_turn d s c.beta z)
  rw [a,b,sq] at l
  rcases (power_nn c G 0).eq_or_lt with h|h
  · exact h.ge.trans bound.1
  exact le_of_mul_le_mul_right l h

include s in
theorem next_le {k : ℕ} {B : ℝ} (bound : fits ct c (k+1) B) :
    power c G (k+1) ≤ B + power c G k / 1024 := by
  let := probability (N := periodN c) G ct c.beta
  rw [fits] at bound
  obtain ⟨p,r,j,inc,a,far,h⟩ := bound
  have t : 2 < r 0 := by rw [a]; exact (start c).trans_le ((growing c).monotone (Nat.zero_le _))
  have v := step _ ct c.beta s inc t far p h
  rw [a] at v
  exact v

def coeff (k : ℕ) := R (k+1) * R (k+7)^8
def cost (f : ℕ → ℝ) (m : ℕ) := ∑ k ∈ range m, coeff k * f k

theorem cp (k : ℕ) : 0 < coeff k := mul_pos (R_pos _) (pow_pos (R_pos _) _)

theorem shifted (k : ℕ) : coeff (k+1) = 512 * coeff k := by
  rw [coeff,coeff,show k+1+7=k+7+1 by omega,R_succ (k+1),R_succ (k+7)]
  ring

theorem twice_cost (x B : ℕ → ℝ) (m : ℕ)
    (nn : ∀ k, 0 ≤ x k) (first : 0 < m → x 0 ≤ B 0)
    (step : ∀ k, k+1 < m → x (k+1) ≤ B (k+1) + x k / 1024) :
    cost x m ≤ 2 * cost B m := by
  cases m with
  | zero => simp [cost]
  | succ m =>
    have a : (∑ k ∈ range m, coeff (k+1)*x (k+1)) ≤
        (∑ k ∈ range m, coeff (k+1)*B (k+1)) + (1/2) * cost x m := by
      rw [cost,mul_sum,← sum_add_distrib]
      apply sum_le_sum
      intro k hk
      have e := shifted k
      have t := mul_le_mul_of_nonneg_left (step k (by have := mem_range.mp hk; omega)) (cp (k+1)).le
      rw [e] at t ⊢
      linarith only [t]
    have h : cost x (m+1) ≤ cost B (m+1) + 1/2 * cost x m := by
      rw [cost,cost,sum_range_succ',sum_range_succ']
      linarith only [a,mul_le_mul_of_nonneg_left (first (by omega)) (cp 0).le]
    have l : cost x m ≤ cost x (m+1) := by
      rw [cost,cost,sum_range_succ]
      exact le_add_of_nonneg_right (mul_nonneg (cp m).le (nn m))
    linarith only [h,l]

include s in
theorem forward (B : ℕ → ℝ) (m : ℕ) (h : ∀ k < m, fits ct c k (B k)) :
    cost (power c G) m ≤ 2 * cost B m :=
  twice_cost _ _ _ (power_nn c G) (fun p => begin_le ct s c (h _ p))
    (fun _ p => next_le ct s c (h _ p))

#print axioms begin_le
#print axioms next_le
#print axioms twice_cost
#print axioms forward
end ObliqueWilson.Wave.Band
