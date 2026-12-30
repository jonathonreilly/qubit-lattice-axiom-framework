import WilsonGaugeCorrelation
import WilsonTransverseGap

/-!
A sufficient physical-scale estimate on two single surfaces.
The trace, charges, spectral, normalization and convergence data
are hypotheses. The estimate counts exceptions before passage
to the limit.
-/
noncomputable section
open MeasureTheory YangMills.Wilson StressCharge Filter
namespace ObliqueWilson.Wave.Band
open Fold

variable {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (s : SymmTrace G) (cy : Cyclic G)

namespace Transverse
def compares (c : Cutoff) (k : ℕ) (r : ℝ) :=
  letI := probability (N := periodN c) G ct c.beta
  0 ≤ r ∧ comparisonOn (box (periodN c)) c.beta (layer (shell c k)) (layer (shell c (k+1)))
    r (invariant (G := G))

end Transverse

def decorrelated (c : Cutoff) (k : ℕ) := Transverse.compares ct c k (1/1024)

theorem spaced (c : Cutoff) (k : ℕ) :
    apart (layer (shell c k)) (layer (shell c (k+1))) 3 := by
  intro i j a b
  simp only [layer,decide_eq_true_eq] at a b
  have p := (start c).trans_le ((growing c).monotone (Nat.zero_le k))
  have e : shell c (k+1) = 2*shell c k := by
    rw [shell,shell,index,index,show k+1+7=k+7+1 by omega,pow_succ]
    ring
  unfold Nat.dist
  omega

include ct s cy in
theorem comparison_drop {N : ℕ} [NeZero N] (d : Depth N) (β : ℝ)
    [IsProbabilityMeasure (law G N β)] {t z : ℕ} (h : 2 < t) (hz : t ≤ z)
    (sep : apart (layer t) (layer z) 3)
    {r : ℝ} (hr : 0 ≤ r)
    (ok : comparisonOn d β (layer t) (layer z) r (invariant (G := G))) :
    powerAt d β G z ≤ r * powerAt d β G t := by
  let μ := law G N β
  let f := probe d ct β t
  let g := probe d ct β z
  have kg : Kept d (layer z) g := kept_layer d ct β (h.trans_le hz)
  have x : Kept d (tailMask t) g := by
    apply Kept.mono d (predict_keep d β z)
    simp only [tailMask,decide_eq_true_eq]
    exact fun i hi => hz.trans hi
  have e : test μ f g = test μ g g := (symmetry μ f g).trans
    ((test_prediction d ct β t g.continuous x).symm.trans
      (test_prediction d ct β z g.continuous (predict_keep d β z)))
  have a := (restrict_gauge d ct s cy β hr
    sep).mp ok f g (kept_layer d ct β h) kg (predict_turn d s β t)
      (predict_turn d s β z) trivial trivial
  have p : 0 ≤ test μ f f := (square μ).pos _
  have b : test μ g g ≤ r * test μ f f := peel (mul_nonneg hr p) (e ▸ a)
  change (∫ U, g U ^ 2 ∂μ) ≤ r * (∫ U, f U ^ 2 ∂μ)
  simp only [sq]
  exact b

namespace Transverse
include s cy in
theorem ratio {c : Cutoff} {k : ℕ} {r : ℝ} (h : compares ct c k r) :
    power c G (k+1) ≤ r * power c G k := by
  let := probability (N := periodN c) G ct c.beta
  exact comparison_drop ct s cy (box (periodN c)) c.beta
    ((start c).trans_le ((growing c).monotone (Nat.zero_le k)))
    ((growing c).monotone (Nat.le_succ _)) (spaced c k) h.1 h.2

end Transverse

include s cy in
theorem gauge_drop {c : Cutoff} {k : ℕ} (ok : decorrelated ct c k) :
    Transverse.drops c G k := by
  rw [Transverse.drops,div_eq_mul_one_div,mul_comm]
  exact Transverse.ratio ct s cy ok

variable {A : Axis} {D : ℕ} (P : Rotation A D) (hd : 6 ≤ D)
  {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
  (curl : ∀ t, 0 < t → A.signal t = (p.u t).H)
  {ι : Type*} (u : ι → Cutoff) (l : Filter ι)
  (w : ι → ℝ) (space : ∀ k, ∀ᶠ i in l, room (u i) k)
  (matchAxis : Transverse.matched p G u l w)

include P hd curl s cy matchAxis space in
theorem gap_of_tests (j : ℕ) (C : ℝ)
    (ok : ∀ L : ℕ, ∃ᶠ m in atTop, ∃ᶠ i in l,
      w i^2 * power (u i) G j ≤ C ∧
      5*failures (fun k => decorrelated ct (u i) (j+k)) m + L ≤ m) : Gap A := by
  apply Transverse.gap_of_lists P hd p curl ct u l w space matchAxis j C
  intro L
  exact (ok L).mono fun _ h => h.mono fun i e =>
    ⟨fun k => decorrelated ct (u i) (j+k),
      Transverse.certify ct u w e.1 _ (fun _ _ => gauge_drop ct s cy),e.2⟩

#print axioms spaced
#print axioms comparison_drop
#print axioms gauge_drop
#print axioms gap_of_tests
end ObliqueWilson.Wave.Band
