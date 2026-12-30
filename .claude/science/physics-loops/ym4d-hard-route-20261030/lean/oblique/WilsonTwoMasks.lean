import WilsonMomentRate

/-!
Pass from prediction in absolute first moment to prediction in
mean square by alternating two conditional expectations. A bound
on odd functions of a single layer can be used in each direction.
-/
noncomputable section
open MeasureTheory YangMills.Wilson
namespace ObliqueWilson.Wave.Band
open Fold
variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (d : Depth N) (ct : Continuous G.normalizedRealTrace) (s : SymmTrace G)
  (β : ℝ) [IsProbabilityMeasure (law G N β)]

def relative (E O : ℕ → Bool) (r : ℝ) : Prop :=
  ∀ f v : Obs G N, Kept d E f → Kept d O v → antisymmetric f → (∀ U, |v U| ≤ 1) →
    test (law G N β) v f ≤ r * mass β f

theorem mass_project {E O : ℕ → Bool} {r : ℝ} (cmp : relative (G := G) d β E O r)
    (f : Obs G N) (kf : Kept d E f) (af : antisymmetric f) :
    mass β (project d O ct β f) ≤ r * mass β f := by
  let μ := law G N β
  let g := project d O ct β f
  by_contra! bad
  let ε := (mass β g - r*mass β f)/2
  have ep : 0 < ε := half_pos (sub_pos.mpr bad)
  let v : Obs G N := ⟨fun U => signAt ε (g U),
    g.continuous.div (g.continuous.abs.add continuous_const)
      fun U => ne_of_gt (show 0 < |g U|+ε by positivity)⟩
  have kv : Kept d O v := fun U V => congrArg (signAt ε) (project_kept d O ct β f U V)
  have h : test μ v g ≤ r * mass β f :=
    (project_test d O ct β f v kv).le.trans (cmp f v kf kv af (fun _ => sign_bound ep _))
  have i := g.continuous.abs.integrable_of_hasCompactSupport (μ := μ)
    (HasCompactSupport.of_compactSpace _)
  have j := mul_int μ g v
  have b : Integrable (fun _ => ε) μ := integrable_const _
  have a := integral_mono i (j.add b) fun U => by
    change |g U| ≤ g U * signAt ε (g U) + ε
    simpa only [sub_self,abs_zero,mul_zero,zero_mul,add_zero,mul_comm] using sign_error ep (g U) (g U)
  rw [integral_add' j b,integral_const,show μ.real Set.univ = 1 by simp [μ],one_smul] at a
  change mass β g ≤ test μ v g + ε at a
  change r*mass β f < mass β g at bad
  unfold ε at a
  linarith only [a,h,bad]

theorem self_project (E : ℕ → Bool) :
    adj (law G N β) (project d E ct β) (project d E ct β) := by
  intro f g
  rw [← project_test d E ct β g _ (project_kept d E ct β f),symmetry,
    project_test d E ct β f _ (project_kept d E ct β g),symmetry]

include s in
theorem two_masks {E O : ℕ → Bool} {r : ℝ} (rp : 0 < r)
    (forward : relative (G := G) d β E O r) (backward : relative (G := G) d β O E r)
    (f : Obs G N) (kf : Kept d E f) (af : antisymmetric f) :
    (square (law G N β)).q (project d O ct β f) ≤ r^2 * (square (law G N β)).q f := by
  let μ := law G N β
  let L := project d E ct β
  let M := project d O ct β
  let T := L * M * L
  have sym : adj μ T T := by
    have a := self_project d ct β E
    have h := (a.mul (self_project d ct β O)).mul a
    rwa [← mul_assoc] at h
  have decay (n : ℕ) : Kept d E ((T^n) f) ∧ antisymmetric ((T^n) f) ∧
      mass β ((T^n) f) ≤ (r^2)^n * mass β f := by
    induction n with
    | zero => simpa using And.intro kf af
    | succ n ih =>
      let u := (T^n) f
      obtain ⟨ku,au,h⟩ := ih
      have k : Kept d O (M u) := project_kept d O ct β _
      have o : antisymmetric (M u) := project_odd d ct β s O au
      rw [pow_succ',Module.End.mul_apply]
      change Kept d E (L (M (L u))) ∧ antisymmetric (L (M (L u))) ∧
        mass β (L (M (L u))) ≤ _
      rw [show L u = u from fixed d ct β ku]
      refine ⟨project_kept d E ct β _,project_odd d ct β s E o,?_⟩
      refine (mass_project d ct β backward _ k o).trans ?_
      have a := (mass_project d ct β forward _ ku au).trans (mul_le_mul_of_nonneg_left h rp.le)
      exact (mul_le_mul_of_nonneg_left a rp.le).trans_eq (by rw [pow_succ]; ring)
  have e : test μ f (T f) = (square μ).q (M f) := by
    change test μ f (L (M (L f))) = test μ (M f) (M f)
    rw [show L f = f from fixed d ct β kf,project_test d E ct β _ _ kf,
      project_test d O ct β f _ (project_kept d O ct β f),symmetry]
  exact e.ge.trans (moment_rate β T sym f (sq_pos_of_pos rp) fun n => (decay n).2.2)

#print axioms mass_project
#print axioms self_project
#print axioms two_masks
end ObliqueWilson.Wave.Band
