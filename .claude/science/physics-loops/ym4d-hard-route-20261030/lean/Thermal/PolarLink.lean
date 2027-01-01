import Thermal.CapMean
import Thermal.TiltCost
import Thermal.BandTrace

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section

variable {R : Box} {β : ℝ}

def linkField (β : ℝ) (s t : ℕ) (x z : Slice R) (i : Edge R) (w : Slice R) : C(SU2,ℝ) :=
  ⟨fun g => sliceBridge β s t x z (rotateLink i g * w), by
    have hc (n : ℕ) (y : Slice R) :
        Continuous (fun g : SU2 => Real.log (cylinder β R n (y,rotateLink i g * w))) :=
      Continuous.log ((cylinder β R n).continuous.comp (continuous_const.prodMk
        ((rotate_continuous i).mul continuous_const))) (fun _ => (cylinder_strict β R n _).ne')
    exact (hc s x).add (hc t z)⟩

def polarMean (β : ℝ) (s t : ℕ) (x z : Slice R) (i : Edge R) (w : Slice R) :=
  meanTilt linkHaar (linkField β s t x z i w) polarRead

theorem link_field_drop (hb : 0 ≤ β) (s t : ℕ) (x z : Slice R) (i : Edge R)
    (w : Slice R) (hw : w i = 1) (b : SU2)
    (ha : ∀ g v, spatialAction (rotateLink i v * w) - spatialAction (rotateLink i g * w) =
      4*(loss v b - loss g b))
    (g v : SU2) (hg : 9/10 ≤ loss g b) (hv : loss v b < 1/140) :
    linkField β s t x z i w g - linkField β s t x z i w v ≤ -β/4 := by
  have he (j : Edge R) (hj : j ≠ i) :
      (rotateLink i v * w) j = (rotateLink i g * w) j := by
    rw [rotate_apply _ _ _ _ hj,rotate_apply _ _ _ _ hj]
  have hh := bridge_limit hb s t x z _ _ (temporal_tilt i he)
  rw [ha g v,Pi.mul_apply,Pi.mul_apply,hw,mul_one,mul_one,
    show rotateLink i g i = g by simp [rotateLink],
    show rotateLink i v i = v by simp [rotateLink]] at hh
  have hp := loss_path 4 g b v
  rw [loss_swap b v] at hp
  have hr : 4*(loss v b - loss g b) + 2*(1/2 + loss g v) ≤ -1/4 := by
    linarith only [hg,hv,hp]
  change sliceBridge β s t x z (rotateLink i g * w) -
    sliceBridge β s t x z (rotateLink i v * w) ≤ -β/4
  linarith only [hh,mul_le_mul_of_nonneg_left hr hb]

def polarError (β : ℝ) :=
  Real.exp (-β/4) / poleMass 1 + Real.exp (-β/4) / poleMass centerMinus

theorem band_polar (hv : R.Valid) (hb : 0 ≤ β) (s t : ℕ) (x z : Slice R)
    (i : Edge R) (k : Fin 3) :
    1 - polarError β ≤ polarMean β s t x z i 1 - polarMean β s t x z i (bandSigns i k) := by
  have hp : 1 - polarMean β s t x z i 1 ≤ Real.exp (-β/4) / poleMass 1 := by
    unfold polarMean
    rw [← tilt_one linkHaar (linkField β s t x z i 1),← map_sub]
    apply cap_mean 1
    · intro g
      simp only [ContinuousMap.sub_apply,ContinuousMap.one_apply]
      exact ⟨sub_nonneg.mpr (polar_range g).2,sub_le_self _ (polar_range g).1⟩
    intro g v hg hv'
    refine link_field_drop hb s t x z i 1 rfl 1 ?_ g v ?_ hv'
    · intro u y
      simp only [loss,inv_one,mul_one]
      simpa only [mul_one] using (show spatialAction (rotateLink i y * 1) -
        spatialAction (rotateLink i u * 1) = 4*((1-halfTrace y)-(1-halfTrace u)) by
          linarith only [(band_trace hv i k y).1,(band_trace hv i k u).1])
    · simp only [ContinuousMap.sub_apply,ContinuousMap.one_apply,polarRead,ContinuousMap.coe_mk] at hg
      simp only [loss,inv_one,mul_one]
      by_contra! h
      rw [min_eq_left (by linarith : (1:ℝ) ≤ 1/2 + 5*halfTrace g)] at hg
      linarith only [hg,le_max_right (0:ℝ) 1]
  have hm : polarMean β s t x z i (bandSigns i k) ≤ Real.exp (-β/4) / poleMass centerMinus := by
    apply cap_mean centerMinus _ _ polar_range
    intro g v hg hv'
    refine link_field_drop hb s t x z i (bandSigns i k) (by simp [bandSigns]) centerMinus ?_ g v ?_ hv'
    · intro u y
      simp only [loss,flip_inv,flip_comm,halfTrace_centerMinus]
      linarith only [(band_trace hv i k u).2,(band_trace hv i k y).2]
    · simp only [loss,flip_inv,flip_comm,halfTrace_centerMinus]
      by_contra! h
      have hn : 1/2 + 5*halfTrace g ≤ 0 := by linarith
      exact (not_lt_of_ge (max_le le_rfl ((min_le_right _ _).trans hn))) hg
  unfold polarError
  linarith only [hp,hm]

#print axioms link_field_drop
#print axioms band_polar
end
end GapChain.Thermal
