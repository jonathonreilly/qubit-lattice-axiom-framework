import StapleDistance
import WilsonSliceInterval

/-! A bound on the additional squared norm gained by observing B
alongside H. No regular conditional probabilities are required. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple
open Fold Wave Information Local
variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ) [IsProbabilityMeasure (law G N β)]

variable {A B H : Region N} {a b : ℕ} {f : Obs G N}

theorem difference (u v : Obs G N)
    (eq : test (law G N β) v u = test (law G N β) v v) :
    let μ := law G N β
    test μ (u-v) (u-v) = test μ u u - test μ v v := by
  dsimp only
  rw [map_sub,symmetry _ (u-v) u,symmetry _ (u-v) v,map_sub,map_sub,symmetry _ u v,eq]
  ring

variable (tr : ∀ g, |G.normalizedRealTrace g| ≤ 1) (small : |β| ≤ 1/64000)
include tr small

theorem conditional (D : Depth N) (ha : H.sub A) (hb : H.sub B)
    (lo : ∀ i, A.has i → ¬ H.has i → D.r i ≤ a)
    (hi : ∀ i, B.has i → ¬ H.has i → b ≤ D.r i)
    (hf : A.reads f) :
    let y := B.given ct β f
    let z := H.given ct β f
    let μ := law G N β
    test μ y y - test μ z z ≤ rate (b-a)^2 * (test μ f f - test μ z z) := by
  let z := H.given ct β f
  let μ := law G N β
  have k : H.reads z := project_kept _ _ _ _ _
  have l := H.reads_mono A ha k
  have m := H.reads_mono B hb k
  have useA : A.reads (f-z) := by
    intro U V
    simp only [ContinuousMap.sub_apply,hf U V,l U V]
  have zero (g : Obs G N) (h : H.reads g) : test μ (f-z) g = 0 := by
    rw [symmetry,map_sub,show test μ g z = test μ g f from project_test _ _ _ _ _ _ h,sub_self]
  have t := angle ct β tr small (strip D ha hb lo hi) (rate_pos _) useA zero
  have e : test μ z f = test μ z z := (project_test H.d H.k ct β f _ k).symm
  have g : test μ z (B.given ct β f) = test μ z z :=
    (project_test _ _ _ _ _ _ m).trans e
  dsimp only at t
  rw [map_sub,show B.given ct β z = z from Wave.fixed B.d ct β m,
    difference β _ _ g,difference β _ _ e] at t
  exact t

theorem centered_strip (D : Depth N)
    (lo : ∀ i, A.has i → D.r i ≤ a)
    (hi : ∀ i, B.has i → b ≤ D.r i)
    (hf : A.reads f) (h : (∫ U, f U ∂law G N β) = 0) :
    let y := B.given ct β f
    let μ := law G N β
    test μ y y ≤ rate (b-a)^2 * test μ f f := by
  let H := times N (fun _ => False)
  have none (i : Site N) : ¬ H.has i := fun u => (at_time (fun _ => False) i).mp u
  apply angle ct β tr small
    (strip D (H := H) (A := A) (B := B) (fun i u => (none i u).elim)
      (fun i u => (none i u).elim) (fun i u _ => lo i u) (fun i u _ => hi i u))
    (rate_pos _) hf
  intro g k
  have c (U) : g U = g 1 := Band.same_kept H.d k fun i u => (none i u).elim
  change (∫ U, g U * f U ∂law G N β) = 0
  simp only [c,integral_const_mul,h,mul_zero]

#print axioms conditional
#print axioms centered_strip
end ObliqueWilson.Time.Staple
