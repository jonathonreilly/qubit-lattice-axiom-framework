import WilsonPlaneOptimal
import WilsonSliceCurvatureRate
import WilsonSliceLength

/-!
Use one fixed partition across the whole weighted grid. The distance
to the last sample sets the number of repetitions in the entropy bound.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Filter
namespace ObliqueWilson.Time.Curvature
open Fold Wave ObliqueWilson.Time.Dyadic

variable (c : Cutoff) {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (s : SymmTrace G) (cy : Cyclic G)
  (tr : ∀ g, |G.normalizedRealTrace g| ≤ 1)
  {m : ℕ} (h : room c (m+1))

def trials (i : ℕ) :=
  best ct c.beta (periodN c) (atTime c (i-1)) (atTime c (i+1))

theorem walls (i : ℕ) : wall (trials c ct i) := on_plane ct c.beta _

def missed (m : ℕ) :=
  measured (diff (sample c G)) (2^m) - measured (probeAt c (trials c ct)) (2^m)

def mass (m : ℕ) := ∑ i ∈ Ico 5 (2^m+1), U i

theorem mass_nn (m : ℕ) : 0 ≤ mass m := by
  exact sum_nonneg fun _ hi => U_nn (le_trans (by decide : 4 ≤ 5) (mem_Ico.mp hi).1)

theorem margin {i : ℕ} (p : 2 ≤ i) (l : i ≤ 2^m+1) :
    5 ≤ atTime c i ∧ atTime c i+2 ≤ 4*shell c m := by
  have a := order c p
  rw [atTime] at a
  have v : 1 ≤ (2:ℕ)^m := one_le_pow₀ (by decide)
  have b := order c (show i ≤ 2^(m+1) by rw [pow_succ]; omega)
  rw [multiple,double] at b
  have := start c
  omega

include h in
theorem fits_grid :
    half c + multiples c m * (4*shell c m) + 2*(quarter c (available c h)).t ≤ periodN c := by
  have a : 8 * (multiples c m * shell c m) ≤ half c := by
    rw [Dyadic.half,pow_add,shell,show 8 * (multiples c m * (c.L^c.K * index m)) =
      (multiples c m * (8*index m)) * c.L^c.K by ring]
    exact Nat.mul_le_mul_right _ (Nat.div_mul_le_self _ _)
  simp only [quarter]
  rw [period_eq,Nat.mul_left_comm (multiples c m) 4]
  omega

include h s cy

theorem missed_nn : 0 ≤ missed c ct m := by
  apply sub_nonneg.mpr
  apply sum_le_sum
  intro i hi
  exact mul_le_mul_of_nonneg_left (detected c ct s cy h _ (walls c ct) i hi)
    (U_nn (le_trans (by decide : 4 ≤ 5) (mem_Ico.mp hi).1))

include tr in
theorem missed_le :
    (multiples c m:ℝ) * missed c ct m ≤
      256 * mass m * (quarter c (available c h)).cost ct c.beta := by
  unfold missed measured mass
  rw [← sum_sub_distrib,mul_sum,mul_sum,sum_mul]
  apply sum_le_sum
  intro i hi
  obtain ⟨lo,up⟩ := mem_Ico.mp hi
  have a : Ready (half c) (atTime c (i-1)) :=
    ⟨early c (by omega),by have := space c h (by omega : i-1 ≤ 2^m+1); omega⟩
  have b : Ready (half c) (atTime c (i+1)) :=
    ⟨early c (by omega),by have := space c h (by omega : i+1 ≤ 2^m+1); omega⟩
  have mid : atTime c (i-1) + atTime c (i+1) = 2*atTime c i := by
    unfold atTime
    rw [← Nat.add_mul,show i-1+(i+1)=2*i by omega,Nat.mul_assoc]
  obtain ⟨la,ua⟩ := margin c (by omega : 2 ≤ i-1) (by omega : i-1 ≤ 2^m+1)
  obtain ⟨lb,ub⟩ := margin c (by omega : 2 ≤ i+1) (by omega : i+1 ≤ 2^m+1)
  have z := lower ct c.beta s cy tr (period_eq c) a b _ (many c h).1 la lb ua ub (fits_grid c h)
  rw [mid] at z
  rw [← mul_sub,mul_left_comm,mul_comm 256,mul_assoc]
  exact mul_le_mul_of_nonneg_left z (U_nn (by omega))

#print axioms walls
#print axioms fits_grid
#print axioms missed_nn
#print axioms missed_le
end ObliqueWilson.Time.Curvature
