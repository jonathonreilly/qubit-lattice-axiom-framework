import ArmSewn

/-! A complete spatial layer of free plaquette bases. The
temporal neighbors of layer two miss both walls. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

namespace Raw
open ObliqueWilson.Local
variable (D : Region N)

def atTwo (x : ZMod N × ZMod N × ZMod N) : Face N :=
  ⟨(![x.1,x.2.1,2,x.2.2],0,1), by change (0:Fin 4) < 1; decide⟩

omit [NeZero N] in
theorem atTwo_inj : Function.Injective (atTwo (N:=N)) := by
  intro x y h
  apply Prod.ext
  · exact congrArg (fun q : Face N => q.val.1 0) h
  apply Prod.ext
  · exact congrArg (fun q : Face N => q.val.1 1) h
  exact congrArg (fun q : Face N => q.val.1 3) h

def layer (N : ℕ) [NeZero N] : Finset (Face N) := univ.image atTwo

theorem count_layer : (layer N).card = N^3 := by
  rw [layer,card_image_of_injective _ atTwo_inj,card_univ,Fintype.card_prod,
    Fintype.card_prod,ZMod.card]
  ring

theorem free_layer (A : Slab N) (l : A.a = 5) :
    Free (Information.both A) (layer N) := by
  have a := A.span
  have b := A.right
  have e : (2 : ZMod N).val = 2 := by
    simpa using ZMod.val_natCast_of_lt (show 2 < N by omega)
  intro p hp y hy
  obtain ⟨x,_,rfl⟩ := mem_image.mp hp
  have k : ((atTwo x).val.1 2).val = 2 := e
  have h := Patch.neighbour hy 2 (by omega) (by omega)
  rw [at_both]
  omega

#print axioms atTwo_inj
#print axioms count_layer
#print axioms free_layer
end Raw
end Arm
end ObliqueWilson.Time.Shear.Ward
