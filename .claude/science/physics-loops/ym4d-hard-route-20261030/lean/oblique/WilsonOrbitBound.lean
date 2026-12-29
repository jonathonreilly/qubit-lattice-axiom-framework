import WilsonAverageCuts
import WilsonRelay

/-!
A bound for the distance from an even-wall source to every
odd-wall function. The source is odd through an even cut. No
support or parity under full exchange is required of the test.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Wave
open Fold
variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (d : Depth N) (ct : Continuous G.normalizedRealTrace) (β : ℝ)
namespace Orbit
variable {K : ℕ → Bool} {b : ℕ} (h : Grid K b) (symm : SymmTrace G)
variable {f y : Obs G N} (hf : Kept d (walls b 0) f) (hy : Kept d (walls b 1) y)
include ct h symm hf hy

theorem orbit_point (n : ℕ) (odd : ∀ U, f (flip d (2*n*b) U) = -f U)
    (U : Field G N) {δ : ℝ} (dp : 0 ≤ δ) (small : ∀ i ≤ 2*n, δ ≤ 1 - q d β K b i U ^ 2) :
    δ^2 * (loss d β K b f (2*n+1) U + avg d β K b f (2*n+1) U ^ 2) ≤
      8 * (loss d β K b (fun V => f V - y V) (2*n+1) U +
        avg d β K b (fun V => f V - y V) (2*n+1) U ^ 2) := by
  let x := fun i => inc d β K b f i U
  let z := fun i => inc d β K b y i U
  have first : z 0 = 0 := by simp only [z,inc,avg,first_odd d hy h.pos,sub_self,zero_div]
  have e (j : ℕ) : x (2*j+1) = q d β K b (2*j) U * x (2*j) :=
    inc_next d ct β h symm f (2*j) (same_flips d b h.pos hf (fun _ => by omega)) U
  have o (j : ℕ) : z (2*j+2) = q d β K b (2*j+1) U * z (2*j+1) :=
    inc_next d ct β h symm y (2*j+1) (same_flips d b h.pos hy (fun _ => by omega)) U
  rw [terminal d ct β h symm f (2*n) odd]
  refine le_trans ?_ (mul_le_mul_of_nonneg_left (le_add_of_nonneg_right (sq_nonneg _))
    (by norm_num : (0:ℝ) ≤ 8))
  simp only [loss,inc_sub]
  exact relay (fun i => q d β K b i U) x z n dp small first e o

variable [IsProbabilityMeasure (law G N β)]

theorem separation (n : ℕ) (odd : ∀ U, f (flip d (2*n*b) U) = -f U)
    {a : Obs G N} (ha : Stable d K b a) (dp : ∀ U, 0 ≤ a U)
    (small : ∀ U i, i ≤ 2*n → a U ≤ 1 - q d β K b i U ^ 2) :
    test (law G N β) (a*a*f) f ≤ 8 * test (law G N β) (f-y) (f-y) := by
  let μ := law G N β
  let z : Field G N → ℝ := fun U => f U - y U
  have cz : Continuous z := f.continuous.sub y.continuous
  have kf := Kept.mono d hf (h.sub 0)
  have ky := Kept.mono d hy (h.sub 1)
  have kz : Kept d K z := fun U V => by simp only [z,kf U V,ky U V]
  have one : Stable d K b (1 : Obs G N) := ⟨fun _ _ => rfl, fun _ _ => rfl⟩
  let m := 2*n+1
  have e : test μ (a*a*f) f = ∫ U, (a*a) U * f U ^ 2 ∂μ := by
    change (∫ U, f U * (a U * a U * f U) ∂μ) = _
    apply integral_congr_ae
    filter_upwards with U
    simp only [ContinuousMap.mul_apply]
    ring
  have c : test μ (f-y) (f-y) = ∫ U, (1 : Obs G N) U * z U ^ 2 ∂μ := by
    simp only [ContinuousMap.one_apply,one_mul,sq]
    rfl
  rw [e,c,← variance d ct β h symm f.continuous kf (ha.mul ha) m,
    ← variance d ct β h symm cz kz one m,← integral_const_mul]
  have int {g : Field G N → ℝ} (cg : Continuous g) (r : Obs G N) :
      Integrable (fun U => r U * (loss d β K b g m U + avg d β K b g m U ^ 2)) μ :=
    (r.continuous.mul ((loss_cont d ct β symm cg K b m).add
      ((avg_cont d ct β symm cg K b m).pow 2))).integrable_of_hasCompactSupport
      (HasCompactSupport.of_compactSpace _)
  apply integral_mono (int f.continuous (a*a)) ((int cz 1).const_mul 8)
  intro U
  simp only [ContinuousMap.mul_apply,ContinuousMap.one_apply,one_mul]
  rw [← sq]
  exact orbit_point d ct β h symm hf hy n odd U (dp U) (small U)

#print axioms orbit_point
#print axioms separation
end Orbit
end ObliqueWilson.Wave
