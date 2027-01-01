import ArmFunctional

/-! A single quadratic form controls the distant heat from
above. Its continuum value can be made as close as needed. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
namespace Arm

open Smear Probe Probe.LocalTime StressCharge Filter Topology
open Probe.LocalTime.Recovery
namespace Distant.Single.Packet
open Real Polynomial
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)


def value (j k : ℕ) := form j k (data (still p) origin j)

theorem bounds {j k : ℕ} (fit : 2*k ≤ 2^j) :
    (p.u (k+1)).V ≤ value p j k ∧ value p j k ≤ forecast j k (data (still p) origin j) := by
  have a := lifts_form (p:=p) (j:=j) k
  have b := lifts_forecast (p:=p) (j:=j) k
  have t (z : α) := mode j k fit (p.law.positive z) (sq_nonneg (amplitude (still p) origin z))
  rw [← point_value p (by positivity : (0:ℝ) < k+1),value,a.2,b.2,Probe.signal]
  exact ⟨integral_mono (visible (still p) origin (r:=k+1) (by positivity)).1 a.1
    (fun z => (t z).1),integral_mono a.1 b.1 (fun z => (t z).2)⟩

theorem window {i : ℕ} {Z : ℝ} (a : (p.u (R i)).V < Z) :
    ∀ᶠ j in atTop, 2*extra i ≤ 2^j ∧ value p j (extra i) < Z := by
  have u : Tendsto (fun j : ℕ => (2:ℕ)^j) atTop atTop :=
    tendsto_pow_atTop_atTop_of_one_lt (by decide)
  filter_upwards [u.eventually_ge_atTop (2*extra i),accurate p a] with j h b
  exact ⟨h,(bounds p h).2.trans_lt b.2⟩

theorem limit {j k : ℕ} {f : ℕ → ℕ → ℝ} {w : ℕ → ℝ}
    (h : ∀ i, i ≤ 2*width j →
      Tendsto (fun n => w n * f n i) atTop (𝓝 (data (still p) origin j i))) :
    Tendsto (fun n => w n * form j k (f n)) atTop (𝓝 (value p j k)) := by
  simp only [value,form,mul_sum]
  refine tendsto_finsetSum _ fun a ha => tendsto_finsetSum _ fun b hb => ?_
  simp only [mem_range] at ha hb
  apply ((h (a+b) (by omega)).const_mul
    ((half j k).coeff a * (half j k).coeff b)).congr'
  exact .of_forall fun n => by ring

#print axioms bounds
#print axioms window
#print axioms limit
end Distant.Single.Packet
end Arm
end ObliqueWilson.Time.Shear.Ward
