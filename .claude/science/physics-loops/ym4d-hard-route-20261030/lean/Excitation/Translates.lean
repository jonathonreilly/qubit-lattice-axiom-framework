import Positions
import Gram

/-! Bounds independent of the number of translated test vectors. -/

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed

namespace Excitation
noncomputable section

def Spaced (a : ℤ → Fin 3 → ℝ) (D : ℝ) : Prop :=
  ∀ i j : ℤ, D * |((j-i : ℤ) : ℝ)| ≤ |(a j - a i) 0|

theorem along (D : ℝ) (hD : 0 < D) :
    Spaced (fun i : ℤ => ![D * i,0,0]) D := by
  intro i j
  change D * |((j-i : ℤ) : ℝ)| ≤ |D * (j:ℝ) - D * i|
  rw [Int.cast_sub,← mul_sub,abs_mul,abs_of_pos hD]

def batch (X : Upper) (a : ℤ → Fin 3 → ℝ) (s : Finset ℤ) (c : ℤ → ℂ) : PositiveSpan :=
  ∑ i ∈ s, c i • posTupleVec (shifted X (a i))

variable {σ : TupleFunctional} {hp : IsPosSemidef (reflectionForm σ)}
    {C : SystemsWithFiveBounds.LimitConstants} {D : ℝ} {a : ℤ → Fin 3 → ℝ}

def radius (C : SystemsWithFiveBounds.LimitConstants) (X : Upper) :=
  C.clusterRadius (push TimeAxis.timeReflection X.val) X.val

def amplitude (C : SystemsWithFiveBounds.LimitConstants) (X : Upper) :=
  |C.clusterConst (push TimeAxis.timeReflection X.val) X.val|

theorem apart (hD : 0 < D) (ha : Spaced a D) {i j : ℤ} (hij : i ≠ j) (t : ℝ≥0) :
    let v := (t:ℝ) • timeBasisVec + embedSpatial (a j - a i)
    D ≤ TorusMetric.euclidNormVec v ∧
    (TorusMetric.euclidNormVec v ^ 2)⁻¹ ≤ (D^2)⁻¹ * weight (j-i) := by
  intro v
  have h : |v 0| ≤ TorusMetric.euclidNormVec v := by
    rw [TorusMetric.euclidNormVec, ← Real.sqrt_sq_eq_abs]
    exact Real.sqrt_le_sqrt (Finset.single_le_sum (f := fun k => v k ^ 2)
      (fun _ _ => sq_nonneg _) (Finset.mem_univ _))
  have he : v 0 = (a j - a i) 0 := by
    change (t:ℝ) * timeBasisVec 0 + (a j - a i) 0 = _
    simp [timeBasisVec,PeriodicLattice.coordVec,TimeAxis.timeIdx]
  rw [he] at h
  have h₁ : (1:ℝ) ≤ |((j-i:ℤ):ℝ)| := by
    have : (1:ℤ) ≤ |j-i| := Int.one_le_abs (sub_ne_zero.mpr hij.symm)
    exact_mod_cast this
  have hm := (ha i j).trans h
  have hl := (le_mul_of_one_le_right hD.le h₁).trans hm
  refine ⟨hl,?_⟩
  have hq := pow_le_pow_left₀ (mul_nonneg hD.le (abs_nonneg _)) hm 2
  have hpos := hD.trans_le (le_mul_of_one_le_right hD.le h₁)
  have hi := (inv_le_inv₀ (sq_pos_of_pos (hD.trans_le hl)) (sq_pos_of_pos hpos)).mpr hq
  simpa only [weight,mul_pow,sq_abs,mul_inv] using hi

theorem evolved_bound (hr : HasReconstruction σ hp)
    (hc : SystemsWithFiveBounds.InverseSquareClustering C σ)
    (X : Upper) (hD : 0 < D) (hR : radius C X ≤ D) (ha : Spaced a D)
    {i j : ℤ} (hij : i ≠ j) (s t : ℝ≥0) :
    ‖⟪evolved σ hp X (a i) s,evolved σ hp X (a j) t⟫_ℂ‖ ≤
      amplitude C X * (D^2)⁻¹ * weight (j-i) := by
  let Y := push TimeAxis.timeReflection X.val
  let v := ((s+t:ℝ≥0):ℝ) • timeBasisVec + embedSpatial (a j - a i)
  obtain ⟨h₁,h₂⟩ := apart hD ha hij (s+t)
  rw [evolved,evolved,shift_matrix hr,spatial_pair hr,Complex.norm_real,Real.norm_eq_abs,mul_assoc]
  apply (hc Y X.val v (hR.trans h₁)).2.trans
  exact (mul_le_mul_of_nonneg_right (le_abs_self _) (inv_nonneg.mpr (sq_nonneg _))).trans
    (mul_le_mul_of_nonneg_left h₂ (abs_nonneg _))

theorem signal_bound (hr : HasReconstruction σ hp)
    (hc : SystemsWithFiveBounds.InverseSquareClustering C σ)
    (X : Upper) (hD : 0 < D) (hR : radius C X ≤ D) (ha : Spaced a D)
    {i j : ℤ} (hij : i ≠ j) (t : ℝ≥0) :
    ‖⟪signalVec σ hp X (a i) t,signalVec σ hp X (a j) t⟫_ℂ‖ ≤
      (4 * amplitude C X * (D^2)⁻¹) * weight (j-i) := by
  have h := evolved_bound hr hc X hD hR ha hij
  rw [signal_sub hr,signal_sub hr,inner_sub_left,inner_sub_right,inner_sub_right]
  apply le_trans (norm_sub_le _ _)
  apply le_trans (add_le_add (norm_sub_le _ _) (norm_sub_le _ _))
  linarith only [h t t,h t (t+(1+1)),h (t+(1+1)) t,h (t+(1+1)) (t+(1+1))]

def errorBound (C : SystemsWithFiveBounds.LimitConstants) (X : Upper) (D : ℝ) :=
  4 * amplitude C X * (D^2)⁻¹ * cost

theorem batch_estimate (hr : HasReconstruction σ hp)
    (hc : SystemsWithFiveBounds.InverseSquareClustering C σ)
    (X : Upper) (hD : 0 < D) (hR : radius C X ≤ D) (ha : Spaced a D)
    (s : Finset ℤ) (c : ℤ → ℂ) (k : ℕ) :
    |obs σ (batch X a s c) k - obs σ (posTupleVec X) k * energy s c| ≤
      errorBound C X D * energy s c := by
  let y (i : ℤ) := signalVec σ hp X (a i) k
  have he : obs σ (batch X a s c) k = ‖combo y s c‖^2 := by
    rw [readout hr]
    simp only [orbit,batch,combo,y,signalVec,map_sum,map_smul]
  rw [he]
  exact gram y (b := 4 * amplitude C X * (D^2)⁻¹) (by unfold amplitude; positivity)
    (fun i => signal_norm hr X (a i) k) (fun i j h => signal_bound hr hc X hD hR ha h k) s c

#print axioms along
#print axioms apart
#print axioms evolved_bound
#print axioms signal_bound
#print axioms batch_estimate
end
end Excitation
