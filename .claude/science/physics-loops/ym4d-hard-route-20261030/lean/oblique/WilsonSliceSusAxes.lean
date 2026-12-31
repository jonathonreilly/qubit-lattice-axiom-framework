import WilsonSliceSusPositive

/-!
Exchange the chosen coordinate with time. A face whose two
directions become unordered is traversed with reversed orientation.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Columns
open Fold Wave Response
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ)

variable (j : Fin 4)
def swap := Equiv.swap j (2:Fin 4)
def site (x : Site N) : Site N := fun i => x (swap j i)
def field (U : Field G N) : Field G N := fun x i => U (site j x) (swap j i)

@[simp] theorem swap_swap (i : Fin 4) : swap j (swap j i) = i := Equiv.swap_apply_self _ _ _
@[simp] theorem swap_two : swap j 2 = j := Equiv.swap_apply_right _ _
@[simp] theorem swap_self : swap j j = 2 := Equiv.swap_apply_left _ _

omit [NeZero N] in
@[simp] theorem twice_site (x : Site N) : site j (site j x) = x := by
  funext i
  simp [site]

omit [NeZero N] in
@[simp] theorem twice_field (U : Field G N) : field j (field j U) = U := by
  funext x i
  simp [field]

omit [NeZero N] in
@[simp] theorem site_add (x y : Site N) : site j (x+y) = site j x + site j y := rfl

omit [NeZero N] in
@[simp] theorem site_single (a : Fin 4) (r : ZMod N) :
    site j (Pi.single a r) = Pi.single (swap j a) r := by
  funext b
  have eq : swap j b = a ↔ b = swap j a := by
    rw [← (swap j).injective.eq_iff (a:=b) (b:=swap j a),swap_swap]
  simp [site,Pi.single_apply,eq]

theorem ordered (a b : Fin 4) (h : a < b) :
    min (swap j a) (swap j b) < max (swap j a) (swap j b) := by
  rcases ((swap j).injective.ne h.ne).lt_or_gt with l|l
  · rwa [min_eq_left l.le,max_eq_right l.le]
  · rwa [min_eq_right l.le,max_eq_left l.le]

def renamed (p : Face N) : Face N :=
  ⟨(site j p.val.1,min (swap j p.val.2.1) (swap j p.val.2.2),
    max (swap j p.val.2.1) (swap j p.val.2.2)),ordered j _ _ p.property⟩

omit [NeZero N] in
theorem twice_face (p : Face N) : renamed j (renamed j p) = p := by
  obtain ⟨⟨x,a,b⟩,h⟩ := p
  change a < b at h
  apply Subtype.ext
  rcases le_total (swap j a) (swap j b) with ha|ha
  · simp [renamed,min_eq_left ha,max_eq_right ha,min_eq_left h.le,max_eq_right h.le]
  · simp [renamed,min_eq_right ha,max_eq_left ha,min_eq_right h.le,max_eq_left h.le]

omit [NeZero N] in
theorem rename_energy (U : Field G N) (p : Face N) :
    energy G (field j U) p = energy G U (renamed j p) := by
  obtain ⟨⟨x,a,b⟩,h⟩ := p
  rcases le_total (swap j a) (swap j b) with ha|ha
  · simp [YangMills.Wilson.energy,field,renamed,min_eq_left ha,max_eq_right ha]
  · simp only [renamed,YangMills.Wilson.energy,field,site_single,site_add,min_eq_right ha,max_eq_left ha]
    have s : SymmTrace G := su_symm 2 (by decide)
    rw [← s]
    simp only [mul_inv_rev,inv_inv,mul_assoc]

theorem rename_action (U : Field G N) : action G (field j U) = action G U := by
  let e : Equiv.Perm (Face N) := ⟨renamed j,renamed j,twice_face j,twice_face j⟩
  unfold action
  simp_rw [rename_energy]
  exact Equiv.sum_comp e (energy G U)

omit [NeZero N] in
theorem field_cont : Continuous (field (N:=N) j) := by unfold field; fun_prop

theorem rename_int (f : Field G N → ℝ) :
    (∫ U, f (field j U) ∂law G N β) = ∫ U, f U ∂law G N β := by
  have : Measure.IsHaarMeasure (haar G) := by unfold haar; infer_instance
  have : Measure.IsHaarMeasure (base G N) := by unfold base; infer_instance
  let m : Field G N →* Field G N := ⟨⟨field j,rfl⟩,fun _ _ => rfl⟩
  have h : MeasurePreserving m (base G N) (base G N) :=
    MonoidHom.measurePreserving (show Continuous m from field_cont j)
      (fun U => ⟨field j U,twice_field j U⟩) rfl
  let e : Field G N ≃ᵐ Field G N :=
    ⟨⟨field j,field j,twice_field j,twice_field j⟩,h.measurable,h.measurable⟩
  have hp : MeasurePreserving e (base G N) (base G N) := h
  rw [law_int ct,law_int ct,← hp.integral_comp' (fun U => weight β U * f U)]
  simp only [e,MeasurableEquiv.coe_mk,Equiv.coe_fn_mk,weight,rename_action]

def rotate : Module.End ℝ (Obs G N) where
  toFun f := ⟨fun U => f (field j U),f.continuous.comp (field_cont j)⟩
  map_add' _ _ := rfl
  map_smul' _ _ := rfl

omit [NeZero N] in
theorem rotate_tr (x : Site N) (g : Obs G N) :
    rotate j (tr x g) = tr (site j x) (rotate j g) := by
  ext U
  change g (Fold.move x (field j U)) = g (field j (Fold.move (site j x) U))
  apply congrArg g
  funext y i
  simp only [Fold.move,field,site_add]

theorem rotate_cross (f g : Obs G N) (u : ZMod N) :
    cross β j f g u = cross β 2 (rotate j f) (rotate j g) u := by
  have e : bil β (rotate j f) (rotate j (slide j u g)) = bil β f (slide j u g) :=
    rename_int β j (fun U => slide j u g U * f U)
  rw [slide,rotate_tr,site_single,swap_self] at e
  exact e.symm

#print axioms rename_action
#print axioms rotate_cross

end ObliqueWilson.Time.Columns
