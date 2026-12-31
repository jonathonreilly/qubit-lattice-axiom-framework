import WilsonPlaneBudget

/-!
Glue the two marginals independently conditional on their shared
links. Keep Haar measure on the remaining links. This gives a trial
expectation for a comparison in the reverse entropy direction.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Information.Junction
open Fold Wave Split Strip

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (m : Diagram N) (ct : Continuous G.normalizedRealTrace) (β : ℝ)

def joint : Obs G N :=
  ⟨fun U => m.D.density ct β U * (m.A.density ct β U / m.E.density ct β U),
    (m.D.density ct β).continuous.mul ((m.A.density ct β).continuous.div
      (m.E.density ct β).continuous (fun U => (m.E.pos ct β U).ne'))⟩

theorem joint_pos (U : Field G N) : 0 < joint m ct β U :=
  mul_pos (m.D.pos ct β _) (div_pos (m.A.pos ct β _) (m.E.pos ct β _))

def trial : Obs G N →ₗ[ℝ] ℝ :=
  (Split.Z G N β)⁻¹ • test (base G N) (joint m ct β)

theorem value (f : Obs G N) :
    trial m ct β f = (∫ U, joint m ct β U * f U ∂base G N) / Split.Z G N β := by
  rw [trial,LinearMap.smul_apply,smul_eq_mul,inv_mul_eq_div,symmetry]
  rfl

variable [IsProbabilityMeasure (law G N β)]

theorem separated {f g : Obs G N} (hf : m.D.reads f) (hg : m.A.reads g) :
    trial m ct β (f*g) = test (law G N β) f (m.E.given ct β g) := by
  let t := m.E.given ct β g
  let a : Obs G N := ⟨fun U => m.A.density ct β U / m.E.density ct β U * g U,
    ((m.A.density ct β).continuous.div (m.E.density ct β).continuous
      (fun U => (m.E.pos ct β U).ne')).mul g.continuous⟩
  have b : m.D.avg a = t := by
    ext U
    rw [show t U = _ from (m.E.evaluate m.A ct β U m.ea _ hg).symm]
    apply integral_congr_ae
    filter_upwards with V
    have k : m.A.reads a := by
      intro X Y
      have s : m.E.reads (m.E.density ct β) := marginal_kept _ _ _
      have v : m.A.reads (m.A.density ct β) := marginal_kept _ _ _
      simp only [a,ContinuousMap.coe_mk,v X Y,
        m.E.reads_mono _ m.ea s X Y,hg X Y]
    change a (m.D.join U V) = _
    rw [m.restrict k]
    have k' : m.E.reads (m.E.density ct β) := marginal_kept _ _ _
    simp only [a,ContinuousMap.coe_mk,k' U V,Region.conditional]
  have r : m.D.reads (t*f) := product
    (m.E.reads_mono _ m.ed (project_kept _ _ _ _ _)) hf
  have k : m.D.reads (m.D.density ct β * f) := product (marginal_kept _ _ _) hf
  rw [value]
  change _ = ∫ U, (t*f) U ∂law G N β
  rw [law_int ct,← marginal_int m.D.d m.D.k (weight_cont ct β) (t*f).continuous r]
  change _ = (∫ U, m.D.density ct β U * (t*f) U ∂base G N) / Split.Z G N β
  congr 1
  calc
    _ = ∫ U, a U * (m.D.density ct β * f) U ∂base G N := by
      apply integral_congr_ae
      filter_upwards with U
      simp only [joint,a,ContinuousMap.coe_mk,ContinuousMap.mul_apply]
      ring
    _ = ∫ U, m.D.avg a U * (m.D.density ct β * f) U ∂base G N :=
      (marginal_int m.D.d m.D.k a.continuous (m.D.density ct β * f).continuous k).symm
    _ = _ := by
      rw [b]
      apply integral_congr_ae
      filter_upwards with U
      simp only [ContinuousMap.mul_apply]
      ring

theorem right {g : Obs G N} (hg : m.A.reads g) :
    trial m ct β g = ∫ U, g U ∂law G N β := by
  have a := separated m ct β (f:=1) (fun _ _ => rfl) hg
  rw [one_mul] at a
  rw [a]
  change (∫ U, m.E.given ct β g U * 1 ∂law G N β) = _
  simp only [mul_one,m.E.mean ct β]

theorem left {f : Obs G N} (hf : m.D.reads f) :
    trial m ct β f = ∫ U, f U ∂law G N β := by
  have a := separated m ct β hf (g:=1) (fun _ _ => rfl)
  have e : m.E.given ct β 1 = (1 : Obs G N) := by
    ext U
    rw [← m.E.evaluate m.A ct β U m.ea 1 (fun _ _ => rfl)]
    simpa only [ContinuousMap.one_apply,mul_one] using m.E.normalize m.A ct β U m.ea
  rw [mul_one,e,symmetry] at a
  rw [a]
  change (∫ U, f U * 1 ∂law G N β) = _
  simp only [mul_one]

theorem mass : trial m ct β 1 = 1 := by
  rw [right m ct β (g:=1) (fun _ _ => rfl)]
  simp

omit [IsProbabilityMeasure (law G N β)] in
theorem ordered {f g : Obs G N} (h : ∀ U, f U ≤ g U) :
    trial m ct β f ≤ trial m ct β g := by
  rw [value,value]
  exact div_le_div_of_nonneg_right (integral_mono (mul_int _ _ _) (mul_int _ _ _)
    (fun U => mul_le_mul_of_nonneg_left (h U) (joint_pos _ _ _ U).le)) (Z_pos G ct N β).le

#print axioms joint_pos
#print axioms mass
#print axioms separated
end ObliqueWilson.Time.Information.Junction
