import Thermal.LinkRatio
import Thermal.EntropySpectral

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section

variable {R : Box} {β : ℝ}

def lastCharge (β d : ℝ) (y v : Slice R) :=
  -β * spatialAction y / 2 + β * spatialAction v / 2 + d*β

theorem sharp_kernel (hb : 0 ≤ β) {d : ℝ} (x y v : Slice R)
    (h : ∀ u g, temporalAction (u,gaugeAction R (v,g)) ≤
      temporalAction (u,gaugeAction R (y,g)) + d) :
    transferKernel β R (x,y) ≤ Real.exp (lastCharge β d y v) * transferKernel β R (x,v) := by
  let a := gaugeAction R
  let w := halfWeight β R
  let b := temporal β R
  change (w x * w y * ∫ g, b (x,a (y,g)) ∂gaugeHaar R) ≤
    _ * (w x * w v * ∫ g, b (x,a (v,g)) ∂gaugeHaar R)
  rw [← integral_const_mul,← integral_const_mul,← integral_const_mul]
  refine integral_mono (Continuous.integrable_of_hasCompactSupport
    (by fun_prop) (HasCompactSupport.of_compactSpace _))
    (Continuous.integrable_of_hasCompactSupport (by fun_prop)
      (HasCompactSupport.of_compactSpace _)) fun g => ?_
  simp only [lastCharge,w,b,temporal,halfWeight,ContinuousMap.coe_mk,← Real.exp_add,Real.exp_le_exp]
  linarith only [mul_le_mul_of_nonneg_left (h x g) hb]

theorem sharp_cylinder (hb : 0 ≤ β) (t : ℕ) {d : ℝ} (x y v : Slice R)
    (h : ∀ u g, temporalAction (u,gaugeAction R (v,g)) ≤
      temporalAction (u,gaugeAction R (y,g)) + d) :
    cylinder β R t (x,y) ≤ Real.exp (lastCharge β d y v) * cylinder β R t (x,v) := by
  cases t with
  | zero => exact sharp_kernel hb x y v h
  | succ t =>
    rw [cylinder_succ,cylinder_succ,← integral_const_mul]
    refine integral_mono (Continuous.integrable_of_hasCompactSupport
      (by fun_prop) (HasCompactSupport.of_compactSpace _))
      (Continuous.integrable_of_hasCompactSupport (by fun_prop)
        (HasCompactSupport.of_compactSpace _)) fun u => ?_
    exact (mul_le_mul_of_nonneg_left (sharp_kernel hb u y v h)
      (cylinder_pos β t x u)).trans_eq (by ring)

def sliceBridge (β : ℝ) (s t : ℕ) (x z y : Slice R) :=
  Real.log (cylinder β R s (x,y)) + Real.log (cylinder β R t (z,y))

theorem bridge_limit (hb : 0 ≤ β) (s t : ℕ) {d : ℝ} (x z y v : Slice R)
    (h : ∀ u g, temporalAction (u,gaugeAction R (v,g)) ≤
      temporalAction (u,gaugeAction R (y,g)) + d) :
    sliceBridge β s t x z y - sliceBridge β s t x z v ≤
      β * (spatialAction v - spatialAction y) + 2*d*β := by
  have he (n : ℕ) (a : Slice R) :
      Real.log (cylinder β R n (a,y)) ≤ lastCharge β d y v + Real.log (cylinder β R n (a,v)) := by
    have hk := cylinder_strict β R n
    have hh := Real.log_le_log (hk _) (sharp_cylinder hb n a y v h)
    rwa [Real.log_mul (Real.exp_pos _).ne' (hk _).ne',Real.log_exp] at hh
  unfold sliceBridge
  have ha := he s x
  have hb' := he t z
  unfold lastCharge at ha hb'
  linarith only [ha,hb']

theorem sharp_bridge (hb : 0 ≤ β) (s t : ℕ) (e : Edge R) (x z y v : Slice R)
    (h : ∀ f, f ≠ e → v f = y f) :
    sliceBridge β s t x z y - sliceBridge β s t x z v ≤
      β * (spatialAction v - spatialAction y) + 4*β := by
  have he (u : Slice R) (g : Gauges R) : temporalAction (u,gaugeAction R (v,g)) ≤
      temporalAction (u,gaugeAction R (y,g)) + 2 :=
    temporal_last e (fun f hf => by simp only [gaugeAction,ContinuousMap.coe_mk,h f hf]) u
  have hh := bridge_limit hb s t x z y v he
  linarith only [hh]

#print axioms sharp_kernel
#print axioms sharp_cylinder
#print axioms bridge_limit
#print axioms sharp_bridge
end
end GapChain.Thermal
