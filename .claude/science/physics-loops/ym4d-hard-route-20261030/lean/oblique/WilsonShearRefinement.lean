import WilsonShearUltraviolet

/-! A refining sequence, with a common field normalization.
Matching is a separate hypothesis on positive physical separations. -/
noncomputable section
open MeasureTheory Real Finset StressCharge
namespace ObliqueWilson.Time.Shear.Smear
variable {α : Type*} [MeasurableSpace α] {p : FaceRay.Data α}

open Filter Topology

structure Mesh where
  B : ℕ → ℕ
  β : ℕ → ℝ
  a : ℕ → ℝ
  Z : ℕ → ℝ
  t : ℕ → ℝ → ℕ
  bp : ∀ n, 0 ≤ β n
  pos : ∀ n, 0 < a n
  fine : Tendsto a atTop (𝓝 0)
  fits : ∀ r : ℝ, 0 < r → ∀ᶠ n in atTop, 14 ≤ t n r ∧ t n r ≤ B n + 1
  scale : ∀ r : ℝ, 0 < r → Tendsto (fun n => a n * t n r) atTop (𝓝 r)

variable (L : Mesh) (K : Momentum p)

def observed (n : ℕ) (r : ℝ) :=
  L.Z n ^ 2 * sample (2*(L.B n+1)) (L.β n) (L.t n r)

def Match : Prop := ∀ r : ℝ, 0 < r →
  Tendsto (fun n => observed L n r) atTop (𝓝 (M K r))

theorem scale_bound {r : ℝ} (hr : 0 < r) :
    ∀ᶠ n in atTop, (L.a n * L.t n r)^4 * observed L n r ≤
      5374781568 * (L.Z n ^ 2 * L.a n ^ 4) := by
  filter_upwards [L.fits r hr] with n hn
  have h := pair_bound (L.β n) (N:=2*(L.B n+1)) rfl (L.bp n) hn.1 hn.2
  unfold observed
  linarith only [mul_le_mul_of_nonneg_left h
    (show 0 ≤ L.Z n ^ 2 * L.a n ^ 4 by positivity)]

theorem escapes (matchV : Match L K) {x : ℝ} (hx : 0 < x) (live : 0 < (p.u x).V) :
    Tendsto (fun n => L.Z n ^ 2 * L.a n ^ 4) atTop atTop := by
  apply tendsto_atTop.2
  intro C
  obtain ⟨r,hr,_,big⟩ := arbitrarily_large K hx live (5374781568*C)
  have h := ((L.scale r hr).pow 4).mul (matchV r hr)
  filter_upwards [h.eventually (lt_mem_nhds big),scale_bound L hr] with n a b
  linarith only [a,b]

#print axioms scale_bound
#print axioms escapes
end ObliqueWilson.Time.Shear.Smear
