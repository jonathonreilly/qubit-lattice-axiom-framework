import Thermal.BandTrace
import Thermal.CylinderFlip
import Thermal.Plaquette

namespace GapChain.Thermal
open Wilson
noncomputable section

variable {R : Box} {F : Slice R → ℝ} {c : Edge R → Edge R → ℝ} {β : ℝ}

/-- Only changes by central signs are needed for the lower bound. -/
def signCosts (F : Slice R → ℝ) (c : Edge R → Edge R → ℝ) :=
  ∀ i j, i ≠ j → ∀ w,
    F (turn i (dark R) (turn j (dark R) w)) - F (turn j (dark R) w) -
      (F (turn i (dark R) w) - F w) ≤ 4*c i j

theorem band_telescope (i : Edge R) (G : Slice R → ℝ) (d : Edge R → ℝ)
    (h : ∀ j, i ≠ j → ∀ w, w i = 1 → G (turn j (dark R) w) - G w ≤ d j)
    (s : Finset (Edge R)) (hi : i ∉ s)
    (w : Slice R) (hw : ∀ j, w j = if j ∈ s then centerMinus else 1) :
    G w - G 1 ≤ ∑ j ∈ s, d j := by
  induction s using Finset.induction_on generalizing w with
  | empty =>
    rw [show w = 1 by funext j; simpa using hw j]
    simp
  | @insert j s hj ih =>
    have h' : i ≠ j ∧ i ∉ s := by simpa using hi
    have ha : ∀ k, turn j (dark R) w k = if k ∈ s then centerMinus else 1 := by
      intro k
      by_cases hk : k = j
      · subst k; simp [turn,rotateLink,dark,hw,hj]
      rw [turn_other _ _ _ hk,hw]
      simp [hk]
    have he := h j h'.1 (turn j (dark R) w) (by rw [ha,if_neg h'.2])
    rw [center_twice] at he
    rw [Finset.sum_insert hj]
    linarith only [he,ih h'.2 _ ha]

theorem sign_telescope (h : signCosts F c) (i : Edge R) (s : Finset (Edge R))
    (hi : i ∉ s) (w : Slice R) (hw : ∀ j, w j = if j ∈ s then centerMinus else 1) :
    F (turn i (dark R) w) - F w - (F (turn i (dark R) 1) - F 1) ≤
      4 * ∑ j ∈ s, c i j := by
  rw [Finset.mul_sum]
  exact band_telescope i (fun v => F (turn i (dark R) v) - F v) (fun j => 4*c i j)
    (fun j hij v _ => h i j hij v) s hi w hw

def bandSet (i : Edge R) (k : Fin 3) :=
  Finset.univ.filter fun j => j ≠ i ∧ edgeBand i j = k

theorem bridge_band (hv : R.Valid) (hb : 0 ≤ β) (s t : ℕ) (x z : Slice R)
    (h : signCosts (sliceBridge β s t x z) c) (i : Edge R) (k : Fin 3) :
    2*β ≤ ∑ j ∈ bandSet i k, c i j := by
  have hh := sign_telescope h i (bandSet i k) (by simp [bandSet]) (bandSigns i k) (by
    intro j
    by_cases he : j = i <;> simp [bandSet,bandSigns,he])
  have ht (v : Slice R) (j : Edge R) (hj : j ≠ i) : turn i (dark R) v j = v j :=
    turn_other _ _ _ hj
  have ha := sharp_bridge hb s t i x z (turn i (dark R) 1) 1
    (fun j hj => (ht 1 j hj).symm)
  have hd := sharp_bridge hb s t i x z (bandSigns i k) (turn i (dark R) (bandSigns i k))
    (ht _)
  linarith only [hh,ha,hd,congrArg (fun a : ℝ => β*a) (band_action hv i k)]

theorem band_partition (c : Edge R → Edge R → ℝ) (i : Edge R) :
    ∑ k, ∑ j ∈ bandSet i k, c i j = ∑ j ∈ Finset.univ.erase i, c i j := by
  simp only [bandSet,Finset.sum_filter]
  have hf : Finset.univ.erase i = Finset.univ.filter (fun j => j ≠ i) := by ext; simp
  rw [Finset.sum_comm,hf,Finset.sum_filter]
  apply Finset.sum_congr rfl
  intro j _
  by_cases hj : j = i <;> simp [hj]

theorem bridge_row (hv : R.Valid) (hb : 0 ≤ β) (s t : ℕ) (x z : Slice R)
    (h : signCosts (sliceBridge β s t x z) c) (i : Edge R) :
    6*β ≤ ∑ j ∈ Finset.univ.erase i, c i j := by
  rw [← band_partition]
  have hh := Finset.sum_le_sum (s := Finset.univ)
    (fun k _ => bridge_band hv hb s t x z h i k)
  norm_num at hh
  linarith only [hh]

theorem bridge_weight (hv : R.Valid) (hb : 0 ≤ β) (s t : ℕ) (x z : Slice R)
    (h : signCosts (sliceBridge β s t x z) c) (hc : ∀ i j, 0 ≤ c i j)
    (u : Edge R → ℝ) (hu : ∀ i, 0 < u i) :
    ∃ i, 6*β * u i ≤ ∑ j, c i j * u j := by
  obtain ⟨a⟩ := has_vertex hv
  obtain ⟨i,_,hi⟩ := Finset.exists_min_image Finset.univ u
    ⟨(a,0),Finset.mem_univ _⟩
  refine ⟨i,?_⟩
  have he := (bridge_row hv hb s t x z h i).trans (Finset.sum_le_sum_of_subset_of_nonneg
    (Finset.erase_subset _ _) (fun j _ _ => hc i j))
  refine (mul_le_mul_of_nonneg_right he (hu i).le).trans ?_
  rw [Finset.sum_mul]
  exact Finset.sum_le_sum fun j hj => mul_le_mul_of_nonneg_left (hi j hj) (hc i j)

#print axioms band_telescope
#print axioms band_partition
#print axioms sign_telescope
#print axioms bridge_band
#print axioms bridge_row
#print axioms bridge_weight
end
end GapChain.Thermal
