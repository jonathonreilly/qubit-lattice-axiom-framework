import WilsonAverage
import WilsonPredict

/-!
Orthogonal projection on arbitrary retained layers for the actual
Wilson law. The reflection acts on functions of the field.
-/
noncomputable section
open YangMills.Wilson MeasureTheory
namespace ObliqueWilson.Wave
open Fold
variable {N : ℕ} {G : GaugeModel}

abbrev Obs (G : GaugeModel) (N : ℕ) := C(Field G N, ℝ)

variable [NeZero N] [SecondCountableTopology G.Carrier] (μ : Measure (Field G N)) [IsFiniteMeasure μ]
theorem mul_int (f g : Obs G N) : Integrable (fun U => f U * g U) μ :=
  (f.continuous.mul g.continuous).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)

def test (g : Obs G N) : Obs G N →ₗ[ℝ] ℝ where
  toFun f := ∫ U, f U * g U ∂μ
  map_add' f h := by
    simp only [ContinuousMap.add_apply,add_mul]
    rw [integral_add (mul_int μ f g) (mul_int μ h g)]
  map_smul' c f := by
    simp only [ContinuousMap.smul_apply,smul_eq_mul,mul_assoc,integral_const_mul,RingHom.id_apply]

theorem symmetry (g f : Obs G N) : test μ g f = test μ f g := by
  change (∫ U, f U * g U ∂μ) = ∫ U, g U * f U ∂μ
  simp only [mul_comm]

def square : Form (Obs G N) where
  q f := test μ f f
  pos f := integral_nonneg fun _ => mul_self_nonneg _
  scale c f := by
    rw [map_smul,symmetry,map_smul,smul_eq_mul,smul_eq_mul,sq,mul_assoc]
  para f g := by
    rw [map_sub,map_add,symmetry _ (f-g) f,symmetry _ (f-g) g,
      symmetry _ (f+g) f,symmetry _ (f+g) g,map_add,map_add,map_sub,map_sub]
    ring

theorem min_square (f g : Obs G N) (h : test μ g f = (square μ).q g) :
    (square μ).q g ≤ (square μ).q f := by
  have a := (square μ).pos (f-g)
  change 0 ≤ test μ (f-g) (f-g) at a
  change test μ g f = test μ g g at h
  rw [map_sub,symmetry _ (f-g) f,symmetry _ (f-g) g,map_sub,map_sub,symmetry μ f g,h] at a
  change test μ g g ≤ test μ f f
  linarith

variable (d : Depth N) (K : ℕ → Bool) (ct : Continuous G.normalizedRealTrace) (β : ℝ)

def project : Module.End ℝ (Obs G N) where
  toFun f := ⟨fun U => marginal d K (fun V => weight β V * f V) U /
    marginal d K (weight β) U,
    (marginal_cont d K ((weight_cont ct β).mul f.continuous)).div
      (marginal_cont d K (weight_cont ct β))
      (fun U => (marginal_pos d K (weight_cont ct β) (fun _ => Real.exp_pos _) U).ne')⟩
  map_add' f g := by
    ext U
    have c : Continuous (sew (G := G) d K U) :=
      (sew_cont d K).comp (continuous_const.prodMk continuous_id)
    have i (a : Obs G N) : Integrable
        (fun V => weight β (sew d K U V) * a (sew d K U V)) (base G N) :=
      (((weight_cont ct β).mul a.continuous).comp c).integrable_of_hasCompactSupport
        (HasCompactSupport.of_compactSpace _)
    simp only [ContinuousMap.add_apply,ContinuousMap.coe_mk,marginal,mul_add,
      integral_add (i f) (i g),add_div]
  map_smul' r f := by
    ext U
    simp only [ContinuousMap.smul_apply,ContinuousMap.coe_mk,smul_eq_mul,marginal,
      RingHom.id_apply,mul_left_comm (weight β _) r,integral_const_mul,mul_div_assoc]

theorem project_kept (f : Obs G N) : Kept d K (project d K ct β f) := by
  intro U V
  change marginal d K (fun W => weight β W * f W) (sew d K U V) /
    marginal d K (weight β) (sew d K U V) = _
  rw [marginal_kept _ _ _ U V,marginal_kept _ _ _ U V]
  rfl

variable [IsProbabilityMeasure (law G N β)]

theorem project_test (f g : Obs G N) (hk : Kept d K g) :
    test (law G N β) g (project d K ct β f) = test (law G N β) g f := by
  let a := project d K ct β f
  have kp : Kept d K (fun U => a U * g U) := by
    intro U V
    simp only [a,project_kept d K ct β f U V,hk U V]
  change (∫ U, a U * g U ∂law G N β) = ∫ U, f U * g U ∂law G N β
  rw [law_int ct,law_int ct,← marginal_int d K (weight_cont ct β) (f := fun U => a U * g U)
    (a.continuous.mul g.continuous) kp]
  congr 1
  simp_rw [← mul_assoc]
  rw [← marginal_int d K (w := fun U => weight β U * f U) ((weight_cont ct β).mul f.continuous) g.continuous hk]
  apply integral_congr_ae
  filter_upwards with U
  have p := marginal_pos d K (weight_cont ct β) (fun _ => Real.exp_pos _) U
  change marginal d K (weight β) U *
    (marginal d K (fun V => weight β V * f V) U / marginal d K (weight β) U) * g U = _
  rw [mul_div_cancel₀ _ p.ne']

def reflect : Module.End ℝ (Obs G N) := (2:ℝ) • project d K ct β - 1

theorem reflect_iso (f : Obs G N) :
    (square (law G N β)).q (reflect d K ct β f) = (square (law G N β)).q f := by
  let g := project d K ct β f
  let m := law G N β
  have a : test m g g = test m g f := project_test d K ct β f g (project_kept d K ct β f)
  change test m ((2:ℝ) • g - f) ((2:ℝ) • g - f) = test m f f
  rw [map_sub,map_smul,symmetry _ (_ - _) g,symmetry _ (_ - _) f,map_sub,map_smul,
    map_sub,map_smul,symmetry m f g,a]
  simp only [smul_eq_mul]
  ring

#print axioms min_square
#print axioms project_test
#print axioms reflect_iso
end ObliqueWilson.Wave
