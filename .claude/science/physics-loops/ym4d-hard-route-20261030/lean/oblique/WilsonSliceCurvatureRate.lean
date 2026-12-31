import WilsonSliceCurvatureGrid

/-!
A surplus over 72 on one finite list controls the entire dyadic
sum. There is no division by a correlation or by the signal.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Curvature
open Fold Wave ObliqueWilson.Time.Dyadic

def constant : ℝ := 65793 + 32768*362880

def surplus (c : Cutoff) (G : GaugeModel) (L : ℝ) (m : ℕ) :=
  ∃ g : ℕ → Obs G (periodN c), (∀ i, wall (g i)) ∧
    L * signal (sample c G) (2^m) ≤
      m * (measured (probeAt c g) (2^m) - 72*signal (sample c G) (2^m))

variable (c : Cutoff) {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (s : SymmTrace G) (cy : Cyclic G)
  {m : ℕ} (h : room c (m+1)) (hm : 2 ≤ m)

include ct s cy h hm

theorem limit_reading (g : ℕ → Obs G (periodN c)) (test : ∀ i, wall (g i)) :
    measured (probeAt c g) (2^m) - 72*signal (sample c G) (2^m) ≤ 362880*sample c G 1 := by
  have p : 4 ≤ 2^m := pow_le_pow_right₀ (by decide : (1:ℕ) ≤ 2) hm
  have a := falling c ct s cy h (n:=2^m) (by omega) (by omega)
  have b := falling c ct s cy h (n:=2^m+1) (by omega) le_rfl
  exact (ceiling _ _ p a.1 (b.2 _ _ (by omega) (by omega) le_rfl)
    (detected c ct s cy h g test)).trans
    (mul_le_mul_of_nonneg_left (a.2 1 4 (by decide) (by decide) p) (by norm_num))

theorem rate {L : ℝ} (p : 0 ≤ L) (small : L ≤ m) (a : surplus c G L m) :
    L * Dyadic.series c G (m+1) ≤ constant * m * entry c G 0 0 := by
  obtain ⟨g,test,x⟩ := a
  have e : entry c G 0 0 = sample c G 1 := by rw [← match_entry,pow_zero]
  rw [← match_series,e]
  have v : 1 ≤ (2:ℕ)^m := one_le_pow₀ (by decide)
  have r := falling c ct s cy h v (Nat.le_succ _)
  have nn := r.1.trans (r.2 1 _ le_rfl v le_rfl)
  have t := x.trans (mul_le_mul_of_nonneg_left (limit_reading c ct s cy h hm g test)
    (Nat.cast_nonneg m))
  unfold constant
  linarith only [mul_le_mul_of_nonneg_left (comparison _ hm r) p,
    mul_le_mul_of_nonneg_right small nn,t]

#print axioms limit_reading
#print axioms rate
end ObliqueWilson.Time.Curvature
