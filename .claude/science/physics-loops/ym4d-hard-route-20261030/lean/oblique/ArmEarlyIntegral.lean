import ArmEarlyKernel

/-! Take the grid limit in the continuum after the mesh
limit for each fixed polynomial. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear Polynomial Moments
namespace Earlier

variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)

def average (k i : ℕ) :=
  collect (offset k i) i (fun s => (p.u (time (k+i) s)).V)

theorem expand_kernel (k i : ℕ) (E : ℝ) :
    kernel k i E = collect (offset k i) i (fun s => exp (-time (k+i) s*E)) := by
  rw [kernel,eval_eq_sum_range' (Nat.lt_succ_of_le (len _ _)),mul_sum,collect]
  refine sum_congr rfl fun s _ => ?_
  rw [← Real.exp_nat_mul,
    show -time (k+i) s*E = -E+s*(-tick (k+i)*E) by unfold time; ring,exp_add]
  ring

theorem integrate (k i : ℕ) :
    Integrable (fun z => kernel k i (p.law.E z)) p.law.μ ∧
    average p k i = ∫ z, kernel k i (p.law.E z) ∂p.law.μ := by
  have r (s : ℕ) : 0 < time (k+i) s := by
    have := tick_pos (k+i)
    unfold time
    positivity
  let F := fun s z => (reach (offset k i) i).coeff s * exp (-time (k+i) s*p.law.E z)
  have h (s) (_ : s ∈ range (lengthAt i+1)) : Integrable (F s) p.law.μ :=
    (p.law.finite _ (r s)).const_mul _
  simp_rw [expand_kernel,collect]
  refine ⟨integrable_finsetSum _ h,?_⟩
  rw [average,collect,integral_finsetSum _ h]
  refine sum_congr rfl fun s _ => ?_
  unfold F
  rw [integral_const_mul,p.heat _ (r s),CurlRay.heat,exp_log (r s)]

theorem prior (k : ℕ) : Tendsto (average p k) atTop (𝓝 (p.u (tick k)).V) := by
  let F (i : ℕ) (z : α) := kernel k i (p.law.E z)
  let g (z : α) := exp (-tick k * p.law.E z)
  have l : ∀ᵐ z ∂p.law.μ, Tendsto (fun i => F i z) atTop (𝓝 (g z)) :=
    ae_of_all _ fun z => converge k (p.law.positive z)
  have b (i : ℕ) : ∀ᵐ z ∂p.law.μ, ‖F i z‖ ≤ g z := by
    apply ae_of_all
    intro z
    obtain ⟨a,u⟩ := sandwich k i (p.law.positive z)
    rw [Real.norm_of_nonneg ((exp_pos _).le.trans a : 0 ≤ F i z)]
    exact u
  rw [p.heat _ (tick_pos k),CurlRay.heat,exp_log (tick_pos k)]
  apply (tendsto_integral_of_dominated_convergence (F:=F) (f:=g)
    g (fun i => (integrate p k i).1.aestronglyMeasurable)
    (p.law.finite _ (tick_pos k)) b l).congr'
  exact .of_forall fun i => (integrate p k i).2.symm

#print axioms expand_kernel
#print axioms integrate
#print axioms prior
end Earlier
end ObliqueWilson.Time.Shear.Probe.LocalTime
