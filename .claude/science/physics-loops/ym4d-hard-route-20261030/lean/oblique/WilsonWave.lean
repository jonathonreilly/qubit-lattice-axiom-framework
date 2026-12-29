import WilsonWindow

/-!
The finite trial criterion for the full numerical energy set.
Only the one-offset common matching is used to pass to a limit.
The comparison, shell data and trial estimates remain inputs.
-/
noncomputable section
open YangMills.Wilson MeasureTheory StressCharge Finset Filter Topology
namespace ObliqueWilson.Wave
open Fold
variable {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace)
  {ι α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
  (l : Filter ι) (u : ι → Cutoff)

def criterion : Prop :=
  ∀ ε : ℝ, 0 < ε → ∃ᶠ m : ℕ in atTop, ∃ᶠ i in l,
    (∀ k < m, room (u i) k) ∧
    ∃ v, trial ct (u i) v m ≤ ε * m * |bare G u 1 (index 0) i|

theorem lift (matchPair : Bridge.matchOne p l G u) (h : criterion ct l u) :
    ∀ ε : ℝ, 0 < ε → ∃ᶠ n : ℕ in atTop, Scale.total p n ≤ ε*n := by
  obtain ⟨w,r⟩ := matchPair
  intro ε ep
  let b := |Offset.corr p Offset.unit 1 (R (0+7))|
  have bp : 0 ≤ b := abs_nonneg _
  have cp := factor_pos
  let δ := ε / (b+1)
  have dp : 0 < δ := by unfold δ; positivity
  refine (h (δ/factor) (by positivity)).mono ?_
  intro n hits
  have lim : Tendsto (fun i => w i ^ 2 * sumAt (u i) G n) l (𝓝 (Scale.total p n)) := by
    unfold Scale.total Scale.sample
    apply (tendsto_finsetSum _ (fun k _ => (r k).neg.const_mul (R (k+7)^8))).congr'
    filter_upwards with i
    rw [sumAt,mul_sum]
    exact sum_congr rfl fun k _ => by unfold bare; ring
  have ref : Tendsto (fun i => δ * n * |w i ^ 2 * bare G u 1 (index 0) i|)
      l (𝓝 (δ * n * b)) := (r 0).abs.const_mul _
  have a : δ * (b+1) = ε := div_mul_cancel₀ _ (by positivity)
  have z : δ * n * b ≤ ε * n := by
    linarith only [congrArg (· * (n:ℝ)) a,mul_nonneg dp.le (Nat.cast_nonneg (α := ℝ) n)]
  refine le_trans ?_ z
  by_contra! bad
  apply hits
  filter_upwards [ref.eventually_lt lim bad] with i hi wtn
  obtain ⟨ok,v,small⟩ := wtn
  have lower := (window ct (u i) v n ok).trans (mul_le_mul_of_nonneg_left small cp.le)
  rw [← mul_assoc,← mul_assoc,mul_div_cancel₀ _ cp.ne'] at lower
  rw [abs_mul,abs_of_nonneg (sq_nonneg _)] at hi
  exact (not_lt_of_ge (mul_le_mul_of_nonneg_left lower (sq_nonneg (w i)))) (by
    rw [show w i ^ 2 * (δ * n * |bare G u 1 (index 0) i|) =
      δ * n * (w i ^ 2 * |bare G u 1 (index 0) i|) by ring]
    exact hi)

theorem gap {A : Axis} {D : ℕ} (P : Rotation A D) (hd : 6 ≤ D)
    (curl : ∀ t, 0 < t → A.signal t = (p.u t).H)
    (matchPair : Bridge.matchOne p l G u) (h : criterion ct l u) : Gap A :=
  Scale.gap p P curl hd (lift ct p l u matchPair h)

#print axioms lift
#print axioms gap
end ObliqueWilson.Wave
