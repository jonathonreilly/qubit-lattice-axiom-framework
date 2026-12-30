import WilsonTimePressure
import WilsonTimeHaar

/-!
Upper bound on the mean action per site, uniform in the period.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Real Finset
namespace ObliqueWilson.Time.Pressure
open Fold

variable {G : GaugeModel} {N : ℕ} [NeZero N] {δ : ℝ} {O : Set G.Carrier}

theorem box_cost (s : small G O δ) (p : 0 ≤ δ) {U : Field G N} (h : U ∈ box N G O) :
    action G U ≤ 16 * count N * δ := by
  have a (x : Site N) (i : Fin 4) : U x i ∈ O :=
    h x (Set.mem_univ _) i (Set.mem_univ _)
  have t (f : Face N) : energy G U f ≤ δ := by
    rcases f with ⟨⟨x,i,j⟩,ij⟩
    exact s _ (a x i) _ (a (x+Pi.single i 1) j) _ (a (x+Pi.single j 1) i) _ (a x j)
  have k : Fintype.card (Face N) ≤ Fintype.card (Site N × Fin 4 × Fin 4) :=
    Fintype.card_le_of_injective _ Subtype.val_injective
  have e : (Fintype.card (Face N) : ℝ) ≤ 16 * count N := by
    rw [count]
    simp only [Fintype.card_prod,Fintype.card_fin] at k
    exact_mod_cast (show Fintype.card (Face N) ≤ 16*Fintype.card (Site N) by omega)
  refine (sum_le_sum (s := univ) fun f _ => t f).trans ?_
  rw [sum_const,nsmul_eq_mul,card_univ]
  exact mul_le_mul_of_nonneg_right e p

variable [SecondCountableTopology G.Carrier] (ct : Continuous G.normalizedRealTrace)
  {β : ℝ} (bp : 0 < β)

include ct bp

theorem lower (s : small G O δ) (p : 0 ≤ δ) (o : IsOpen O) (one : 1 ∈ O) :
    exp (count N * (4*log ((haar G).real O) - 16*β*δ)) ≤ partition G N β := by
  let a := exp (-β * (16 * count N * δ))
  let A := box N G O
  let ν := base G N
  have i : Integrable (fun _ : Field G N => a) ν := integrable_const _
  have j : Integrable (weight β) ν :=
    (weight_cont ct β).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  have k : A.indicator (fun _ => a) ≤ weight (G := G) β := by
    intro U
    by_cases h : U ∈ A
    · rw [Set.indicator_of_mem h]
      apply exp_monotone
      exact mul_le_mul_of_nonpos_left (box_cost s p h) (neg_nonpos.mpr bp.le)
    · rw [Set.indicator_of_notMem h]
      exact (exp_pos _).le
  have m := box_meas N G O o
  have eq := integral_mono (i.indicator m) j k
  rw [integral_indicator_const _ m,smul_eq_mul,volume_eq] at eq
  apply le_trans _ eq
  have z := volume_pos G O o one
  have r : ((haar G).real O ^ 4)^Fintype.card (Site N) =
      exp (count N * (4 * log ((haar G).real O))) := by
    rw [count,exp_nat_mul,show (4:ℝ) = (↑(4:ℕ):ℝ) by norm_num,exp_nat_mul,exp_log z]
  unfold a
  rw [r,← exp_add]
  apply exp_monotone
  exact le_of_eq (by ring)

theorem cost (s : small G O δ) (p : 0 ≤ δ) (o : IsOpen O) (one : 1 ∈ O) :
    mean G N β ≤ count N * (16*δ - 4*log ((haar G).real O)/β) := by
  have b := exp_le_exp.mp ((lower (N := N) ct bp s p o one).trans (upper β ct))
  apply le_of_mul_le_mul_left _ bp
  field_simp
  linarith only [b]

#print axioms box_cost
#print axioms lower
#print axioms cost
end ObliqueWilson.Time.Pressure
