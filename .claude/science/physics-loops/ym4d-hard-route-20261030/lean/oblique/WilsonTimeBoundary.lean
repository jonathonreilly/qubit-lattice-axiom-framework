import WilsonTimeCritical

/-!
The critical profile keeps a positive linear cost even after adding
the periodic image. This checks the limit of arguments using only
the Gram property, time symmetry and the numerical continuum data.
-/
noncomputable section
open MeasureTheory Filter Topology Finset StressCharge
namespace ObliqueWilson.Time.Critical
open ObliqueWilson.Time.Dyadic

theorem limiting (k : ℕ) :
    Tendsto (fun H : ℝ => circle H (R (k+8))) atTop (𝓝 (Z Control.data k)) := by
  rw [Z,stress]
  let t := R (k+8)
  have a : Tendsto (fun H : ℝ => 2*H-t) atTop atTop := by
    apply tendsto_atTop.2
    intro r
    filter_upwards [eventually_ge_atTop ((r+t)/2)] with y h
    linarith only [h]
  have b : Tendsto (fun H : ℝ => 3*(2*H-t)^8) atTop atTop := by
    have u := (tendsto_pow_atTop (by decide : (8:ℕ) ≠ 0)).comp a
    apply tendsto_atTop.2
    intro r
    filter_upwards [u.eventually (eventually_ge_atTop (r/3))] with y h
    change r/3 ≤ (2*y-t)^8 at h
    linarith only [h]
  simpa only [circle,profile,one_div,Function.comp_def,add_zero,t] using
    (tendsto_inv_atTop_zero.comp b).const_add (profile t)

theorem scale (k : ℕ) : 256^k * profile (R (k+8)) = profile (R 8) := by
  have e : R (k+8) = R k * R 8 := pow_add _ _ _
  have a : R k ^ 8 = 256^k := by
    rw [R,← pow_mul,Nat.mul_comm,pow_mul]
    norm_num
  rw [profile,e,mul_pow,a,profile]
  have := R_pos 8
  field_simp

theorem lower (H : ℝ) (h : R 8 ≤ H) (m : ℕ) :
    m * circle H (R 8) ≤ 2 * ∑ i ∈ range m, 256^i * circle H (R (i+8)) := by
  have t := R_pos 8
  have b : profile (2*H-R 8) ≤ profile (R 8) := by
    unfold profile
    gcongr
    linarith only [h]
  rw [← nsmul_eq_mul,← card_range m,← sum_const,card_range,mul_sum]
  apply sum_le_sum
  intro i _
  have p : 0 ≤ profile (2*H-R (i+8)) := by unfold profile; positivity
  rw [circle,circle,mul_add,scale]
  linarith only [b,mul_nonneg (by positivity : (0:ℝ) ≤ 256^i) p]

theorem control :
    (∀ D, 6 ≤ D → Nonempty (Rotation StressControl.model D)) ∧
    (∀ t, 0 < t → StressControl.model.signal t = (Control.data.u t).H) ∧
    Dyadic.supported Control.data StressControl.model ∧ 0 < Z Control.data 0 ∧
    (∀ m, cumulative Control.data m = m*Z Control.data 0) ∧ ¬Gap StressControl.model := by
  refine ⟨fun D h => ⟨StressControl.estimates D (by omega)⟩,Control.common,supported,
    live,fun m => ?_,StressControl.gapless⟩
  simp only [cumulative,Z,stress,scale,sum_const,card_range,nsmul_eq_mul,Nat.zero_add]

#print axioms limiting
#print axioms scale
#print axioms lower
#print axioms control
end ObliqueWilson.Time.Critical
