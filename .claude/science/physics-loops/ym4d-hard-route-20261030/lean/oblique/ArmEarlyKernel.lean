import ArmEuler
import ArmEarlierLattice

/-! Sandwich the short-time exponential approximation before
integrating. The upper bound is integrable at the target time. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear Polynomial Moments
namespace Earlier

def kernel (k i : ℕ) (E : ℝ) :=
  exp (-E) * (reach (offset k i) i).eval (exp (-tick (k+i)*E))

theorem sandwich (k i : ℕ) {E : ℝ} (h : 0 ≤ E) :
    let u := (1-tick k)*E
    exp (-E + u/(1+tick (k+i)*E+u/lengthAt i)) ≤ kernel k i E ∧
      kernel k i E ≤ exp (-tick k*E) := by
  have a := bracket (tick_pos (k+i)) h (n:=offset k i) (i:=i)
  dsimp only at a ⊢
  rw [clock] at a
  rw [exp_add,kernel]
  refine ⟨mul_le_mul_of_nonneg_left a.2.1 (exp_pos _).le,?_⟩
  exact (mul_le_mul_of_nonneg_left a.2.2 (exp_pos _).le).trans_eq
    (by rw [← exp_add]; congr 1; ring)

theorem converge (k : ℕ) {E : ℝ} (h : 0 ≤ E) :
    Tendsto (fun i => kernel k i E) atTop (𝓝 (exp (-tick k*E))) := by
  let u := (1-tick k)*E
  have m : Tendsto (fun i => (lengthAt i:ℝ)) atTop atTop := by
    refine tendsto_natCast_atTop_atTop.comp (tendsto_atTop_mono (f:=id) ?_ tendsto_id)
    intro i
    change i ≤ 2*i+1
    omega
  have r : Tendsto (fun i => u/lengthAt i) atTop (𝓝 0) := tendsto_const_nhds.div_atTop m
  have q := (((tick_limit k).mul_const E).const_add 1).add r
  rw [zero_mul,add_zero,add_zero] at q
  have d := ((tendsto_const_nhds (x:=u)).div q one_ne_zero).const_add (-E)
  rw [div_one,show -E+u = -tick k*E by unfold u; ring] at d
  exact tendsto_of_tendsto_of_tendsto_of_le_of_le d.rexp tendsto_const_nhds
    (fun i => (sandwich k i h).1) (fun i => (sandwich k i h).2)

#print axioms sandwich
#print axioms converge
end Earlier
end ObliqueWilson.Time.Shear.Probe.LocalTime
