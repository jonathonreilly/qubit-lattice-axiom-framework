import WilsonTimeReplace

/-!
Hold the near plane fixed. The variance added by moving the
other plane is bounded by the innovation on the next, possibly
larger, step divided by a single-plane price.
-/
noncomputable section
open MeasureTheory YangMills.Wilson
namespace ObliqueWilson.Time
open Fold Wave

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)
  [IsProbabilityMeasure (law G N β)]

theorem variational (K L : Slab N) (h : Within K L)
    (v : Obs G N) (hv : Kept K.depth (tailMask 3) v) :
    powerAt L.depth β G 3 - powerAt K.depth β G 3 ≤
      ∫ U, (pred ct β L U - v U)^2 ∂law G N β := by
  let μ := law G N β
  let u := pred ct β K
  let g := pred ct β L
  have vl : Kept L.depth (tailMask 3) v := by
    intro U V
    rw [← hv (sew L.depth (tailMask 3) U V) V,← hv U V]
    congr 1
    funext x
    by_cases e : 3 ≤ K.depth.r x
    · have a := (K.exterior x).mp e
      have b := (L.exterior x).mpr ⟨h.1.trans a.1,a.2.trans h.2⟩
      simp [sew,tailMask,e,b]
    · simp [sew,tailMask,e]
  have eq : test μ v g = test μ v u :=
    (pred_test ct β L v vl).trans (pred_test ct β K v hv).symm
  have x : 0 ≤ test μ (u-v) (u-v) := (square μ).pos _
  rw [map_sub,symmetry μ (u-v) u,symmetry μ (u-v) v,map_sub,map_sub,symmetry μ u v] at x
  have e : test μ (g-v) (g-v) = ∫ U, (g U - v U)^2 ∂μ := by
    simp only [sq]
    rfl
  change _ ≤ ∫ U, (g U - v U)^2 ∂μ
  rw [← e,map_sub,symmetry μ (g-v) g,symmetry μ (g-v) v,map_sub,map_sub,symmetry μ g v,eq]
  have a : test μ u u = _ := pred_power ct β K
  have b : test μ g g = _ := pred_power ct β L
  linarith only [a,b,x]

variable (tr : ∀ x, |G.normalizedRealTrace x| ≤ 1)
include ct tr

theorem far_drop (K L J : Slab N) (a : K.a = L.a) (a' : L.a = J.a)
    (b : K.b < L.b) (b' : L.b < J.b) :
    powerAt L.depth β G 3 - powerAt K.depth β G 3 ≤
      (1-share N β) * (powerAt J.depth β G 3 - powerAt K.depth β G 3) := by
  let t : ZMod N := L.b
  have ls := L.span
  have lr := L.right
  have val : t.val = L.b := by
    unfold t
    rw [ZMod.val_natCast,Nat.mod_eq_of_lt (by omega)]
  have nz : t ≠ 0 := by
    intro e
    rw [e,ZMod.val_zero] at val
    omega
  let d := distance t nz
  let f := pred ct β L
  let g := pred ct β J
  have h : Within K J := ⟨by omega,by omega⟩
  have h' : Within L J := ⟨by omega,b'.le⟩
  have p : ∀ V : Field G N, powerAt J.depth β G 3 - powerAt K.depth β G 3 ≤
      ∫ U, ((g-f) (sew d off U V))^2 ∂law G N β := by
    intro V
    let v : Obs G N := ⟨fun U => f (sew d off U V),f.continuous.comp
      ((sew_cont d off).comp (continuous_id.prodMk continuous_const))⟩
    have kept : Kept K.depth (tailMask 3) v := by
      intro U W
      apply predict_layer L.depth ct β (by decide)
      intro x hx
      rw [replace_at,replace_at]
      split
      · rfl
      · have q := (L.wall x).mp hx
        have e : 3 ≤ K.depth.r x := by
          apply (K.exterior x).mpr
          have := K.span
          have : x 2 ≠ t := by assumption
          have r : (x 2).val ≠ L.b := fun h₀ => this (ZMod.val_injective N (h₀.trans val.symm))
          omega
        simp [sew,tailMask,e]
    have keep (U : Field G N) : g (sew d off U V) = g U := by
      apply predict_layer J.depth ct β (by decide)
      intro x hx
      rw [replace_at,if_neg]
      intro e
      have k := (J.wall x).mp hx
      rw [e,val] at k
      omega
    simp only [ContinuousMap.sub_apply,keep]
    exact variational ct β K J h v kept
  have lower := replace_lower ct β tr t nz (g-f) _ p
  have e : (∫ U, ((g-f) U)^2 ∂law G N β) =
      powerAt J.depth β G 3 - powerAt L.depth β G 3 := by
    simp only [sq]
    exact excess ct β h'
  rw [e] at lower
  linarith only [lower]

#print axioms variational
#print axioms far_drop
end ObliqueWilson.Time
