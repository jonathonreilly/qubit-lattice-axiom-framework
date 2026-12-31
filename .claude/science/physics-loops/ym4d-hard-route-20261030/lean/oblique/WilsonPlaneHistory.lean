import WilsonPlaneLastPair
import WilsonTimeVanishing

/-! With a spectral gap, the finitely many earlier readings
are eventually affordable even with no delay. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Filter
namespace ObliqueWilson.Time.Curvature
open Fold Wave ObliqueWilson.Time.Dyadic
open StressCharge Wave.Band.Transverse

variable {A : Axis} {d : ℕ} (P : Rotation A d) (hd : 6 ≤ d)
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
  (curl : ∀ t, 0 < t → A.signal t = (p.u t).H)
variable {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (s : SymmTrace G) (cy : Cyclic G)
  {ι : Type*} (u : ι → Cutoff) (l : Filter ι) (w : ι → ℝ)
  (matchAxis : matched p G u l w)
variable (sup : supported p A)
include sup

theorem discount (g : Gap A) :
    ∀ᶠ m : ℕ in atTop, W P 8 ≤ 4^m * floorW P ∧
      ∀ k < m, factor 8 * 1024^k * Z p k < 4^m * floorW P := by
  have hp := floor_pos P
  have t : Tendsto (fun m : ℕ => (4:ℝ)^m * floorW P) atTop atTop :=
    (tendsto_pow_atTop_atTop_of_one_lt (by norm_num)).atTop_mul_const hp
  have a := (Regular.weighted p g sup).const_mul (factor 8)
  rw [mul_zero] at a
  obtain ⟨j,h⟩ := eventually_atTop.mp (a.eventually (gt_mem_nhds hp))
  have e : ∀ᶠ m : ℕ in atTop, ∀ k ∈ range j,
      factor 8 * 1024^k * Z p k < 4^m * floorW P :=
    (eventually_all_finset _).mpr (fun k _ => t.eventually (eventually_gt_atTop _))
  filter_upwards [t.eventually (eventually_ge_atTop (W P 8)),e] with m b v
  refine ⟨b,fun k km => ?_⟩
  rcases lt_or_ge k j with z|z
  · exact v k (mem_range.mpr z)
  have x := mul_lt_mul_of_pos_left (h k z) (by positivity : (0:ℝ) < 4^k)
  have u := mul_le_mul_of_nonneg_right (pow_le_pow_right₀ (by norm_num : (1:ℝ) ≤ 4) km.le) hp.le
  rw [show (1024:ℝ)^k = 4^k * 256^k by rw [← mul_pow]; norm_num]
  linarith only [x,u]

omit [SecondCountableTopology G.Carrier] in
include matchAxis in
theorem past_passes (g : Gap A) (r : ℕ) :
    ∀ᶠ m : ℕ in atTop, ∀ᶠ i in l, earlier P m r (scaledPair G (u i) (w i)) := by
  filter_upwards [discount P p sup g] with m b
  have e := mul_le_mul_of_nonneg_left (le_mul_of_one_le_left (floor_pos P).le
    (one_le_pow₀ (by norm_num : (1:ℝ) ≤ 4) (n:=r))) (by positivity : (0:ℝ) ≤ 4^m)
  have a : ∀ᶠ i in l, ∀ k ∈ range m, factor 8 * 1024^k *
      scaledPair G (u i) (w i) k < 4^m * floorW P :=
    (eventually_all_finset _).mpr fun k hk =>
      ((matchAxis k).const_mul (factor 8 * 1024^k)).eventually
        (gt_mem_nhds (b.2 k (mem_range.mp hk)))
  exact a.mono fun _ h => ⟨b.1.trans e,fun k hk => (h k (mem_range.mpr hk)).le.trans e⟩

#print axioms discount
#print axioms past_passes
end ObliqueWilson.Time.Curvature
