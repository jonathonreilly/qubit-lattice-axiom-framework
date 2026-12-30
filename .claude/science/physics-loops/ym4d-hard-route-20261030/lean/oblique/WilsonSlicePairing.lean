import WilsonSliceSplit

/-!
Use the same normalization for both paths. Their cross pairing
is one. Their respective squared norms need not be one.
-/
noncomputable section
open MeasureTheory YangMills.Wilson
namespace ObliqueWilson.Time.Split
open Fold Wave

variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (β : ℝ)

def Z (G : GaugeModel) (N : ℕ) [NeZero N] (β : ℝ) :=
  ∫ U, weight β U ∂base G N

def dot (f : Obs G N) : Obs G N →ₗ[ℝ] ℝ :=
  (Z G N β)⁻¹ • test (base G N) f

def mass (f : Obs G N) := dot β f f

theorem sym (f g : Obs G N) : dot β f g = dot β g f := by
  simp only [dot,LinearMap.smul_apply,symmetry (base G N) f g]

theorem positive (f : Obs G N) : 0 ≤ mass β f := by
  have z : 0 ≤ Z G N β := integral_nonneg fun _ => (Real.exp_pos _).le
  exact mul_nonneg (inv_nonneg.mpr z) ((square (base G N)).pos f)

theorem cs (f g : Obs G N) : dot β f g ^ 2 ≤ mass β f * mass β g := by
  apply Orbit.quad (positive β f)
  intro t
  have h := positive β (t • f - g)
  unfold mass at *
  rw [map_sub,map_smul,sym β (_-_) f,sym β (_-_) g,map_sub,map_smul,
    map_sub (dot β g),map_smul,sym β g f] at h
  simp only [smul_eq_mul] at h
  linarith only [h]

theorem bound (f g : Obs G N) :
    dot β f g ≤ Real.sqrt (mass β f * mass β g) :=
  (le_abs_self _).trans (by rw [← Real.sqrt_sq_eq_abs]; exact Real.sqrt_le_sqrt (cs β f g))

theorem carry (f g v : Obs G N) : dot β (f*v) g = dot β f (g*v) := by
  change _ * (∫ U, g U * (f U * v U) ∂base G N) =
    _ * (∫ U, g U * v U * f U ∂base G N)
  congr 1
  apply integral_congr_ae
  filter_upwards with U
  ring

structure Paths (d : Depth N) (ct : Continuous G.normalizedRealTrace) (β : ℝ) where
  S : Obs G N
  L : Obs G N
  combine : ∀ U, S U * L U = marginal d wall (weight β) U

variable (d : Depth N) (ct : Continuous G.normalizedRealTrace)

def balance (t : ℝ) (ht : t ≠ 0) : Paths d ct β where
  S := t • path d β ct true
  L := t⁻¹ • path d β ct false
  combine U := by
    simp only [ContinuousMap.smul_apply,smul_eq_mul]
    rw [mul_mul_mul_comm, mul_inv_cancel₀ ht,one_mul,factorize]

variable {β d ct} (p : Paths d ct β)

theorem Paths.pair [IsProbabilityMeasure (law G N β)] (v f : Obs G N) (hv : Kept d wall v) (hf : Kept d wall f) :
    dot β (p.S*v) (p.L*f) = test (law G N β) v f := by
  have k : Kept d wall (fun U => f U * v U) := by
    intro U V
    simp only [hv U V,hf U V]
  change (Z G N β)⁻¹ * (∫ U, p.L U * f U * (p.S U * v U) ∂base G N) =
    ∫ U, f U * v U ∂law G N β
  rw [law_int ct,← marginal_int d wall (f := fun U => f U * v U) (weight_cont ct β)
    (f.continuous.mul v.continuous) k,div_eq_inv_mul]
  congr 1
  apply integral_congr_ae
  filter_upwards with U
  rw [← p.combine]
  ring

theorem Paths.unit [IsProbabilityMeasure (law G N β)] : dot β p.S p.L = 1 := by
  have h : Kept d wall (G := G) (1 : Obs G N) := fun _ _ => rfl
  have e := p.pair 1 1 h h
  rw [mul_one,mul_one] at e
  rw [e]
  change (∫ _U, (1:ℝ) * 1 ∂law G N β) = 1
  simp

#print axioms cs
#print axioms carry
#print axioms Paths.pair
#print axioms Paths.unit
end ObliqueWilson.Time.Split
