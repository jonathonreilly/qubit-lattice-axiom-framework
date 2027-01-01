import ArmBand

/-! Bound a remote heat value with a finite linear form.
The penalty uses only the first three short samples and needs
no earlier heat input. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
namespace Arm

open Smear Probe Probe.LocalTime StressCharge Filter Topology
open Probe.LocalTime.Recovery
namespace Distant.Single
open Real Polynomial
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)


def forecast (j k : ℕ) (f : ℕ → ℝ) :=
  estimate j k f + Recovery.cost j k 1 * second f

theorem majorize (j k : ℕ) (fit : k ≤ 2^j)
    {E A : ℝ} (hE : 0 ≤ E) (a : 0 ≤ A) :
    exp (-(k+1:ℝ)*E)*A ≤ forecast j k (Recovery.sample j E A) := by
  have r := R_pos j
  have u : exp (-tick j*E) ≤ 1 := by
    rw [exp_le_one_iff,neg_mul]
    unfold tick
    exact neg_nonpos.mpr (by positivity)
  have eq : exp (-(k+1:ℝ)*E)*A = exp (-E)*A*exp (-tick j*E)^(steps j k) := by
    rw [← exp_nat_mul,show -(k+1:ℝ)*E = -E+(steps j k:ℝ)*(-tick j*E)
      by rw [← time_step j k]; ring,exp_add]
    ring
  have b := (abs_le.mp (Recovery.decreasing (exp_pos _).le u j k)).2
  rw [eq,forecast,substitute _ _ fit,Recovery.second,Recovery.monomial,Recovery.monomial,Recovery.monomial]
  linarith only [mul_le_mul_of_nonneg_left b (show 0 ≤ exp (-E)*A by positivity)]

theorem heat {j k : ℕ} (fit : k ≤ 2^j) :
    (p.u (k+1)).V ≤ forecast j k (data (still p) origin j) := by
  let K := still p
  let f (i : ℕ) (z : α) := (short j k).coeff i * modeData K origin j z i
  let s := range (2*width j+1)
  have d := entry K origin j
  have h (i : ℕ) (_ : i ∈ s) : Integrable (f i) p.law.μ := (d i).const_mul _
  have a : estimate j k (data K origin j) = ∫ z, ∑ i ∈ s, f i z ∂p.law.μ := by
    rw [integral_finsetSum _ h,Recovery.estimate]
    refine sum_congr rfl fun i _ => ?_
    rw [data,Probe.signal,← integral_const_mul]
    rfl
  have m : Integrable (fun z => modeData K origin j z 2 - 2*modeData K origin j z 1)
      p.law.μ := (d 2).sub ((d 1).const_mul 2)
  have b : second (data K origin j) = ∫ z, second (modeData K origin j z) ∂p.law.μ := by
    simp only [Recovery.second]
    rw [integral_add m (d 0),integral_sub (d 2) ((d 1).const_mul 2),integral_const_mul]
    rfl
  have i : Integrable (fun z => second (modeData K origin j z)) p.law.μ := m.add (d 0)
  have t := i.const_mul (Recovery.cost j k 1)
  rw [← point_value p (by positivity : (0:ℝ) < k+1),forecast,a,b,← integral_const_mul,
    ← integral_add (integrable_finsetSum _ h) t,Probe.signal]
  exact integral_mono (visible K origin (r:=k+1) (by positivity)).1
    ((integrable_finsetSum _ h).add t) (fun z =>
      majorize j k fit (p.law.positive z) (sq_nonneg (amplitude K origin z)))

#print axioms majorize
#print axioms heat
end Distant.Single
end Arm
end ObliqueWilson.Time.Shear.Ward
