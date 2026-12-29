import Power
import Slow
import Decay

/-! Finite spatial differences of actual translated tests.
The same cost works in every component. -/

open Filter MeasureTheory Module
open scoped Topology InnerProductSpace NNReal ComplexConjugate
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace SpatialRank
noncomputable section

variable {σ : TupleFunctional} {p : IsPosSemidef (reflectionForm σ)}

def iter (N : ℕ) (Z : PositiveSpan) : ℕ → PositiveSpan
  | 0 => Z
  | n+1 => iter N Z n + (-1:ℂ) • translateTest (space N) (iter N Z n)

def expense (N : ℕ) : ℝ := 2 * Momentum.costAt N

def period (N : ℕ) : ℕ := 8 * (2+N)

theorem constants (N : ℕ) :
    0 < expense N ∧ (period N : ℝ) = 4 * expense N := by
  unfold period expense Momentum.costAt
  push_cast
  constructor
  · positivity
  · ring

theorem shift_class (hr : HasReconstruction σ p) (a : Point) (Z : PositiveSpan) :
    posClass σ p (translateTest a Z) = spaceShift σ p a (posClass σ p Z) :=
  (Phase.shifted_test a Z).choose_spec _ _ hr

theorem iter_class (hr : HasReconstruction σ p) (N : ℕ) (Z : PositiveSpan) (n : ℕ) :
    posClass σ p (iter N Z (n+1)) = posClass σ p (iter N Z n) -
      spaceShift σ p (space N) (posClass σ p (iter N Z n)) := by
  rw [iter,map_add,map_smul,shift_class hr,neg_one_smul,sub_eq_add_neg]

theorem moves (hr : HasReconstruction σ p) (a : Point) (x : PhysicalSpace σ p) :
    move (timeShift σ p) (spaceShift σ p a x) =
      spaceShift σ p a (move (timeShift σ p) x) := by
  let U := spaceShift σ p a
  let T := timeShift σ p
  change U x - T (1+1) (U x) = U (x - T (1+1) x)
  rw [map_sub,time_space hr]

variable {ι : Type} [Fintype ι] (s : ι → Site) (D : ℝ) (N : ℕ) (Z : PositiveSpan)
    (z : Vec ι)

def test (n : ℕ) := mix (array s D (iter N Z n)) z

def energy (σ : TupleFunctional) (n t : ℕ) := obs σ (test s D N Z z n) (t+1)

-- The equation is exact in every reconstructed phase.
theorem difference (hr : HasReconstruction σ p) (n : ℕ) :
    posClass σ p (test s D N Z z (n+1)) = posClass σ p (test s D N Z z n) -
      spaceShift σ p (space N) (posClass σ p (test s D N Z z n)) := by
  have h (a b : Point) (v : PhysicalSpace σ p) :
      spaceShift σ p a (spaceShift σ p b v) = spaceShift σ p b (spaceShift σ p a v) := by
    have hu := hr.2.2.1.2.2.2.1
    rw [← mul_apply_eq_comp,← mul_apply_eq_comp,← hu.map_add,← hu.map_add,add_comm]
  simp only [test,mix,array,map_sum,map_smul,shift_class hr,iter_class hr,map_sub,smul_sub,
    Finset.sum_sub_distrib]
  congr 1
  exact Finset.sum_congr rfl fun i _ => congrArg (fun w => (z i : ℂ) • w) (h _ _ _)

theorem pulses (hr : HasReconstruction σ p) (n t : ℕ) :
    Phase.pulse σ p (test s D N Z z (n+1)) t =
      Phase.pulse σ p (test s D N Z z n) t -
        spaceShift σ p (space N) (Phase.pulse σ p (test s D N Z z n) t) := by
  simp only [Phase.pulse,difference s D N Z z hr,map_sub,moves hr,time_space hr]

theorem phase_estimates (hr : HasReconstruction σ p) (hc : Momentum.ConeLaw σ p) :
    Estimates (expense N) (energy s D N Z z σ) := by
  let v (n t) := Phase.pulse σ p (test s D N Z z n) (t+1)
  let U := spaceShift σ p (space N)
  let T := timeShift σ p
  have ha (n t : ℕ) : v n (t+1) = T 1 (v n t) := advance (dynamics hr) _ (t+1)
  have he (n t : ℕ) : energy s D N Z z σ n t = ‖v n t‖^2 := readout hr _ _
  have hs (n t : ℕ) : v (n+1) t = v n t - U (v n t) := pulses s D N Z z hr n _
  have hu (x) : ‖U x‖ = ‖x‖ := shift_norm hr _ _
  constructor
  · intro n t
    rw [he]
    exact sq_nonneg _
  · intro n t
    rw [he,he,ha]
    exact pow_le_pow_left₀ (norm_nonneg _) ((dynamics hr).contraction 1 _) _
  · intro n
    rw [he,he,he,hs (n+1),hs n,map_sub]
    exact spatial_convex _ _ _ (hu _) (hu _) (by rw [← map_sub,hu])
  · intro n t
    have hc' : ‖v n t‖^2 - (⟪v n t,U (v n t)⟫_ℂ).re ≤ Momentum.costAt N *
        (‖v n t‖^2 - ‖T 1 (v n t)‖^2) :=
      Momentum.spatial_cost hc (a := (N:ℝ)) (abs_of_nonneg (Nat.cast_nonneg N)).le _
    rw [he,he,he,hs n,ha,norm_sub_sq (𝕜 := ℂ),hu,expense]
    change ‖v n t‖^2 - 2 * (⟪v n t,U (v n t)⟫_ℂ).re + ‖v n t‖^2 ≤ _
    linarith only [hc']

#print axioms constants
#print axioms shift_class
#print axioms iter_class
#print axioms moves
#print axioms difference
#print axioms pulses
#print axioms phase_estimates
end
end SpatialRank
