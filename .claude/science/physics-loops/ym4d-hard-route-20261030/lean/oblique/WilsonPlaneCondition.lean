import WilsonPlaneFrame

/-!
Uniform conditional Wilson energy with arbitrary prescribed links
outside S. A and B below may condition on different exterior regions.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.SlabEnergy
open Fold Wave Information

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)

def price (F : Frame N) (O : Set G.Carrier) (δ : ℝ) :=
  16*F.I.card*δ + 32*F.E.card - F.S.card * (4*Real.log ((haar G).real O))/β

variable {δ : ℝ} {O : Set G.Carrier} (bp : 0 < β)
  (tr : ∀ g, |G.normalizedRealTrace g| ≤ 1) (p : 0 ≤ δ)
  (o : IsOpen O) (one : 1 ∈ O) (s : Pressure.small G O δ)
  (F : Frame N) {L : ℝ} (lp : 0 < L)
include bp tr p o one s lp

theorem condition (D : Region N) (dr : D.sub F.R)
    (f : Obs G N) (h : ∀ U, f U ≤ L * bill F.I U) (U : Field G N) :
    D.given ct β f U ≤ L * price β F O δ := by
  have v := Pressure.volume_pos G O o one
  have a : 0 < (base G N).real (patch G F.S O) := by rw [volume]; positivity
  have e : Real.log ((base G N).real (patch G F.S O)) =
      F.S.card * (4*Real.log ((haar G).real O)) := by
    rw [volume,Real.log_pow,Real.log_pow]
    norm_num
  apply fewer ct β D F.R dr f _ U
  unfold price
  rw [← e]
  apply fill ct β F.R f bp _ (measurable G F.S O o) a lp
  intro W V hv
  refine (h W).trans (mul_le_mul_of_nonneg_left ?_ lp.le)
  linarith only [account F W V,charge F W V tr s hv p]

variable [IsProbabilityMeasure (law G N β)] {ι : Type*} [Fintype ι]

theorem array_cost (m : Diagram N) (dr : m.D.sub F.R)
    (f : ι → Obs G N) (hf : ∀ i, m.A.reads (f i))
    (h : ∀ U, (∑ i, f i U * f i U) ≤ L * bill F.I U) :
    (∑ i, energyOf β (m.D.given ct β (f i) - m.E.given ct β (f i))) ≤
      4*(L * price β F O δ) * m.info ct β := by
  have b : ∀ U, (∑ i, f i*f i) U ≤ L * bill F.I U := by
    simpa only [ContinuousMap.sum_apply,ContinuousMap.mul_apply] using h
  apply array ct β m f hf
  · exact condition ct β bp tr p o one s F lp _ dr _ b
  exact condition ct β bp tr p o one s F lp _ (fun x h => dr x (m.ed x h)) _ b

#print axioms condition
#print axioms array_cost
end ObliqueWilson.Time.SlabEnergy
