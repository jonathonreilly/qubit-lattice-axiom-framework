import StaplePass
import WilsonTwoMasks

/-! Alternating projections. A finite prefactor depending on the
test and the volume is needed only before taking the moment rate. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple
open Fold Wave Information Local
variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ) [IsProbabilityMeasure (law G N β)]

structure Bridge (H A B : Region N) (r : ℝ) where
  left : Site N → ℝ
  right : Site N → ℝ
  lp : Weight A left
  rp : Weight B right
  anchor : ∀ i, A.has i → ¬ H.has i → 1 ≤ left i
  there : ∀ i, B.has i → left i ≤ r * right i
  back : ∀ i, A.has i → right i ≤ r * left i

variable (tr : ∀ g, |G.normalizedRealTrace g| ≤ 1) (small : |β| ≤ 1/64000)
  {A B H : Region N} {r : ℝ}

omit [NeZero N] [SecondCountableTopology G.Carrier] in
theorem rough (f : Obs G N) : Osc f (fun _ => 2 * ‖f‖) := by
  refine ⟨fun _ => by positivity,?_⟩
  intro i U V _
  have a (W) : |f W| ≤ ‖f‖ := by simpa only [Real.norm_eq_abs] using f.norm_coe_le_norm W
  exact (abs_sub _ _).trans (by rw [two_mul]; exact add_le_add (a U) (a V))

include tr small in
theorem angle (a : Bridge H A B r) (p : 0 < r) {f : Obs G N} (hf : A.reads f)
    (hz : ∀ g : Obs G N, H.reads g → test (law G N β) f g = 0) :
    let y := B.given ct β f
    let μ := law G N β
    test μ y y ≤ r^2 * test μ f f := by
  let L := A.given ct β
  let M := B.given ct β
  let T := L*M*L
  let μ := law G N β
  have sym : adj μ T T := by
    have v := Band.self_project A.d ct β A.k
    have h := (v.mul (Band.self_project B.d ct β B.k)).mul v
    rwa [← mul_assoc] at h
  have mp : 0 ≤ Band.mass β f := integral_nonneg fun _ => abs_nonneg _
  have iter (n : ℕ) : A.reads ((T^n) f) ∧
      Bound β ((T^n) f) a.left ((r^2)^n * Band.mass β f) := by
    induction n with
    | zero =>
      simpa only [pow_zero,Module.End.one_apply,one_mul] using
        And.intro hf (initial ct β tr small a.lp hf hz a.anchor)
    | succ n ih =>
      let g := (T^n) f
      have q := transfer ct β tr small a.rp p.le (by positivity) ih.2 a.there
      have k := transfer ct β tr small a.lp p.le (by positivity) q a.back
      rw [pow_succ',Module.End.mul_apply]
      change A.reads (L (M (L g))) ∧ Bound β (L (M (L g))) _ ((r^2)^(n+1) * _)
      rw [show L g = g from Wave.fixed A.d ct β ih.1,
        show (r^2)^(n+1) * Band.mass β f = ((r^2)^n * Band.mass β f * r) * r by ring]
      exact ⟨project_kept _ _ _ _ _,k⟩
  let x (n : ℕ) := test μ f ((T^n) f)
  have cs (n : ℕ) : x n ^ 2 ≤ x 0 * x (n+n) := by
    have e : x (n+n) = test μ ((T^n) f) ((T^n) f) := by
      unfold x
      rw [pow_add,Module.End.mul_apply,← sym.pow n]
    rw [e,show x 0 = test μ f f by simp [x]]
    exact Orbit.cs β _ _
  let c (_ : Site N) := 2*‖f‖
  have bound (n : ℕ) :
      x n ≤ (r^2)^n * (Band.mass β f * Local.cost a.left c) := by
    rw [← mul_assoc]
    exact (symmetry μ _ _).le.trans ((iter n).2 f c (rough f))
  have init : x 0 = test μ f f := by simp [x]
  have z := Band.geometric_rate x (init.symm ▸ (square μ).pos f) cs (sq_pos_of_pos p) bound
  have e : x 1 = test μ (M f) (M f) := by
    change test μ f ((T^1) f) = _
    rw [pow_one]
    change test μ f (L (M (L f))) = _
    rw [show L f = f from Wave.fixed A.d ct β hf,
      project_test A.d A.k ct β _ _ hf,project_test B.d B.k ct β f _ (project_kept _ _ _ _ _),symmetry]
  rw [init,e] at z
  exact z

#print axioms angle
end ObliqueWilson.Time.Staple
