import WilsonPropagation
import WilsonPrimitive

/-!
A trial on one source controls all the requested Wilson pairs in
a finite dyadic window. T is fixed by the action, geometry and
inverse mesh, including on the layers beyond the window.
-/
noncomputable section
open YangMills.Wilson MeasureTheory StressCharge Finset
namespace ObliqueWilson.Wave
open Fold
variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (d : Depth N) (ct : Continuous G.normalizedRealTrace) (β : ℝ)

theorem source_test [IsProbabilityMeasure (law G N β)] {b : ℕ} (bp : 0 < b)
    (k i : ℕ) (far : (4+2*(5*2^k))*b ≤ i) :
    powerAt d β G i ≤ (square (law G N β)).q
      ((avg (walk d ct β b) k ^ 5) (source d ct β b)) := by
  let g := probe d ct β i
  have eq : powerAt d β G i = (square (law G N β)).q g := by
    change (∫ U, (predict d β i U)^2 ∂law G N β) = ∫ U, predict d β i U * predict d β i U ∂law G N β
    simp only [sq]
  rw [eq]
  apply min_square
  rw [← eq]
  have a := read_pow (walk d ct β b) k 5 0 (source d ct β b)
    (test (law G N β) g) (powerAt d β G i) (fun j hj => (propagate d ct β bp i (0+j)
      ((Nat.mul_le_mul_right b (by omega)).trans far)).2)
  simpa only [pow_zero,Module.End.one_apply] using a

variable (c : Cutoff)

def trial (v : Obs G (periodN c)) (m : ℕ) : ℝ :=
  letI := probability (N := periodN c) G ct c.beta
  let d := box (periodN c)
  let b := c.L^c.K
  cost (walk d ct c.beta b) (square (law G (periodN c) c.beta)) (source d ct c.beta b) v m

def factor := 512 * R 7 ^ 8
theorem factor_pos : 0 < factor := by unfold factor; have := R_pos 7; positivity

def sumAt (G : GaugeModel) (m : ℕ) :=
  ∑ k ∈ range m, R (k+7)^8 * (-pair G c.beta (site c 1 (index k)))

theorem window (v : Obs G (periodN c)) (m : ℕ) (ok : ∀ k < m, room c k) :
    sumAt c G m ≤ factor * trial ct c v m := by
  let := probability (N := periodN c) G ct c.beta
  let d := box (periodN c)
  let b := c.L^c.K
  let T := walk d ct c.beta b
  let E := square (law G (periodN c) c.beta)
  let f := source d ct c.beta b
  have step (k : ℕ) (hk : k < m) :
      -pair G c.beta (site c 1 (index k)) ≤ E.q ((avg T k ^ 5) f) := by
    let y := site c 1 (index k)
    have sep : 2 * shell c k ≤ radius (y 0) := separate c k (ok k hk)
    have a := (start c).trans_le ((growing c).monotone (Nat.zero_le k))
    have far : (4+2*(5*2^k))*b ≤ shell c k := by
      rw [shell,index,Nat.mul_comm _ (2^(k+7)),pow_add]
      have t : 0 < (2:ℕ)^k := by positivity
      exact Nat.mul_le_mul_right b (by norm_num; omega)
    refine (neg_le_abs _).trans (le_trans ?_
      (source_test d ct c.beta (pow_pos (NeZero.pos _) _) k _ far))
    apply pair_bound y ct c.beta d a
    · exact (show shell c k + 2 ≤ radius (y 0) by omega).trans (component y 0)
    intro x hx
    have l : radius (x 0) ≤ shell c k := (component x 0).trans hx.le
    have t := radius_sub (x 0) ((-y+x) 0)
    rw [show x 0 - (-y+x) 0 = y 0 by simp only [Pi.add_apply,Pi.neg_apply]; abel] at t
    exact (show shell c k ≤ radius ((-y+x) 0) by omega).trans (component _ _)
  have z := mul_le_mul_of_nonneg_left (finite_cost T E (walk_iso d ct c.beta b) f v m)
    (pow_nonneg (R_pos 7).le 8)
  rw [← mul_assoc,mul_comm _ 512,mul_sum] at z
  refine le_trans ?_ z
  apply sum_le_sum
  intro k hk
  have a : R (k+7) = R 7 * R k := by rw [add_comm]; exact pow_add _ _ _
  rw [a,mul_pow,mul_assoc]
  exact mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left (step k (mem_range.mp hk))
    (pow_nonneg (R_pos k).le 8)) (pow_nonneg (R_pos 7).le 8)

#print axioms source_test
#print axioms window
end ObliqueWilson.Wave
