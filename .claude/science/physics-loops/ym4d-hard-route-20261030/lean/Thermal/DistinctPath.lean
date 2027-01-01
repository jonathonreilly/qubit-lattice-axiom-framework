import Thermal.MatrixCap
import Thermal.Winding

/-! Separate the score on a simple path from the score on its complement. -/

namespace GapChain.Thermal
open Wilson Kernel
noncomputable section
variable {R : Box} {n : ℕ}

def edgeEntries (e : Edge R) (k : EntrySlot) :=
  if k.2.2 = 0 then entryRe e k.1 k.2.1 else entryIm e k.1 k.2.1

theorem edgeCoords (x : Slice R) (e : Edge R) :
    (fun j => edgeEntries e j x) = asCoords (x e).val := by
  funext j
  simp only [edgeEntries,asCoords]
  split <;> rfl

theorem path_weight {β : ℝ} (hb : 0 < β) {p : Fin n → Edge R} (hi : Function.Injective p) :
    ∃ B ∈ closure {q | FiniteGram q},
      temporal β R = B * wordWeight (β/2) (fun i => edgeEntries (p i)) := by
  let S := Finset.univ.image p
  let v (e : Edge R) := atomScore (β/2) (edgeEntries e)
  have hh (e : Edge R) : FiniteGram (v e) :=
    (FiniteGram.sum _ _ fun j _ => FiniteGram.atom (edgeEntries e j)).smul (by positivity)
  have he : score β R = ∑ e, v e := by
    simp only [score,v,atomScore,Finset.smul_sum,Fintype.sum_prod_type,Fin.sum_univ_two,edgeEntries,
      if_true,one_ne_zero,if_false]
  have hs : score β R = (∑ e ∈ Sᶜ, v e) + ∑ i, v (p i) := by
    rw [he,← Finset.sum_compl_add_sum S v,Finset.sum_image hi.injOn]
  refine ⟨_,gram_product (subset_closure (FiniteGram.const (Real.exp_pos (-β *
    Fintype.card (Edge R))).le)) (FiniteGram.sum Sᶜ v (fun e _ => hh e)).exp_mem_closure,?_⟩
  rw [temporal_eq_exp,hs,NormedSpace.exp_add,NormedSpace.exp_sum Finset.univ,mul_assoc]
  rfl

def routeEdge (x : Vertex R) (d : Fin 3) (n : ℕ) (i : Fin n) : Edge R := (walk x d i,d)

theorem route_injective (x : Vertex R) (d : Fin 3) (hn : n ≤ spatialSides R d) :
    Function.Injective (routeEdge x d n) := by
  intro i j h
  have ht := congrArg (fun p : Edge R => (p.1 d).val) h
  simp only [routeEdge,walk_coord] at ht
  have ha : i.val ≡ j.val [MOD spatialSides R d] :=
    Nat.ModEq.add_left_cancel (Nat.ModEq.refl (x d).val) ht
  exact Fin.ext (ha.eq_of_lt_of_lt (i.isLt.trans_le hn) (j.isLt.trans_le hn))

theorem route_product (x : Vertex R) (d : Fin 3) (u : Slice R) (n : ℕ) :
    asProduct n (rawValue (fun i => edgeEntries (routeEdge x d n i)) u) =
      (line u x d n).val := by
  induction n generalizing x with
  | zero => rfl
  | succ n ih =>
    rw [asProduct,line]
    change asMatrix (fun j => edgeEntries (x,d) j u) *
      asProduct n (rawValue (fun i => edgeEntries (routeEdge (spatialStep x d) d n i)) u) =
      (u (x,d)).val * (line u (spatialStep x d) d n).val
    rw [edgeCoords,coord_matrix,ih]

#print axioms edgeCoords
#print axioms path_weight
#print axioms route_injective
#print axioms route_product
end
end GapChain.Thermal
