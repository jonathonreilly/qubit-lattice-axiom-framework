import Thermal.ChannelDecay
import Thermal.Mixed

namespace GapChain.Thermal
open MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 1000000
open Filter Stage3 Stage3b ShortSteps Wilson.Assembly
open scoped BigOperators Topology InnerProductSpace ComplexConjugate
open YangMills YangMills.Construction TransferOperators SeparatedTuples
open ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction LimitTheorem
open InfiniteLattice

theorem channel_windows {I J : Type} [Fintype I] [Fintype J] {u w : ℕ}
    {r β : ℝ} (hr : 0 < r) (Γ : CubicPeriodSublattice)
    (ht : Radial β Γ.side (Real.exp r)) {n : ℕ} (hv : 2*(u+n+w+3) ≤ Γ.side)
    {G P : ChannelSpace Γ.side → ℝ} {K M : ℝ}
    (F : WordFamily (fun _ => Γ.side) Γ.side I u) (H : WordFamily (fun _ => Γ.side) Γ.side J w)
    (x : I → ℂ) (y : J → ℂ) (b : ZMod Γ.side)
    (hG : ∀ z, (G z : ℂ) = F.value x b z)
    (hP : ∀ z, (P z : ℂ) = H.value y (b+((u+n+3 : ℕ) : ZMod Γ.side)) z)
    (hf : ∀ z, ‖G z‖ ≤ K) (hg : ∀ z, ‖P z‖ ≤ M) :
    ‖periodicMean Γ β (fun z => G z * P z) - periodicMean Γ β G * periodicMean Γ β P‖ ≤
      K*M / (Real.exp r - 1) * Real.exp (-r*n) := by
  obtain ⟨cG,sG⟩ := channel_word F x b hG
    (S := fun i => channelRadius b i ≤ u) (channel_near (w := u) b (by omega))
  obtain ⟨cP,sP⟩ := channel_word H y _ hP
    (S := fun i => u+(n+2) ≤ channelRadius b i) (channel_far (a := u) (n := n) (w := w) b (by omega))
  simp only [periodicMean,← Complex.ofReal_mul,← Complex.ofReal_sub,Complex.norm_real,Real.norm_eq_abs]
  exact channel_cov (a := u) (n := n) (b := b) (by omega) hr ht
    (f := ⟨G,cG⟩) (g := ⟨P,cP⟩) sG sP hf hg

theorem channel_shift {K M r : ℝ} (hK : 0 ≤ K) (hM : 0 ≤ M) (hr : 0 < r)
    (d D : ℕ) :
    let C := (2*K*M + K*M / (Real.exp r-1)) * Real.exp (r*D)
    (d ≤ D → 2*K*M ≤ C*Real.exp (-r*d)) ∧
    (∀ n : ℕ, d ≤ n + D → K*M / (Real.exp r-1) * Real.exp (-r*n) ≤ C*Real.exp (-r*d)) := by
  have hh := sub_pos.mpr (Real.one_lt_exp_iff.mpr hr)
  dsimp only
  rw [mul_assoc _ (Real.exp _),← Real.exp_add]
  constructor
  · intro h
    refine le_trans (le_add_of_nonneg_right (show 0 ≤ K*M / (Real.exp r-1) by positivity)) ?_
    apply le_mul_of_one_le_right (by positivity)
    exact Real.one_le_exp_iff.mpr (by nlinarith [(show (d:ℝ) ≤ D by exact_mod_cast h)])
  intro n h
  apply mul_le_mul (le_add_of_nonneg_left (by positivity)) _ (by positivity) (by positivity)
  apply Real.exp_le_exp.mpr
  have he : (d:ℝ) ≤ n+D := by exact_mod_cast h
  nlinarith

#print axioms channel_windows
#print axioms channel_shift
end
end GapChain.Thermal
