import Thermal.ReflectWilson
import Thermal.PatchSlice

/-! Mark any subset of geometric plaquettes. Split the logarithm of the
normalized weight into spatial terms and temporal terms. -/

namespace GapChain.Thermal
open Wilson Wilson.Periodic MeasureTheory
noncomputable section
variable {N : Sides} {R : Box} {n : ℕ}

abbrev FaceMask (N : Sides) := Site N → Dir → Dir → Bool

def maskSymm (P : FaceMask N) := ∀ x i j, P x i j = P x j i

def unmarked (P : FaceMask N) (i : Dir) := ∀ x j, P x i j = false

def faceLog (β u : ℝ) (b : Bool) (D : ℝ) :=
  if b then 2 * Real.log u + ((1-u)*β) * D else 0

def maskLog (β u : ℝ) (P : FaceMask N) (U : Config N) :=
  ∑ x, ∑ p : Plane, faceLog β u (P x p.val.1 p.val.2)
    (1 - halfTrace (transport U x p.val.1 p.val.2))

def maskMean (β u : ℝ) (P : FaceMask N) :=
  ∫ U, density β U * Real.exp (maskLog β u P U) ∂haar N

def temporalMask (P : FaceMask (sides n R)) (t : Fin n) :=
  Finset.univ.filter (fun e : Edge R => P (site n R (t,e.1)) 0 e.2.succ)

def spatialLog (β u : ℝ) (P : FaceMask (sides n R)) (t : Fin n) (q : Slice R) :=
  ∑ x, ∑ p : SpatialPlane,
    faceLog β u (P (site n R (t,x)) p.val.1.succ p.val.2.succ)
      (plaquetteLoss p.val.1 (x,p.val.2) q)

def spatialTilt (β u : ℝ) (P : FaceMask (sides n R)) (t : Fin n) : C(Slice R,ℝ) :=
  ⟨fun q => Real.exp (spatialLog β u P t q),by
    apply Continuous.rexp
    unfold spatialLog
    refine continuous_finsetSum _ (fun x _ => continuous_finsetSum _ (fun p _ => ?_))
    unfold faceLog
    split <;> fun_prop⟩

theorem mask_split (β u : ℝ) (P : FaceMask (sides n R)) (U : Config (sides n R)) :
    maskLog β u P U =
      (∑ t, ∑ e ∈ temporalMask P t, (2 * Real.log u + ((1-u)*β) *
        (1 - halfTrace (transport U (site n R (t,e.1)) 0 e.2.succ)))) +
      ∑ t, spatialLog β u P t ((layers n R U).1 t) := by
  let a (z : Site (sides n R)) (p : Plane) :=
    faceLog β u (P z p.val.1 p.val.2) (1 - halfTrace (transport U z p.val.1 p.val.2))
  change (∑ z, ∑ p, a z p) = _
  rw [← (site n R).sum_comp (fun z => ∑ p, a z p),Fintype.sum_prod_type,← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun t _ => ?_
  rw [temporalMask,Finset.sum_filter,Fintype.sum_prod_type,spatialLog,← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun x _ => ?_
  rw [← planes.sum_comp (a (site n R (t,x))),Fintype.sum_sum_type]
  refine congrArg₂ (· + ·) rfl (Finset.sum_congr rfl fun p _ => ?_)
  exact congrArg (faceLog β u (P (site n R (t,x)) p.val.1.succ p.val.2.succ))
    (spatial_entry n t x p.val.1 p.val.2 U)

theorem mask_factor (β : ℝ) {u : ℝ} (hu : 0 < u) (P : FaceMask (sides n R))
    (U : Config (sides n R)) :
    Real.exp (maskLog β u P U) =
      u^(2 * ∑ i, (temporalMask P i).card) *
      Real.exp (((1-u)*β) * temporalPatchLoss (temporalMask P) U) *
      sliceWeights (spatialTilt β u P) id U := by
  rw [mask_split,Real.exp_add]
  refine congrArg₂ (· * ·) ?_ (Real.exp_sum _ _)
  rw [show u^(2 * ∑ i, (temporalMask P i).card) =
      Real.exp ((↑(2 * ∑ i, (temporalMask P i).card : ℕ) : ℝ) * Real.log u) by
        rw [Real.exp_nat_mul,Real.exp_log hu],← Real.exp_add]
  apply congrArg Real.exp
  simp only [temporalPatchLoss,Finset.sum_add_distrib,Finset.sum_const,nsmul_eq_mul,
    ← Finset.mul_sum,← Finset.sum_mul]
  push_cast
  ring

theorem mask_integral (β : ℝ) {u : ℝ} (hu : 0 < u) (P : FaceMask (sides n R)) :
    maskMean β u P = u^(2 * ∑ i, (temporalMask P i).card) *
      ∫ U, density β U * Real.exp (((1-u)*β) * temporalPatchLoss (temporalMask P) U) *
        sliceWeights (spatialTilt β u P) id U ∂haar (sides n R) := by
  rw [maskMean,← integral_const_mul]
  refine integral_congr_ae (ae_of_all _ fun U => ?_)
  dsimp only
  rw [mask_factor β hu]
  ring

#print axioms mask_split
#print axioms mask_factor
#print axioms mask_integral
end
end GapChain.Thermal
