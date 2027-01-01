import Thermal.BulkFill

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {o : Fin (N 0)} {E : Finset (Site N)} {r d : ℕ} {β w m : ℝ}
variable {f g : Config N → ℝ}

def bulkWeight (β : ℝ) (E : Finset (Site N)) (U V : Config N)
    (f : Config N → ℝ) (Z : Config N) :=
  collarTilt β E U V Z * f (refit E V Z)

theorem bulk_weight_cont (β : ℝ) (E : Finset (Site N)) (U V : Config N)
    (cf : Continuous f) : Continuous (bulkWeight β E U V f) :=
  (collar_tilt_cont ..).mul (cf.comp (refit_fibre_cont E V))

theorem bulk_weight_pos (β : ℝ) (E : Finset (Site N)) (U V : Config N)
    (pf : ∀ X, 0 < f X) (Z : Config N) : 0 < bulkWeight β E U V f Z :=
  mul_pos (Real.exp_pos _) (pf _)

theorem bulk_weight_reads {P R : Site N → Prop} {U V : Config N}
    (β : ℝ) (h : collarAgrees E P U V)
    (hs : ∀ x, (∀ y, collarStar x y → P y) ∨ (∀ y, collarStar x y → R y))
    (hf : bulkReads R f) : ribbonReads E R (bulkWeight β E U V f) := by
  intro Y Z he
  refine congrArg₂ (· * ·) (collar_tilt_reads β h hs Y Z he) (hf _ _ ?_)
  intro e hr
  simp [refit,he e (Or.inr (Or.inr hr))]

theorem bulk_weight_mass (β : ℝ) (E : Finset (Site N)) (U V : Config N) (f : Config N → ℝ) :
    ribbonIntegral β E (bulkWeight β E U V f) U = ribbonIntegral β E f V := by
  have h (W Y : Config N) : refit E W (refit E U Y) = refit E W Y := by
    funext e
    simp only [refit]; split <;> rfl
  apply integral_congr_ae
  refine ae_of_all _ fun Y => ?_
  dsimp only [density,bulkWeight,collarTilt]
  rw [h,h,← mul_assoc,← Real.exp_add]
  congr 2
  ring

theorem bulk_weight_mul (hf : bulkReads (fun x => ribbonHeight o x ≤ r) f)
    (hg : bulkReads (fun x => r+d ≤ ribbonHeight o x) g)
    (β : ℝ) (E : Finset (Site N)) (U X Y : Config N) :
    bulkWeight β E U (bulkNear o r U X) f * bulkWeight β E U (bulkFar o (r+d) U Y) g =
      bulkWeight β E U (bulkFill o r d U (X,Y)) (f*g) := by
  obtain ⟨hv,hw,htv,htw⟩ := bulk_four o r d E U X Y
  funext Z
  have he := congrFun (collar_superpose hv hw htv htw β) Z
  simp only [Pi.mul_apply] at he
  simp only [Pi.mul_apply,bulkWeight,bulk_inner hf,bulk_outer hg,← he]
  ring

def endRatio (β : ℝ) (E : Finset (Site N)) (o : Fin (N 0)) (r d : ℕ)
    (U : Config N) (b : ℝ) :=
  ∀ f g : Config N → ℝ, ribbonReads E (fun x => ribbonHeight o x ≤ r) f →
    ribbonReads E (fun x => r+d ≤ ribbonHeight o x) g →
    Continuous f → Continuous g → (∀ X, 0 < f X) → (∀ X, 0 < g X) →
    |Real.log (ribbonIntegral β E (f*g) U * ribbonMass β E U) -
      Real.log (ribbonIntegral β E g U * ribbonIntegral β E f U)| ≤ b

theorem bulk_factor {U : Config N} {b : ℝ} (hr : endRatio β E o r d U b)
    (hf : bulkReads (fun x => ribbonHeight o x ≤ r) f)
    (hg : bulkReads (fun x => r+d ≤ ribbonHeight o x) g)
    (cf : Continuous f) (cg : Continuous g) (pf : ∀ X, 0 < f X) (pg : ∀ X, 0 < g X)
    (X Y : Config N) :
    |Real.log (ribbonIntegral β E (f*g) (bulkFill o r d U (X,Y)) * ribbonMass β E U) -
      Real.log (ribbonIntegral β E f (bulkNear o r U X) *
        ribbonIntegral β E g (bulkFar o (r+d) U Y))| ≤ b := by
  obtain ⟨hv,hw,_,_⟩ := bulk_four o r d E U X Y
  have h := hr _ _ (bulk_weight_reads β hv (collar_split o r) hf)
    (bulk_weight_reads β hw (fun x => (collar_split o (r+d) x).symm) hg)
    (bulk_weight_cont _ _ _ _ cf) (bulk_weight_cont _ _ _ _ cg)
    (bulk_weight_pos _ _ _ _ pf) (bulk_weight_pos _ _ _ _ pg)
  rw [bulk_weight_mul hf hg,bulk_weight_mass,bulk_weight_mass,bulk_weight_mass,
      mul_comm (ribbonIntegral β E g _)] at h
  exact h

#print axioms bulk_weight_cont
#print axioms bulk_weight_pos
#print axioms bulk_weight_reads
#print axioms bulk_weight_mass
#print axioms bulk_weight_mul
#print axioms bulk_factor
end
end GapChain.Thermal
