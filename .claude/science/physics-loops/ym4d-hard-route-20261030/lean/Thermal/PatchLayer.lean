import Thermal.PatchMean
import Thermal.MarkedMove

namespace GapChain.Thermal
open Wilson Wilson.Periodic Kernel MeasureTheory
noncomputable section
variable {R : Box} {N : Sides}

variable {I : Type*} [Fintype I]

def layerTilt (c : ℝ) (i : Dir) (z : I → Site N) (d : I → Dir) (U : Config N) :=
  Real.exp (c * ∑ k, (1 - halfTrace (transport U (z k) i (d k))))

theorem layerTilt_cont (c : ℝ) (i : Dir) (z : I → Site N) (d : I → Dir)
    (hd : ∀ k, i ≠ d k) : Continuous (layerTilt c i z d) := by
  refine Continuous.rexp (continuous_const.mul (continuous_finsetSum _ (fun k _ => ?_)))
  exact continuous_const.sub (continuous_faceTrace (z k,⟨(i,d k),hd k⟩))

theorem patch_closing (s : Finset (Edge R)) (c : ℝ) (n : ℕ)
    (U : Config (sides (n+2) R)) :
    layerTilt c 0 (fun e : ↥s => site (n+2) R (Fin.last _,e.val.1))
      (fun e => e.val.2.succ) U =
    patchTilt s c ((layers (n+2) R U).1 (Fin.last _),
      gaugeAction R ((layers (n+2) R U).1 0,(layers (n+2) R U).2 (Fin.last _))) := by
  rw [tilt_eval,patch_apply,← Finset.sum_coe_sort s]
  apply congrArg (fun t : ℝ => Real.exp (c*t))
  refine Finset.sum_congr rfl fun e _ => ?_
  rw [transport,site_time,site_space,finRotate_last]
  rfl

theorem patch_weight (s : Finset (Edge R)) (β c : ℝ) (x y : Slice R) :
    (∫ g, layerWeight β x y g * patchTilt s c (x,gaugeAction R (y,g)) ∂gaugeHaar R) =
    sandwich (gaugeHaar R) (gaugeAction R) (halfWeight β R) (patchTilt s c * temporal β R)
      (x,y) := by
  rw [marked_invariant β _ (tilt_fixed s β c),← integral_const_mul]
  have he : gram (halfWeight β R) (x,y) =
      Real.exp (-β * (spatialAction x + spatialAction y) / 2) := by
    change Real.exp _ * Real.exp _ = _
    rw [← Real.exp_add]
    congr 1
    ring
  rw [he]
  refine integral_congr_ae (ae_of_all _ fun g => ?_)
  simp only [layerWeight,ContinuousMap.mul_apply]
  ring

theorem closing_moment (s : Finset (Edge R)) {β u : ℝ} (hb : 0 < β)
    (hu : 0 < u) (h1 : u ≤ 1) (n : ℕ) :
    (∫ U, density β U * layerTilt ((1-u)*β) 0
      (fun e : ↥s => site (n+2) R (Fin.last _,e.val.1))
      (fun e => e.val.2.succ) U ∂haar (sides (n+2) R)) ≤
      (u^(2*s.card))⁻¹ * Z β (n+2) R := by
  refine le_trans (le_of_eq ?_) (tilt_bound s hb hu h1 n)
  let c := (1-u)*β
  let z (e : ↥s) := site (n+2) R (Fin.last _,e.val.1)
  let d (e : ↥s) := e.val.2.succ
  exact layer_mark (R := R) β n (layerTilt c 0 z d)
    (layerTilt_cont c 0 z d (fun e => (Fin.succ_ne_zero e.val.2).symm))
    (fun x y g => patchTilt s c (x,gaugeAction R (y,g)))
    (sandwich (gaugeHaar R) (gaugeAction R) (halfWeight β R) (patchTilt s c * temporal β R))
    (patch_closing s c n) (patch_weight s β c)

theorem closing_indexed {β u : ℝ} (hb : 0 < β) (hu : 0 < u) (h1 : u ≤ 1)
    (n : ℕ) (f : I → Edge R) (hf : Function.Injective f) :
    (∫ U, density β U * layerTilt ((1-u)*β) 0
      (fun k => site (n+2) R (Fin.last _,(f k).1)) (fun k => (f k).2.succ) U
        ∂haar (sides (n+2) R)) ≤ (u^(2*Fintype.card I))⁻¹ * Z β (n+2) R := by
  let s := Finset.univ.image f
  have hs : s.card = Fintype.card I := by
    exact (Finset.card_image_of_injective _ hf).trans Finset.card_univ
  rw [← hs]
  refine le_trans (le_of_eq ?_) (closing_moment s hb hu h1 n)
  refine integral_congr_ae (ae_of_all _ fun U => ?_)
  let F (e : Edge R) := 1 - halfTrace (transport U (site (n+2) R (Fin.last _,e.1)) 0 e.2.succ)
  change _ * Real.exp (_ * ∑ k, F (f k)) = _ * Real.exp (_ * ∑ e : ↥s, F e.val)
  rw [Finset.sum_coe_sort s F]
  unfold s
  rw [Finset.sum_image hf.injOn]

#print axioms layerTilt_cont
#print axioms patch_closing
#print axioms patch_weight
#print axioms closing_moment
#print axioms closing_indexed
end
end GapChain.Thermal
