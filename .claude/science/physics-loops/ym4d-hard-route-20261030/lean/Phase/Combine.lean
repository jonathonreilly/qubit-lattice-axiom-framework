import Mixing
import Amplify

/-! Realize a finite sum of defects with arbitrary precision from below
by one test. No phase is selected before constructing the test. -/

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Phase
noncomputable section

variable {C : SystemsWithFiveBounds.LimitConstants} {A : DecompositionData}

theorem add_error {σ : TupleFunctional} {hp : IsPosSemidef (reflectionForm σ)}
    (hr : HasReconstruction σ hp) (X Y W : PositiveSpan) (n k : ℕ)
    (hw : posClass σ hp W = spaceShift σ hp (space n) (posClass σ hp Y)) :
    obs σ (X+W) k - (obs σ X k + obs σ Y k) =
    2 * (⟪pulse σ hp X k, spaceShift σ hp (space n) (pulse σ hp Y k)⟫_ℂ).re := by
  have he : pulse σ hp W k = spaceShift σ hp (space n) (pulse σ hp Y k) := by
    let T := timeShift σ hp
    let V := spaceShift σ hp (space n)
    have hm (v) : move T (V v) = V (move T v) := by
      change V v - T (1+1) (V v) = V (v - T (1+1) v)
      rw [map_sub,time_space hr]
    rw [pulse,pulse,hw]
    rw [hm,time_space hr]
  have hl (Z) : obs σ Z k = ‖pulse σ hp Z k‖^2 := readout hr Z k
  have ha : pulse σ hp (X+W) k = pulse σ hp X k + pulse σ hp W k := by
    simp only [pulse,map_add]
  rw [hl,hl,hl,ha,he,norm_add_sq (𝕜 := ℂ),shift_norm hr]
  change _ + 2 * (⟪_,_⟫_ℂ).re + _ - _ = _
  ring

theorem merge (hs : ∀ ξ, HasUniqueVacuum (A.comp ξ))
    (hc : ∀ ξ, SystemsWithFiveBounds.InverseSquareClustering C (A.comp ξ))
    (r : ℝ) (k : ℕ) (X Y : PositiveSpan) {ε : ℝ} (hε : 0 < ε) :
    ∃ Z : PositiveSpan, ∀ ξ, defect (A.comp ξ) r X k + defect (A.comp ξ) r Y k <
      defect (A.comp ξ) r Z k + ε := by
  classical
  choose W hW using fun n => shifted_test (space n) Y
  by_contra! h
  choose x hx using fun n => h (X + W n)
  let σ (n : ℕ) := A.comp (x n)
  choose hp hr _ using fun n => hs (x n)
  have he (j : ℕ) : Tendsto (fun n => obs (σ n) (X+W n) j -
      (obs (σ n) X j + obs (σ n) Y j)) atTop (𝓝 0) := by
    have ht := pulse_mix (σ := σ) (hp := hp) hr (fun n => hc (x n)) X Y j
    have hu := ((Complex.continuous_re.tendsto _).comp ht).const_mul (2:ℝ)
    rw [Complex.zero_re,mul_zero] at hu
    exact hu.congr fun n => (add_error (hr n) X Y (W n) n j (hW n _ _ (hr n))).symm
  have hlim := (he (k+1)).sub ((he k).const_mul r)
  rw [mul_zero,sub_zero] at hlim
  obtain ⟨n,hn⟩ := (hlim.eventually_const_lt (neg_lt_zero.mpr hε)).exists
  have bad := hx n
  dsimp only [σ] at hn
  unfold defect at bad
  linarith only [bad,hn]

theorem combine (hs : ∀ ξ, HasUniqueVacuum (A.comp ξ))
    (hc : ∀ ξ, SystemsWithFiveBounds.InverseSquareClustering C (A.comp ξ))
    (r : ℝ) (k : ℕ) (s : Finset PositiveSpan) :
    ∀ ε : ℝ, 0 < ε → ∃ Z : PositiveSpan, ∀ ξ,
      ∑ X ∈ s, defect (A.comp ξ) r X k < defect (A.comp ξ) r Z k + ε := by
  classical
  induction s using Finset.induction_on with
  | empty =>
    intro ε hε
    refine ⟨0,fun ξ => ?_⟩
    obtain ⟨_,hr,_⟩ := hs ξ
    simpa [defect,readout hr,orbit] using hε
  | @insert X s hx ih =>
    intro ε hε
    obtain ⟨Y,hY⟩ := ih _ (half_pos hε)
    obtain ⟨Z,hZ⟩ := merge hs hc r k X Y (half_pos hε)
    refine ⟨Z,fun ξ => ?_⟩
    rw [Finset.sum_insert hx]
    linarith only [hY ξ,hZ ξ]

#print axioms add_error
#print axioms merge
#print axioms combine
end
end Phase
