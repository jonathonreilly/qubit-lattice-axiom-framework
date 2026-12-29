import Uniform

/-! Perturb any test by an arbitrarily small amount. For any factor
below the best one, the resulting norm can beat any fixed multiple
of the predicted exponential at some common age. -/

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Phase
noncomputable section

variable {A : DecompositionData} {σ : TupleFunctional} {S : CumulantFamily}

def sizeAt (τ : TupleFunctional) (Z : PositiveSpan) (k : ℕ) := Real.sqrt (obs τ Z k)

theorem size_eq {hp : IsPosSemidef (reflectionForm σ)} (hr : HasReconstruction σ hp)
    (Z : PositiveSpan) (k : ℕ) : sizeAt σ Z k = ‖pulse σ hp Z k‖ := by
  rw [sizeAt,readout hr,orbit,Real.sqrt_sq (norm_nonneg _)]
  rfl

theorem square (hs : HasUniqueVacuum σ) (Z : PositiveSpan) (k : ℕ) :
    sizeAt σ Z k ^ 2 = obs σ Z k := by
  obtain ⟨hp,hr,_⟩ := hs
  rw [size_eq hr,readout hr]
  rfl

theorem addition (hs : HasUniqueVacuum σ) (X Y : PositiveSpan) (k : ℕ) :
    sizeAt σ (X+Y) k ≤ sizeAt σ X k + sizeAt σ Y 0 := by
  obtain ⟨hp,hr,_⟩ := hs
  rw [size_eq hr,size_eq hr,size_eq hr]
  simp only [pulse,map_add,Nat.cast_zero,(dynamics hr).zero]
  exact (norm_add_le _ _).trans (add_le_add le_rfl ((dynamics hr).contraction _ _))

theorem variation (hs : HasUniqueVacuum σ) (X Y : PositiveSpan) (k : ℕ) :
    sizeAt σ X k ≤ sizeAt σ Y k + sizeAt σ (Y-X) 0 := by
  have ha := addition hs Y (X-Y) k
  rw [show Y + (X-Y) = X by abel] at ha
  obtain ⟨hp,hr,_⟩ := hs
  have he : pulse σ hp (X-Y) 0 = -pulse σ hp (Y-X) 0 := by
    apply eq_neg_iff_add_eq_zero.mpr
    unfold pulse
    rw [← map_add,← map_add,← map_add,show X-Y+(Y-X) = 0 by abel,map_zero,map_zero,map_zero]
  simpa only [size_eq hr,he,norm_neg] using ha

theorem join {C : SystemsWithFiveBounds.LimitConstants}
    (hs : ∀ ξ, HasUniqueVacuum (A.comp ξ))
    (hc : ∀ ξ, SystemsWithFiveBounds.InverseSquareClustering C (A.comp ξ))
    (X Y : PositiveSpan) (k : ℕ) {ε : ℝ} (he : 0 < ε) :
    ∃ W : PositiveSpan, (∀ ξ j, sizeAt (A.comp ξ) W j = sizeAt (A.comp ξ) Y j) ∧
      ∀ ξ, obs (A.comp ξ) Y k < obs (A.comp ξ) (X+W) k + ε := by
  classical
  choose W hW using fun n => shifted_test (space n) Y
  have hu (n : ℕ) (ξ j) : sizeAt (A.comp ξ) (W n) j = sizeAt (A.comp ξ) Y j := by
    obtain ⟨hp,hr,_⟩ := hs ξ
    rw [size_eq hr,size_eq hr,pulse,pulse,hW n _ _ hr]
    let T := timeShift (A.comp ξ) hp
    let V := spaceShift (A.comp ξ) hp (space n)
    have hm (v) : move T (V v) = V (move T v) := by
      change V v - T (1+1) (V v) = V (v - T (1+1) v)
      rw [map_sub,time_space hr]
    rw [hm,time_space hr,shift_norm hr]
  by_contra! h
  choose x hx using fun n => h (W n) (hu n)
  let τ (n : ℕ) := A.comp (x n)
  choose hp hr _ using fun n => hs (x n)
  have ht := pulse_mix (σ := τ) (hp := hp) hr (fun n => hc (x n)) X Y k
  have hlim := ((Complex.continuous_re.tendsto _).comp ht).const_mul (2:ℝ)
  rw [Complex.zero_re,mul_zero] at hlim
  have hz : Tendsto (fun n => obs (τ n) (X+W n) k -
      (obs (τ n) X k + obs (τ n) Y k)) atTop (𝓝 0) :=
    hlim.congr fun n => (add_error (hr n) X Y (W n) n k (hW n _ _ (hr n))).symm
  obtain ⟨n,hn⟩ := (hz.eventually_const_lt (neg_lt_zero.mpr he)).exists
  have hp' : 0 ≤ obs (τ n) X k := by
    rw [← square (hs (x n))]
    exact sq_nonneg _
  dsimp only [τ] at hn hp'
  linarith only [hn,hp',hx n]

theorem grow (hs : HasUniqueVacuum σ) {r δ : ℝ} (hr : 0 < r)
    {Y : PositiveSpan} (hd : δ ≤ defect σ r Y 0)
    {k : ℕ} {B : ℝ} (hk : r * B < k * δ) : B * r^k < obs σ Y k := by
  have hn (j) : 0 ≤ obs σ Y j := by rw [← square hs]; exact sq_nonneg _
  have ht := obs_curved hs Y r
  have hm : δ ≤ max (obs σ Y 1 - r * obs σ Y 0) 0 := hd.trans (le_max_left _ _)
  have h := (hk.trans_le (mul_le_mul_of_nonneg_left hm (Nat.cast_nonneg k))).trans_le
    (tangent hr hn ht k)
  exact (lt_div_iff₀ (pow_pos hr _)).mp (lt_of_mul_lt_mul_left h hr.le)

#print axioms size_eq
#print axioms square
#print axioms addition
#print axioms variation
#print axioms join
#print axioms grow
end
end Phase
