import WilsonSliceEqual

/-!
An operator on the original field space. Resample the plane y and
weight the update by a continuous kernel of the two plane values.
-/
noncomputable section
open YangMills.Wilson MeasureTheory
namespace ObliqueWilson.Time.Transfer
open Fold Wave Split Information

variable {G : GaugeModel} {N : ℕ} [NeZero N]
  (y : ℕ)

def off (N : ℕ) [NeZero N] := times N (· ≠ y)

abbrev changeAt (U V : Field G N) := (off y N).join U V

theorem change_here {x : Site N} (h : (x 2).val = y) (U V : Field G N) :
    changeAt y U V x = V x := by
  have e : ¬(off y N).has x := by rw [off,at_time]; exact not_not.mpr h
  exact if_neg e

theorem change_else {x : Site N} (h : (x 2).val ≠ y) (U V : Field G N) :
    changeAt y U V x = U x := by
  exact if_pos ((at_time (· ≠ y) x).mpr h)

abbrev PairKernel (G : GaugeModel) (N : ℕ) := C(Field G N × Field G N,ℝ)
variable (K : PairKernel G N)

theorem app_cont (f : Obs G N) :
    Continuous (fun p : Field G N × Field G N => K p * f (changeAt y p.1 p.2)) :=
  K.continuous.mul (f.continuous.comp (sew_cont _ _))

variable [SecondCountableTopology G.Carrier]

theorem app_int (f : Obs G N) (U : Field G N) :
    Integrable (fun V => K (U,V) * f (changeAt y U V)) (base G N) :=
  Information.integrable _ ((app_cont y K f).comp (continuous_const.prodMk continuous_id))

def operate : Module.End ℝ (Obs G N) where
  toFun f := ⟨fun U => ∫ V, K (U,V) * f (changeAt y U V) ∂base G N,by
    simpa only [Measure.restrict_univ] using
      continuous_parametric_integral_of_continuous (μ:=base G N)
        (f:=fun U V => K (U,V) * f (changeAt y U V)) (app_cont y K f) isCompact_univ⟩
  map_add' f g := by
    ext U
    simp only [ContinuousMap.coe_mk,ContinuousMap.add_apply,mul_add,
      integral_add (app_int y K f U) (app_int y K g U)]
  map_smul' c f := by
    ext U
    simp only [ContinuousMap.coe_mk,ContinuousMap.smul_apply,smul_eq_mul,RingHom.id_apply,
      mul_left_comm (K _),integral_const_mul]

theorem operate_mono (h : 0 ≤ K) : Monotone (operate y K) := by
  intro f g l U
  exact integral_mono (app_int y K f U) (app_int y K g U) fun V =>
    mul_le_mul_of_nonneg_left (l _) (h _)

theorem operate_le {J : PairKernel G N} (h : K ≤ J) {f : Obs G N} (hf : 0 ≤ f) :
    operate y K f ≤ operate y J f := by
  intro U
  exact integral_mono (app_int y K f U) (app_int y J f U) fun V =>
    mul_le_mul_of_nonneg_right (h _) (hf _)

theorem operate_add (J : PairKernel G N) (f : Obs G N) :
    operate y (K+J) f = operate y K f + operate y J f := by
  ext U
  change (∫ V, (K (U,V)+J (U,V))*f (changeAt y U V) ∂base G N) = _
  simp only [add_mul,integral_add (app_int y K f U) (app_int y J f U)]
  rfl

#print axioms operate
#print axioms operate_mono
#print axioms operate_le
#print axioms operate_add
end ObliqueWilson.Time.Transfer
