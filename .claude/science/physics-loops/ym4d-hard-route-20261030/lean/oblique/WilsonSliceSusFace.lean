import WilsonSliceSusWing

/-!
Both kinds of plaquettes belong to their corresponding submodules.
The origin of a face containing time moves by one extra lattice step.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Columns
open Fold Wave Response
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ)

def disp (p : Face N) : ZMod N := if p.val.2.1 = 2 ∨ p.val.2.2 = 2 then 1 else 0
def addSite (x : Site N) (p : Face N) : Face N := ⟨(x+p.val.1,p.val.2),p.property⟩

omit [NeZero N] in
theorem apply_tr (x : Site N) (g : Obs G N) (U : Field G N) :
    tr x g U = g (Fold.move x U) := rfl

omit [NeZero N] in
theorem tr_face (x : Site N) (p : Face N) :
    tr x (Response.face p) = Response.face (addSite x p) := by
  ext U
  obtain ⟨⟨y,a,b⟩,l⟩ := p
  rw [apply_tr]
  simp only [Response.face,ContinuousMap.coe_mk]
  simp only [YangMills.Wilson.energy,Fold.move,addSite,add_assoc]

omit [NeZero N] in
theorem near_face (p : Face N) (h : p.val.1 2 = -1 ∨ p.val.1 2 = 0) : near (Response.face p) := by
  intro U V e
  obtain ⟨⟨x,a,b⟩,l⟩ := p
  change x 2 = -1 ∨ x 2 = 0 at h
  have t (j : Fin 4) : U (x+Pi.single j 1) = V (x+Pi.single j 1) := by
    apply e
    rcases Slab.inc x j with y|y <;> rcases h with k|k <;> simp [y,k]
  have q := e x (h.imp_right Or.inl)
  simp only [Response.face,ContinuousMap.coe_mk,YangMills.Wilson.energy,t,q]

omit [NeZero N] in
theorem reflect_face (p : Face N) (u : ZMod N) :
    theta u (Response.face p) = slide 2 (-disp p+2*u-2*p.val.1 2) (Response.face p) := by
  rw [slide,tr_face]
  ext U
  change energy G (Time.reflect u U) p = energy G U _
  rw [energy_rev u (su_symm 2 (by decide)) (su_cyclic 2 (by decide))]
  apply congrArg (energy G U)
  apply Subtype.ext
  simp only [Time.face,addSite,Prod.mk.injEq,and_true]
  funext i
  by_cases a : i = 2
  · subst i
    by_cases k : p.val.2.1 = 2 ∨ p.val.2.2 = 2 <;>
      simp [rev,disp,k] <;> ring
  by_cases k : p.val.2.1 = 2 ∨ p.val.2.2 = 2 <;> simp [rev,k,a]

omit [NeZero N] in
theorem fits_face (p : Face N) (h : p.val.1 2 = 0) : Response.face p ∈ wing (disp p) := by
  let q := addSite (Pi.single 2 (-disp p)) p
  have e : slide 2 (-disp p) (Response.face p) = Response.face q := tr_face _ _
  have y : q.val.1 2 = -disp p := by simp [q,addSite,h]
  have r : q.val.1 2 = -1 ∨ q.val.1 2 = 0 := by rw [y,disp]; split <;> simp
  refine ⟨near_face p (Or.inr h),e.symm ▸ near_face q r,fun u => ⟨?_,?_⟩⟩
  · rw [reflect_face,h,mul_zero,sub_zero]
  rw [e,reflect_face,y,show disp q = disp p from rfl,← e,← slide_add]
  congr 2
  ring

omit [NeZero N] in
theorem rotated_face (j : Fin 4) (p : Face N) :
    rotate j (Response.face p) = Response.face (renamed j p) := by
  ext U
  exact rename_energy j U p

omit [NeZero N] in
theorem fits_const (c : ℝ) (a : ZMod N) : ContinuousMap.const _ c ∈ wing a :=
  ⟨fun _ _ _ => rfl,fun _ _ _ => rfl,fun _ => ⟨rfl,rfl⟩⟩

theorem fits_plaquette (p : Face N) (j : Fin 4) (hp : p.val.1 j = 0)
    (x : Site N) (hx : x j = 0) :
    rotate j (tr x (Curvature.centered β p)) ∈ wing (disp (renamed j p)) := by
  rw [Curvature.centered,map_sub,map_sub,tr_face,rotated_face]
  apply Submodule.sub_mem
  · exact fits_face (renamed j (addSite x p)) (by simp [renamed,site,addSite,hx,hp])
  exact fits_const _ _

#print axioms fits_face
#print axioms fits_plaquette

end ObliqueWilson.Time.Columns
