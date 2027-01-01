import RecoveryWindow

/-! Matching V directly at positive times needs no spatial
momentum input. Use the probability measure at the origin. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear Polynomial
namespace Recovery

variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
variable (L : Mesh) (X : Block L)

def origin : Shape where
  ν := Measure.dirac 0
  prob := inferInstance
  bounded := by simp

def still : Momentum p where
  k := fun _ _ => 0
  measurable := fun _ => measurable_const
  cone := fun z => by simpa using sq_nonneg (p.law.E z)

theorem point_value {t : ℝ} (ht : 0 < t) :
    signal (still p) origin t = (p.u t).V := by
  rw [p.heat t ht]
  simp [signal,amplitude,origin,mode,CurlRay.heat,exp_log ht]

def Tables : Prop := ∀ᶠ j in atTop, ∃ w : ℕ → ℝ, (∀ n, 0 ≤ w n) ∧
  ∀ i, i ≤ 2*width j → Tendsto (fun n => w n * table L X n j i)
    atTop (𝓝 (p.u (time j i)).V)

theorem point_grids (g : Tables p L X) : Grids (still p) origin L X := by
  filter_upwards [g] with j hj
  obtain ⟨w,a,b⟩ := hj
  refine ⟨w,a,fun i hi => ?_⟩
  rw [point_value p (by unfold time tick R; positivity)]
  exact b i hi

def scale (n : ℕ) := (p.u 1).V / lag L X n 1

variable (g : Tables p L X) (ok : Aligned L) (sym : Symmetric L X)

include g ok sym in
theorem dyadic (live : 0 < (p.u 1).V) (j : ℕ) :
    Tendsto (fun n => scale p L X n * lag L X n (2^j)) atTop (𝓝 (p.u (R j)).V) := by
  have z := point_value p one_pos
  have k : (2:ℕ)^j - 1 + 1 = 2^j := Nat.sub_add_cancel (by exact Nat.one_le_pow _ _ (by decide))
  have r : (((2:ℕ)^j - 1 : ℕ) : ℝ) + 1 = R j := by
    simp [R]
  have h := matching (still p) origin L X (point_grids p L X g) (by rwa [z]) ok sym (2^j-1)
  simp only [weight,z,k,r,point_value p (R_pos j)] at h
  exact h

#print axioms point_value
#print axioms point_grids
#print axioms dyadic
end Recovery
end ObliqueWilson.Time.Shear.Probe.LocalTime
