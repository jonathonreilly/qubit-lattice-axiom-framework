import RecoveryThermal

/-! Apply the approximation at fixed grid order to a positive
spectral law. All high-energy contributions are paid by V(1/2). -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear Polynomial
namespace Recovery
variable {α : Type*} [MeasurableSpace α] {p : FaceRay.Data α} (K : Momentum p) (P : Shape)

def data (j : ℕ) (i : ℕ) := signal K P (time j i)
def modeData (j : ℕ) (z : α) := sample j (p.law.E z) (amplitude K P z ^ 2)
def remainder (p : FaceRay.Data α) (j : ℕ) := 16*tick j^2 * (p.u (1/2)).V

theorem entry (j i : ℕ) : Integrable (fun z => modeData K P j z i) p.law.μ := by
  have r := R_pos j
  exact (visible K P (r:=time j i) (by unfold time tick; positivity)).1

theorem diff_bound (j : ℕ) : second (data K P j) ≤ remainder p j := by
  have h := entry K P j
  have a : second (data K P j) = ∫ z, second (modeData K P j z) ∂p.law.μ := by
    simp only [second]
    have t : Integrable (fun z => modeData K P j z 2 - 2*modeData K P j z 1) p.law.μ :=
      (h 2).sub ((h 1).const_mul 2)
    rw [integral_add t (h 0),
      integral_sub (h 2) ((h 1).const_mul 2),integral_const_mul]
    rfl
  rw [a,remainder,p.heat _ (by norm_num),CurlRay.heat,exp_log (by norm_num : (0:ℝ)<1/2),
    ← integral_const_mul]
  refine integral_mono (((h 2).sub ((h 1).const_mul 2)).add (h 0))
    ((p.law.finite _ (by norm_num)).const_mul _) fun z => ?_
  exact gap_cost j (p.law.positive z) (by nlinarith [abs_le.mp (amp_le K P z)])

theorem heat_bound {j k : ℕ} (fit : k ≤ 2^j) :
    |signal K P (k+1) - estimate j k (data K P j)| ≤ cost j k 1 * remainder p j := by
  let f (i : ℕ) (z : α) := (short j k).coeff i * modeData K P j z i
  let s := range (2*width j+1)
  have h (i : ℕ) (_ : i ∈ s) : Integrable (f i) p.law.μ := (entry K P j i).const_mul _
  have a : estimate j k (data K P j) = ∫ z, ∑ i ∈ s, f i z ∂p.law.μ := by
    rw [integral_finsetSum _ h,estimate]
    refine sum_congr rfl fun i _ => ?_
    rw [data,signal,← integral_const_mul]
    rfl
  have b := (visible K P (r:=k+1) (by positivity)).1
  have c := integrable_finsetSum _ h
  rw [a,signal,← integral_sub b c,remainder,p.heat _ (by norm_num),CurlRay.heat,
    exp_log (by norm_num : (0:ℝ)<1/2),← integral_const_mul,← integral_const_mul]
  apply abs_integral_le_integral_abs.trans
  refine integral_mono (b.sub c).abs
    (((p.law.finite _ (by norm_num)).const_mul _).const_mul _) fun z => ?_
  exact moment_error j k fit (p.law.positive z) (sq_nonneg (amplitude K P z))
    (by nlinarith [abs_le.mp (amp_le K P z)])

#print axioms diff_bound
#print axioms heat_bound
end Recovery
end ObliqueWilson.Time.Shear.Probe.LocalTime
