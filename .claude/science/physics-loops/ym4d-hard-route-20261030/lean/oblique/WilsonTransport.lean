import WilsonDynamics

/-!
Change of density after the links off a mask have been integrated out.
Different cuts have orthogonal centered ratios against any invariant
square. All pairings are in the original normalized Wilson law.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Wave
open Fold
variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (d : Depth N) (ct : Continuous G.normalizedRealTrace) (β : ℝ)
  (K : ℕ → Bool)

def ratio (i : ℕ) : Obs G N :=
  let w := marginal d K (weight (G := G) β)
  let c := marginal_cont d K (weight_cont ct β)
  ⟨fun U => w (flip d i U) / w U, (c.comp (flip_cont d i)).div c
    (fun U => (marginal_pos d K (weight_cont ct β) (fun _ => Real.exp_pos _) U).ne')⟩

theorem ratio_keep {i : ℕ} (hi : K i) : Kept d K (ratio d ct β K i) := by
  intro U V
  have h := commute_sew d K i U V
  rw [Fold.shift,if_pos hi] at h
  change marginal d K (weight β) (flip d i (sew d K U V)) /
    marginal d K (weight β) (sew d K U V) = _
  rw [h,marginal_kept _ _ _ _ _,marginal_kept _ _ _ _ _]
  rfl

def move (i : ℕ) (f : Obs G N) : Obs G N :=
  ratio d ct β K i * (f.comp ⟨flip d i,flip_cont d i⟩)

theorem move_keep {i : ℕ} (hi : K i) {f : Obs G N} (hf : Kept d K f) :
    Kept d K (move d ct β K i f) := by
  intro U V
  have h := commute_sew d K i U V
  rw [Fold.shift,if_pos hi] at h
  simp only [move,ContinuousMap.mul_apply,ContinuousMap.comp_apply,ContinuousMap.coe_mk,
    ratio_keep d ct β K hi U V,h,hf _ _]

theorem move_test [IsProbabilityMeasure (law G N β)] {i : ℕ} (hi : K i) {f g : Obs G N}
    (hf : Kept d K f) (hg : Kept d K g) :
    test (law G N β) g (move d ct β K i f) =
      ∫ U, f U * g (flip d i U) ∂law G N β := by
  let z := move d ct β K i f
  have k₁ : Kept d K (fun U => z U * g U) := by
    intro U V
    dsimp only [z]
    rw [move_keep d ct β K hi hf U V,hg U V]
  have k₂ : Kept d K (fun U => f U * g (flip d i U)) := by
    intro U V
    have h := commute_sew d K i U V
    rw [Fold.shift,if_pos hi] at h
    dsimp only
    rw [hf U V,h,hg _ _]
  change (∫ U, z U * g U ∂law G N β) = _
  rw [law_int ct,law_int ct,
    ← marginal_int d K (f := fun U => z U * g U) (weight_cont ct β) (z.continuous.mul g.continuous) k₁,
    ← marginal_int d K (f := fun U => f U * g (flip d i U))
      (weight_cont ct β) (f.continuous.mul (g.continuous.comp (flip_cont d i))) k₂]
  congr 1
  have hp := flip_pres (G := G) d i
  let e : Field G N ≃ᵐ Field G N :=
    ⟨⟨flip d i,flip d i,flip_flip d i,flip_flip d i⟩,hp.measurable,hp.measurable⟩
  have he : MeasurePreserving e (base G N) (base G N) := hp
  rw [← he.integral_comp' (fun U => marginal d K (weight β) U * (f U * g (flip d i U)))]
  apply integral_congr_ae
  filter_upwards with U
  let w := marginal d K (weight (G := G) β)
  have p : 0 < w U := marginal_pos d K (weight_cont ct β) (fun _ => Real.exp_pos _) U
  change w U * (w (flip d i U) / w U * f (flip d i U) * g U) =
    w (flip d i U) * (f (flip d i U) * g (flip d i (flip d i U)))
  rw [Fold.flip_flip]
  field_simp

variable (symm : SymmTrace G)

include symm in
theorem ratio_other {i j : ℕ} (hi : K i) (hj : K j) (ne : i ≠ j) (U : Field G N) :
    ratio d ct β K i (flip d j U) = ratio d ct β K i U := by
  let w := marginal d K (weight (G := G) β)
  have p : ∀ V, 0 < w V := marginal_pos d K (weight_cont ct β) (fun _ => Real.exp_pos _)
  have a := (model d K ct symm β).mixed ne U
  change w (Fold.shift d K i (Fold.shift d K j U)) * w U = w (Fold.shift d K i U) * w (Fold.shift d K j U) at a
  simp only [Fold.shift,hi,hj,↓reduceIte] at a
  change w (flip d i (flip d j U)) / w (flip d j U) = w (flip d i U) / w U
  exact (div_eq_div_iff (p _).ne' (p _).ne').mpr a

#print axioms move_test
#print axioms ratio_other
end ObliqueWilson.Wave
