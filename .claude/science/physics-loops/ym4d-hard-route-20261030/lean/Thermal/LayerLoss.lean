import Thermal.MovingSheet

/-! The supports for different heights are disjoint on the temporal
links. Summing over heights counts each edge in an active direction once. -/

namespace GapChain.Thermal
open Wilson
noncomputable section
variable {L : ℕ}

def heightOf (e : Edge (cube L)) : Fin L :=
  ⟨(e.1 e.2).val,by
    have hh (i) : spatialSides (cube L) i = L := by fin_cases i <;> rfl
    exact (e.1 e.2).isLt.trans_eq (hh _)⟩

def activeDirs (b : Bits) : ℝ := ∑ i, if b i then (1:ℝ) else 0

def layerSize (b : Bits) (s : Fin L) : ℝ :=
  ∑ e : Edge (cube L), if heightOf e = s then (if b e.2 then (1:ℝ) else 0) else 0

theorem size_sum (b : Bits) (L : ℕ) : ∑ s : Fin L, layerSize b s = activeDirs b * (L:ℝ)^3 := by
  have he (i) : spatialSides (cube L) i = L := by fin_cases i <;> rfl
  unfold layerSize
  rw [Finset.sum_comm]
  simp only [Finset.sum_ite_eq,Finset.mem_univ,if_true]
  rw [Fintype.sum_prod_type]
  change (∑ _ : Vertex (cube L), activeDirs b) = _
  have hv : Fintype.card (Vertex (cube L)) = L^3 := by
    unfold Vertex
    rw [Fintype.card_pi]
    simp [he,pow_succ]
  rw [Finset.sum_const,Finset.card_univ,hv,nsmul_eq_mul,Nat.cast_pow,mul_comm]

theorem layer_rate {β : ℝ} (b : Bits) (L : ℕ) :
    (L:ℝ) * Real.exp (-2*β*activeDirs b*(L:ℝ)^2) ≤
      ∑ s : Fin L, Real.exp (-2*β * layerSize b s) := by
  let d := -2*β*activeDirs b*(L:ℝ)^2
  have h (s : Fin L) : (-2*β*layerSize b s - d + 1) * Real.exp d ≤
      Real.exp (-2*β*layerSize b s) := by
    have hh := mul_le_mul_of_nonneg_right (Real.add_one_le_exp (-2*β*layerSize b s - d))
      (Real.exp_pos d).le
    rwa [← Real.exp_add,sub_add_cancel] at hh
  refine le_trans ?_ (Finset.sum_le_sum (s := Finset.univ) fun s _ => h s)
  rw [← Finset.sum_mul,Finset.sum_add_distrib,Finset.sum_sub_distrib,← Finset.mul_sum,
    size_sum,Finset.sum_const,Finset.sum_const,Finset.card_univ,Fintype.card_fin,
    nsmul_eq_mul,nsmul_eq_mul]
  unfold d
  exact le_of_eq (by ring)

theorem off_layer (b : Bits) (s : Fin L) (z : RowSpace L)
    (e : Edge (cube L)) (he : heightOf e ≠ s) :
    gaugeAction (cube L) (moveSheet b s * z) e = gaugeAction (cube L) z e := by
  have h : (e.1 e.2).val ≠ s.val := fun hv => he (Fin.ext hv)
  rw [move_action]
  simp [layerSign,h]

def rowCost (x : Slice (cube L)) (z : RowSpace L) :=
  temporalAction (x,gaugeAction (cube L) z)

theorem disjoint_cost (b : Bits) (x : Slice (cube L)) (s t : Fin L) (hst : s ≠ t)
    (z : RowSpace L) :
    rowCost x (moveSheet b s * z) + rowCost x (moveSheet b t * z) =
      rowCost x z + rowCost x (moveSheet b s * (moveSheet b t * z)) := by
  unfold rowCost temporalAction
  rw [← Finset.sum_add_distrib,← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun e _ => ?_
  dsimp only
  by_cases he : heightOf e = s
  · have hn : heightOf e ≠ t := fun h => hst (he.symm.trans h)
    rw [move_action b s, move_action b s, off_layer b t z e hn, add_comm]
  · rw [off_layer b s _ e he,off_layer b s _ e he]

theorem change_cost (b : Bits) (x : Slice (cube L)) (s : Fin L) (z : RowSpace L) :
    rowCost x (moveSheet b s * z) ≤ rowCost x z + 2 * layerSize b s := by
  unfold rowCost temporalAction layerSize
  rw [Finset.mul_sum,← Finset.sum_add_distrib]
  refine Finset.sum_le_sum fun e _ => ?_
  split
  next he =>
    cases hb : b e.2
    · simp [move_action,layerSign,hb]
    simp only [if_true]
    have hh (y : SU2) : -halfTrace y ≤ 1 :=
      (halfTrace_centerMinus y).symm.trans_le (halfTrace_le_one _)
    linarith only [hh (gaugeAction (cube L) (moveSheet b s * z) e * (x e)⁻¹),
      halfTrace_le_one (gaugeAction (cube L) z e * (x e)⁻¹)]
  next hn => simp [off_layer b s z e hn]

#print axioms size_sum
#print axioms layer_rate
#print axioms off_layer
#print axioms disjoint_cost
#print axioms change_cost
end
end GapChain.Thermal
