import Thermal.DistinctPath
import Thermal.ActionMean

/-! An averaged change estimate for a matrix entry of a straight
path of up to one full winding. -/

namespace GapChain.Thermal
open Wilson Kernel
noncomputable section
variable {R : Box} {n : ℕ}

def routeCoord (x : Vertex R) (d : Fin 3) (n : ℕ) (k : EntrySlot) : C(Slice R,ℝ) :=
  ⟨fun u => asCoords (line u x d n).val k,by
    have hh : Continuous (fun u : Slice R => line u x d n) := by
      induction n generalizing x with
      | zero => exact continuous_const
      | succ n ih => exact (continuous_apply (x,d)).mul (ih _)
    have he := (continuous_subtype_val.comp hh).matrix_elem k.1 k.2.1
    unfold asCoords
    split
    · exact Complex.continuous_re.comp he
    · exact Complex.continuous_im.comp he⟩

def pathError (β : ℝ) (n : ℕ) := (1+16/β)^n - 1

theorem route_change {β : ℝ} (hb : 0 < β) (x : Vertex R) (d : Fin 3)
    (hn : n ≤ spatialSides R d) (k : EntrySlot) :
    ∃ G ∈ closure {q | FiniteGram q}, ∀ u v, G (u,v) ≤
      (pathError β n - (routeCoord x d n k u - routeCoord x d n k v)^2) *
        temporal β R (u,v) := by
  let w := fun i => edgeEntries (routeEdge x d n i)
  obtain ⟨c,hc⟩ := entries_slot n k
  obtain ⟨B,hB,he⟩ := path_weight hb (route_injective x d hn)
  have hf (u) : readWord c (rawValue w u) = routeCoord x d n k u := by
    simp only [hc,w,route_product]
    rfl
  have ht (u : Slice R) (r) : |readWord c (withChanges (rawValue w u) r)| ≤ 1 := by
    rw [hc]
    apply slot_cap
    intro i
    have hu : rawValue w u i = asCoords (u (routeEdge x d n i)).val := edgeCoords _ _
    rw [hu,coord_matrix]
    exact (u (routeEdge x d n i)).property.1.1
  have hs : (Fintype.card EntrySlot:ℝ) * (β/2)⁻¹ = 16/β := by
    simp only [EntrySlot,Fintype.card_prod,Fintype.card_fin]
    push_cast
    ring
  simpa only [pathError,hs,Fintype.card_fin] using
    word_gram_bound (by positivity : 0 < β/2) w c _ hf ht hB (fun _ => (Real.exp_pos _).le) he

theorem route_mean {β : ℝ} (hb : 0 < β) (x : Vertex R) (d : Fin 3)
    (hn : n ≤ spatialSides R d) (k : EntrySlot) {u : C(Slice R,ℝ)} (hu : ∀ y, 0 ≤ u y) :
    pairMean β u (stepSquare (routeCoord x d n k) * temporal β R) ≤
      pathError β n * form β u u := by
  obtain ⟨G,hG,hh⟩ := route_change hb x d hn k
  have hm : pairMean β u G ≤ pairMean β u (pathError β n • temporal β R -
      stepSquare (routeCoord x d n k) * temporal β R) := by
    apply mean_mono β hu
    intro y z
    simpa only [ContinuousMap.sub_apply,ContinuousMap.smul_apply,ContinuousMap.mul_apply,
      smul_eq_mul,stepSquare,ContinuousMap.coe_mk,sub_mul] using hh y z
  rw [map_sub,map_smul,smul_eq_mul,mean_temporal] at hm
  linarith only [hm,mean_gram β u hG]

#print axioms route_change
#print axioms route_mean
end
end GapChain.Thermal
