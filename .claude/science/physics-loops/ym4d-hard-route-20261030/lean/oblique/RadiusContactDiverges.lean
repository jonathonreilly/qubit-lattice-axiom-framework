import RadiusContactVolume

/-! Definite mass in any bounded physical four-volume forces divergence of the ordinary variance. All weights may depend on the mesh and may have arbitrary signs. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Contact
open Columns Smear

open Filter Topology StressCharge
variable {α : Type*} [MeasurableSpace α] {p : FaceRay.Data α}
    (L : Mesh) (K : Momentum p)


variable (h : Smear.Match L K) {x : ℝ} (hx : 0 < x) (live : 0 < (p.u x).V)
    (c : ∀ n : ℕ, Site (2*(L.B n+1)) → ℝ)

def variance (n : ℕ) := Q (L.β n) (stressSum L (n:=n) (c n))

theorem centered (n : ℕ) :
    (∫ U, stressSum L (n:=n) (c n) U ∂law G (2*(L.B n+1)) (L.β n)) = 0 := by
  simp only [stressSum,ContinuousMap.smul_apply,smul_eq_mul]
  rw [integral_const_mul,Pin.sum_zero,mul_zero]

include h hx live
theorem smeared_escape {M m : ℝ} (hp : 0 < M) (mp : 0 < m)
    (mass : ∀ᶠ n in atTop, carries L (n:=n) M m (c n)) :
    Tendsto (variance L c) atTop atTop := by
  refine tendsto_atTop.2 fun C => ?_
  have t := (divergence L K h hx live).const_mul_atTop
    (by have := Noise.strictly; positivity : 0 < Noise.floorCost/6586 * m^2)
  filter_upwards [t.eventually_ge_atTop (M*C),mass,L.fits 1 one_pos] with n a b d
  exact le_of_mul_le_mul_left (a.trans (read_price L (by omega) mp hp b)) hp

theorem vanish {M C : ℝ} (hp : 0 < M)
    (bounded : ∀ᶠ n in atTop, variance L c n ≤ C)
    (S : ∀ n : ℕ, Finset (Site (2*(L.B n+1))))
    (vol : ∀ᶠ n in atTop, L.a n ^ 4 * (S n).card ≤ M) :
    Tendsto (fun n => ∑ y ∈ S n, |c n y|) atTop (𝓝 0) := by
  refine Metric.tendsto_nhds.mpr fun ε ep => ?_
  have t := (divergence L K h hx live).const_mul_atTop
    (by have := Noise.strictly; positivity : 0 < Noise.floorCost/6586 * ε^2)
  filter_upwards [t.eventually_gt_atTop (M*C),bounded,vol,L.fits 1 one_pos] with n a b e d
  rw [Real.dist_eq,sub_zero,abs_of_nonneg (sum_nonneg fun _ _ => abs_nonneg _)]
  by_contra! large
  have r := read_price L (n:=n) (c:=c n) (by omega) ep hp ⟨S n,e,large⟩
  exact (not_le.mpr a) (r.trans (mul_le_mul_of_nonneg_left b hp.le))

#print axioms centered
#print axioms smeared_escape
#print axioms vanish
end Contact
end ObliqueWilson.Time.Staple.Radius
