import Thermal.LineCost

/-! Moving one link changes at most four spatial plaquettes. -/

namespace GapChain.Thermal
open Wilson Kernel
noncomputable section
variable {R : Box}

def edgeCharge (e : Edge R) (x : Vertex R) (i : Fin 3) : ℝ :=
  if (x,i) = e then 2 else 0

def faceCharge (e : Edge R) (x : Vertex R) (p : SpatialPlane) :=
  edgeCharge e x p.val.1 + edgeCharge e (spatialStep x p.val.1) p.val.2 +
  edgeCharge e (spatialStep x p.val.2) p.val.1 + edgeCharge e x p.val.2

theorem spatial_charge (e : Edge R) :
    ∑ x, ∑ p, faceCharge e x p = 8 := by
  have hz (i : Fin 3) : ∑ x, edgeCharge e x i = if i = e.2 then 2 else 0 := by
    rcases e with ⟨z,j⟩
    by_cases hi : i = j <;> simp [edgeCharge,hi]
  have he (p : SpatialPlane) :
      ∑ x, faceCharge e x p =
        2*((if p.val.1 = e.2 then 2 else 0:ℝ) + (if p.val.2 = e.2 then 2 else 0:ℝ)) := by
    simp only [faceCharge,Finset.sum_add_distrib,
      vertex_shift p.val.1 (fun x => edgeCharge e x p.val.2),
      vertex_shift p.val.2 (fun x => edgeCharge e x p.val.1),hz]
    ring
  rw [Finset.sum_comm]
  simp_rw [he]
  have hh : ∀ j : Fin 3, ∑ p : SpatialPlane,
      2*((if p.val.1 = j then 2 else 0:ℕ) + (if p.val.2 = j then 2 else 0:ℕ)) = 8 := by
    decide +kernel
  exact_mod_cast hh e.2

theorem trace_move (a b : SU2) : 1 - halfTrace a ≤ 1 - halfTrace b + 2 := by
  have h := halfTrace_le_one (centerMinus*a)
  rw [halfTrace_centerMinus] at h
  linarith only [h,halfTrace_le_one b]

theorem spatial_single (e : Edge R) {x y : Slice R} (h : ∀ k, k ≠ e → y k = x k) :
    spatialAction y ≤ spatialAction x + 8 := by
  rw [← spatial_charge e,spatialAction,spatialAction,← Finset.sum_add_distrib]
  refine Finset.sum_le_sum fun z _ => ?_
  rw [← Finset.sum_add_distrib]
  refine Finset.sum_le_sum fun p _ => ?_
  let i := p.val.1
  let j := p.val.2
  by_cases hm : 2 ≤ faceCharge e z p
  · exact (trace_move _ _).trans (add_le_add_right hm _)
  have he (k : Vertex R) (l : Fin 3) : 0 ≤ edgeCharge e k l := by
    unfold edgeCharge
    split <;> norm_num
  have hf (k : Vertex R) (l : Fin 3) (hk : edgeCharge e k l ≤ faceCharge e z p) :
      y (k,l) = x (k,l) := by
    apply h
    intro hl
    exact hm (by simpa [edgeCharge,hl] using hk)
  have h₁ := he z i
  have h₂ := he (spatialStep z i) j
  have h₃ := he (spatialStep z j) i
  have h₄ := he z j
  dsimp [i,j] at *
  rw [hf z p.val.1 (by unfold faceCharge; linarith),
    hf (spatialStep z p.val.1) p.val.2 (by unfold faceCharge; linarith),
    hf (spatialStep z p.val.2) p.val.1 (by unfold faceCharge; linarith),
    hf z p.val.2 (by unfold faceCharge; linarith)]
  exact le_add_of_nonneg_right (by unfold faceCharge; linarith)

theorem temporal_single (e : Edge R) {x y : Slice R} (h : ∀ k, k ≠ e → y k = x k)
    (z : Slice R) : temporalAction (y,z) ≤ temporalAction (x,z) + 2 := by
  have he : ∑ k : Edge R, (if k = e then 2 else 0:ℝ) = 2 := by simp
  rw [temporalAction,temporalAction,← he,← Finset.sum_add_distrib]
  refine Finset.sum_le_sum fun k _ => ?_
  by_cases hk : k = e
  · rw [if_pos hk]
    exact trace_move _ _
  · simp only [if_neg hk,add_zero,h k hk,le_refl]

#print axioms spatial_charge
#print axioms trace_move
#print axioms spatial_single
#print axioms temporal_single
end
end GapChain.Thermal
