import WilsonPlaneRotate

/-! Compensated local changes cancel exactly in the strip integral.
They can be used simultaneously at all separated origins. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Information.Junction
open Fold Wave Split Strip

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)
variable (r : Fin 4 → G.Carrier) (δ : ℝ) (L : Slab N)
  {g : Obs G N}

def factor (x : Site N) : Obs G N := 1 + δ • (1 - relative ct β r x)

omit [SecondCountableTopology G.Carrier] in
theorem change_part {x : Site N} (near : L.a < (x 2).val) (far : (x 2).val < L.b)
    (U : Field G N) : piece L.depth β true U * relative ct β r x U =
      piece L.depth β true (changeLinks r x U) := by
  have e : piece L.depth β false U = piece L.depth β false (changeLinks r x U) := by
    apply localize
    intro y hy
    apply fixed
    rw [lower] at hy
    rintro rfl
    omega
  change _ * (weight β (changeLinks r x U) / weight β U) = _
  rw [← pieces L.depth,← pieces L.depth,e]
  have a : 0 < piece L.depth β true U := Real.exp_pos _
  have b : 0 < piece L.depth β false (changeLinks r x U) := Real.exp_pos _
  field_simp

theorem insert_one {x : Site N} (near : L.a < (x 2).val) (far : (x 2).val < L.b)
    (hg : ∀ U, g (changeLinks r x U) = g U) :
    (one N L.a).avg (part L.depth ct β true * g * factor ct β r δ x) =
      (one N L.a).avg (part L.depth ct β true * g) := by
  let A := one N L.a
  let f := part L.depth ct β true * g
  have e (U V : Field G N) : A.join U (changeLinks r x V) = changeLinks r x (A.join U V) := by
    funext y i
    by_cases h : y = x
    · subst y
      have k : ¬A.has x := by unfold A; rw [has]; omega
      unfold Region.has at k
      simp [Region.join,sew,changeLinks,k]
    by_cases hy : A.k (A.d.r y) <;> simp [Region.join,sew,changeLinks,h,hy]
  have b (W : Field G N) : (f * factor ct β r δ x) W =
      f W + δ*(f W - f (changeLinks r x W)) := by
    have u : f (changeLinks r x W) = f W * relative ct β r x W := by
      simp only [f,ContinuousMap.mul_apply,part,ContinuousMap.coe_mk,hg,
        mul_right_comm (piece L.depth β true W) (g W),change_part ct β r L near far]
    rw [u]
    simp only [ContinuousMap.mul_apply,factor,ContinuousMap.add_apply,
      ContinuousMap.one_apply,ContinuousMap.smul_apply,ContinuousMap.sub_apply,smul_eq_mul]
    ring
  ext U
  let a : Field G N → ℝ := fun V => f (A.join U V)
  have c : Continuous a := f.continuous.comp ((sew_cont A.d A.k).comp
    (continuous_const.prodMk continuous_id))
  have i := integrable (base G N) c
  have j : Integrable (fun V => a (changeLinks r x V)) (base G N) :=
    integrable _ (c.comp (change_cont r x))
  change (∫ V, (f * factor ct β r δ x) (A.join U V) ∂base G N) = ∫ V, a V ∂base G N
  simp_rw [b,← e]
  change (∫ V, a V + δ*(a V - a (changeLinks r x V)) ∂base G N) = _
  rw [integral_add i ((i.sub' j).const_mul _),integral_const_mul,integral_sub i j,
    change_int,sub_self,mul_zero,add_zero]

theorem insert_all (hg : (one N L.b).reads g) (D : Finset (Face N))
    (sep : Response.spaced D) (loc : ∀ p ∈ D, L.a < (p.val.1 2).val ∧ (p.val.1 2).val < L.b) :
    admissible ct β L g (∏ p ∈ D, factor ct β r δ p.val.1) := by
  induction D using Finset.induction_on with
  | empty => simp [admissible,Strip.send]
  | @insert p D np ih =>
    obtain ⟨a,b⟩ := loc p (mem_insert_self _ _)
    let F := ∏ q ∈ D, factor ct β r δ q.val.1
    have same (U : Field G N) : (g*F) (changeLinks r p.val.1 U) = (g*F) U := by
      have ge : g (changeLinks r p.val.1 U) = g U := by
        symm
        apply Band.same_kept _ hg
        intro y hy
        apply fixed
        rintro rfl
        have k := (has _ _).mp hy
        omega
      rw [ContinuousMap.mul_apply,ContinuousMap.mul_apply,ge]
      congr 1
      unfold F
      rw [ContinuousMap.prod_apply,ContinuousMap.prod_apply]
      apply prod_congr rfl
      intro q hq
      have d := sep q (mem_insert_of_mem hq) p (mem_insert_self _ _) (by
        rintro rfl; exact np hq)
      simp only [factor,ContinuousMap.add_apply,ContinuousMap.smul_apply,
        ContinuousMap.sub_apply,ContinuousMap.one_apply,
        relative_far ct β r q.val.1 d (fixed r p.val.1 U)]
    rw [prod_insert np,mul_comm (factor _ _ _ _ _)]
    unfold admissible
    rw [← mul_assoc,mul_assoc (part _ _ _ _) g,insert_one ct β r δ L a b same,← mul_assoc]
    exact ih (fun i hi j hj => sep i (mem_insert_of_mem hi) j (mem_insert_of_mem hj))
      (fun i hi => loc i (mem_insert_of_mem hi))

#print axioms change_part
#print axioms insert_one
#print axioms insert_all
end ObliqueWilson.Time.Information.Junction
