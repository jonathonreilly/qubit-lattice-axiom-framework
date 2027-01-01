import Thermal.TurnFrame

namespace GapChain.Thermal
open Wilson
noncomputable section

variable {R : Box}

variable {hv : R.Valid} {m : ℕ} {d : Fin 3} {g : SU2} {a : Gauges R}

theorem step_top (hv : R.Valid) (i : Fin 3) :
    (spatialStep (highSite hv) i i).val = 0 := by
  have hn := room hv i
  let : NeZero (spatialSides R i) := ⟨hn.ne'⟩
  rw [show spatialStep (highSite hv) i i = highSite hv i + 1 by simp [spatialStep,finRotate_apply],
    Fin.val_add,show (1 : Fin (spatialSides R i)).val = 1 % spatialSides R i from rfl,
    Nat.add_mod_mod,top_val,Nat.mod_self]

def treeUnit (hv : R.Valid) (y : Slice R) := ∀ e, e ∉ faceOrder hv → y e = 1

theorem top_mem (hv : R.Valid) (i : Fin 3) : (highSite hv,i) ∈ faceOrder hv := by
  rw [(face_perm hv).mem_iff]
  simp [chordList,treeEdges]

theorem frame_top (hm : m < spatialSides R d) (hf : axisFrame hv d m g a)
    (y : Slice R) (i : Fin 3) :
    gaugeAction R (turnLine (axisSet R d m) g * y,a) (highSite hv,i) =
    (y * rotateLink (highSite hv,d) (g^m)) (highSite hv,i) := by
  have hp := axis_power hm hf i (spatialStep (highSite hv) i)
    (fun j hj => by simpa [spatialStep,hj] using top_val hv j)
  have hn := axis_visible hv hm _ (top_mem hv i)
  simp [gaugeAction,turnLine,hn,hf.1,hp,step_top,rotateLink]

theorem frame_tree (hf : axisFrame hv d m g a) {y : Slice R} (hy : treeUnit hv y) :
    treeUnit hv (gaugeAction R (turnLine (axisSet R d m) g * y,a)) := by
  rintro ⟨z,i⟩ hz
  simp only [gaugeAction,ContinuousMap.coe_mk,Pi.mul_apply,hy _ hz,mul_one,
    hf.2 _ _ hz,mul_inv_cancel]

theorem tree_change {y : Slice R} (hy : treeUnit hv y) (i : Fin 3) (u : SU2) :
    treeUnit hv (y * rotateLink (highSite hv,i) u) := by
  intro e he
  have hn : e ≠ (highSite hv,i) := fun h => he (h.symm ▸ top_mem hv i)
  simp [hy _ he,rotateLink,hn]

#print axioms step_top
#print axioms top_mem
#print axioms frame_top
#print axioms frame_tree
#print axioms tree_change
end
end GapChain.Thermal
