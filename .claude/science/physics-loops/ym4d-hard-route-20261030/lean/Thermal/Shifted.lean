import Thermal.Swap

/-! A simultaneous centre shift leaves the uncrossed product
unchanged. At least one of the eight choices suppresses a crossed
cylinder. All endpoint integrals use the full slice Haar measure. -/

namespace GapChain.Thermal
open MeasureTheory Wilson
noncomputable section

variable {R : Box}

def bothEnds (R : Box) (b : Bits) : Four (Slice R) :=
  ((seam R b,1),(seam R b,1))

def OrbitCost (R : Box) (δ : ℝ) : Prop :=
  ∀ u v : Slice R, ∀ g : Bits → Gauges R,
    ∃ b, δ ≤ temporalAction (seam R b * u,gaugeAction R (v,g b))

theorem cylinder_of_cost {δ : ℝ} (ho : OrbitCost R δ) :
    ∀ β : ℝ, 0 ≤ β → ∀ t : ℕ, ∀ p : Four (Slice R),
      ∃ b, crossed (cylinder β R t) (bothEnds R b * p) ≤ Real.exp (-β * δ / (t+1)) := by
  intro β hβ t p
  choose g hg using fun b => cylinder_choice hβ t (seam R b * p.1.1) p.2.2
  obtain ⟨b,hb⟩ := ho p.1.1 p.2.2 g
  obtain ⟨s,hs⟩ := cylinder_choice hβ t p.1.2 (seam R b * p.2.1)
  refine ⟨b,?_⟩
  simp only [crossed,ContinuousMap.coe_mk,bothEnds,Prod.fst_mul,Prod.snd_mul,one_mul]
  refine le_trans (mul_le_of_le_one_right (cylinder_pos ..) (hs.trans ?_))
    ((hg b).trans (Real.exp_le_exp.mpr (div_le_div_of_nonneg_right
      (mul_le_mul_of_nonpos_left hb (neg_nonpos.mpr hβ)) (by positivity))))
  exact Real.exp_le_one_iff.mpr (div_nonpos_of_nonpos_of_nonneg
    (mul_nonpos_of_nonpos_of_nonneg (neg_nonpos.mpr hβ) (temporal_nonneg _ _)) (by positivity))

theorem cylinder_small (hR : R.Valid) :
    ∃ δ : ℝ, 0 < δ ∧ ∀ β : ℝ, 0 ≤ β → ∀ t : ℕ, ∀ p : Four (Slice R),
      ∃ b, crossed (cylinder β R t) (bothEnds R b * p) ≤ Real.exp (-β * δ / (t+1)) := by
  obtain ⟨δ,hd,ho⟩ := orbit_floor hR
  exact ⟨δ,hd,cylinder_of_cost ho⟩

theorem shift_point {β : ℝ} {t : ℕ} {ε : ℝ}
    (p : Four (Slice R))
    (h : ∃ b, crossed (cylinder β R t) (bothEnds R b * p) ≤ ε) :
    5 * direct (cylinder β R t) p ^ 2 ≤
      6 * (∑ b, (direct (cylinder β R t) (bothEnds R b * p) -
        crossed (cylinder β R t) (bothEnds R b * p))^2) + 30 * ε^2 := by
  obtain ⟨b,hb⟩ := h
  let k := cylinder β R t
  have hh : direct k (bothEnds R b * p) = direct k p := by
    simp only [direct,ContinuousMap.coe_mk,k,bothEnds,Prod.fst_mul,Prod.snd_mul,one_mul,cylinder_seam]
  let D (i : Bits) := direct k (bothEnds R i * p) - crossed k (bothEnds R i * p)
  have hD : D b ^ 2 ≤ ∑ i, D i ^ 2 :=
    Finset.single_le_sum (f := fun i => D i ^ 2) (fun _ _ => sq_nonneg _) (Finset.mem_univ _)
  have hp : 0 ≤ crossed k (bothEnds R b * p) := mul_nonneg (cylinder_pos ..) (cylinder_pos ..)
  have he := pow_le_pow_left₀ hp hb 2
  change 5 * direct k p ^ 2 ≤ 6 * (∑ i, D i ^ 2) + 30 * ε^2
  have ha : direct k p = D b + crossed k (bothEnds R b * p) := by
    rw [← hh]
    exact (sub_add_cancel ..).symm
  rw [ha]
  linarith only [he,hD,sq_nonneg (D b - 5*crossed k (bothEnds R b * p))]

#print axioms cylinder_of_cost
#print axioms cylinder_small
#print axioms shift_point
end
end GapChain.Thermal
