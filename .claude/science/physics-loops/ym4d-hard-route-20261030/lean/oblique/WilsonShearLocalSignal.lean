import WilsonShearLocalBand

/-! The short table of ordinary pair values gives a filtered
spectral integral by a finite signed sum. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear

open Polynomial

def time (j i : ℕ) := 1+(i:ℝ)*tick j
def form (j : ℕ) (f : ℕ → ℝ) :=
  ∑ i ∈ range (width j+1), ∑ k ∈ range (width j+1),
    (pulse j).coeff i * (pulse j).coeff k * f (i+k)

def response (j : ℕ) (E : ℝ) := (pulse j).eval (exp (-(tick j)*E)) ^ 2

theorem bounded (j : ℕ) {E : ℝ} (e : 0 ≤ E) :
    0 ≤ response j E ∧ response j E ≤ 1 := by
  have r := R_pos j
  have q : exp (-(tick j)*E) ≤ 1 := by
    rw [neg_mul,exp_le_one_iff]
    unfold tick
    exact neg_nonpos.mpr (by positivity)
  obtain ⟨a,b⟩ := unit (2*j) (exp_pos _).le q
  rw [response,pulse,eval_pow]
  exact ⟨sq_nonneg _,pow_le_one₀ (pow_nonneg a _) (pow_le_one₀ a b)⟩

theorem expand (j : ℕ) (E V : ℝ) :
    form j (fun i => exp (-(time j i)*E) * V) = exp (-E) * V * response j E := by
  rw [response,eval_eq_sum_range' (Nat.lt_succ_of_le (length j)),sq,Finset.sum_mul_sum,
    mul_sum,form]
  refine sum_congr rfl fun i _ => ?_
  rw [mul_sum]
  refine sum_congr rfl fun k _ => ?_
  rw [← Real.exp_nat_mul,← Real.exp_nat_mul,
    show -(time j (i+k))*E = -E + i*(-tick j*E) + k*(-tick j*E) by
      unfold time; push_cast; ring,Real.exp_add,Real.exp_add]
  ring

variable {α : Type*} [MeasurableSpace α] {p : FaceRay.Data α} (K : Momentum p) (P : Shape)

def value (j : ℕ) := form j (fun i => signal K P (time j i))
def base (z : α) := exp (-p.law.E z) * amplitude K P z ^ 2

theorem integral (j : ℕ) :
    value K P j = ∫ z, base K P z * response j (p.law.E z) ∂p.law.μ := by
  let f (i k : ℕ) (z : α) := (pulse j).coeff i * (pulse j).coeff k *
    (exp (-(time j (i+k))*p.law.E z) * amplitude K P z ^ 2)
  have h (i k : ℕ) (_ : k ∈ range (width j+1)) : Integrable (f i k) p.law.μ := by
    have r := R_pos j
    exact (visible K P (r:=time j (i+k)) (by unfold time tick; positivity)).1.const_mul _
  have a (z : α) : base K P z * response j (p.law.E z) =
      ∑ i ∈ range (width j+1), ∑ k ∈ range (width j+1), f i k z :=
    (expand j (p.law.E z) (amplitude K P z ^ 2)).symm
  simp_rw [a]
  rw [integral_finsetSum _ (fun i _ => integrable_finsetSum _ (h i)),value,form]
  refine sum_congr rfl fun i _ => ?_
  rw [integral_finsetSum _ (h i)]
  refine sum_congr rfl fun k _ => ?_
  rw [signal,← integral_const_mul]

#print axioms bounded
#print axioms expand
#print axioms integral
end ObliqueWilson.Time.Shear.Probe.LocalTime
