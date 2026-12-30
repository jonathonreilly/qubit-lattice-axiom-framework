import WilsonDynamics
import WilsonFourth

/-!
Use the two parities of an arbitrary increasing list of 2·2ᵏ
layers. Both masks have finite support inside the given band.
The inner endpoint belongs to the first mask.
-/
noncomputable section
open MeasureTheory YangMills.Wilson StressCharge
open scoped Classical
namespace ObliqueWilson.Wave.Band
open Fold

def mask (r : ℕ → ℕ) (k e i : ℕ) : Bool :=
  decide (∃ j < 2^k, i = r (2*j+e))

theorem mem (r : ℕ → ℕ) (k e j : ℕ) (hj : j < 2^k) :
    mask r k e (r (2*j+e)) := decide_eq_true ⟨j,hj,rfl⟩

theorem separate {r : ℕ → ℕ} (inc : StrictMono r) (k i : ℕ)
    (h : mask r k 0 i) : ¬ mask r k 1 i := by
  intro g
  obtain ⟨j,_,hj⟩ := of_decide_eq_true h
  obtain ⟨l,_,hl⟩ := of_decide_eq_true g
  have := inc.injective (hj.symm.trans hl)
  omega

theorem within {r : ℕ → ℕ} (inc : StrictMono r) {k e i : ℕ} (he : e ≤ 1)
    (hi : mask r k e i) : r 0 ≤ i ∧ i < r (2*2^k) := by
  obtain ⟨j,hj,rfl⟩ := of_decide_eq_true hi
  exact ⟨inc.monotone (Nat.zero_le _),inc (by omega)⟩

variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (d : Depth N) (ct : Continuous G.normalizedRealTrace) (β : ℝ)
  [IsProbabilityMeasure (law G N β)]

def go (E O : ℕ → Bool) : Op G N := reflect d E ct β * reflect d O ct β

theorem reverse (E O : ℕ → Bool) :
    InversePair (law G N β) (go d ct β E O) (go d ct β O E) where
  iso f := by rw [go,Module.End.mul_apply,reflect_iso,reflect_iso]
  left := by
    apply LinearMap.ext
    intro f
    simp only [go,Module.End.mul_apply,twice,Module.End.one_apply]
  right := by
    apply LinearMap.ext
    intro f
    simp only [go,Module.End.mul_apply,twice,Module.End.one_apply]

theorem move {r : ℕ → ℕ} (inc : StrictMono r) (a : 2 < r 0)
    {k z : ℕ} (far : r (2*2^k) ≤ z) (j : ℕ) (hj : j < 2^k) :
    let v := (go d ct β (mask r k 0) (mask r k 1) ^ j) (probe d ct β (r 0))
    inside d (r (2*j)) v ∧ test (law G N β) (probe d ct β z) v = powerAt d β G z := by
  have keep : Kept d (tailMask z) (probe d ct β z) := predict_keep d β z
  induction j with
  | zero =>
    simp only [pow_zero,Module.End.one_apply,mul_zero]
    constructor
    · exact fun _ _ same => predict_layer d ct β a (fun x hx => same x hx.le)
    have l : r 0 ≤ z := (inc.monotone (Nat.zero_le _)).trans far
    have t : Kept d (tailMask (r 0)) (probe d ct β z) := by
      apply Kept.mono d keep
      simp only [tailMask,decide_eq_true_eq]
      exact fun _ h => l.trans h
    change (∫ U, predict d β (r 0) U * predict d β z U ∂law G N β) = _
    rw [← test_prediction d ct β _ (predict_cont d ct β z) t,
      test_prediction d ct β z (predict_cont d ct β z) keep]
    simp only [powerAt,sq]
  | succ j ih =>
    obtain ⟨p,h⟩ := ih (by omega)
    have x : r (2*j) ≤ r (2*j+1) := inc.monotone (by omega)
    have y : r (2*j+1) ≤ r (2*(j+1)) := inc.monotone (by omega)
    have t : r (2*(j+1)) ≤ z := (inc.monotone (by omega)).trans far
    obtain ⟨p₁,h₁⟩ := advance d ct β
      (fun U V eq => p U V (fun l hl => eq l (hl.trans x))) keep (y.trans t)
      (mem r k 1 j (by omega))
    obtain ⟨p₂,h₂⟩ := advance d ct β
      (fun U V eq => p₁ U V (fun l hl => eq l (hl.trans y))) keep t
      (mem r k 0 (j+1) hj)
    rw [pow_succ',Module.End.mul_apply]
    exact ⟨p₂,h₂.trans (h₁.trans h)⟩

theorem backward_mean {r : ℕ → ℕ} (inc : StrictMono r) (a : 2 < r 0)
    {k z : ℕ} (far : r (2*2^k) ≤ z) :
    test (law G N β) (probe d ct β (r 0))
      (avg (go d ct β (mask r k 1) (mask r k 0)) k (probe d ct β z)) =
      powerAt d β G z := by
  let T := go d ct β (mask r k 0) (mask r k 1)
  let S := go d ct β (mask r k 1) (mask r k 0)
  let μ := law G N β
  have p := reverse d ct β (mask r k 0) (mask r k 1)
  have adjoint : adj μ T S := by
    intro u v
    have e := p.test_eq u (S v)
    rw [← Module.End.mul_apply,p.right,Module.End.one_apply] at e
    exact e
  have b (j : ℕ) (h : j < 2^k) :
      test μ (probe d ct β (r 0)) ((S^(0+j)) (probe d ct β z)) = powerAt d β G z := by
    rw [zero_add,← adjoint.pow j,symmetry]
    exact (move d ct β inc a far j h).2
  simpa only [pow_zero,Module.End.one_apply] using
    (read_avg S k 0 (probe d ct β z) (test μ (probe d ct β (r 0))) _ b)

#print axioms separate
#print axioms within
#print axioms move
#print axioms backward_mean
end ObliqueWilson.Wave.Band
