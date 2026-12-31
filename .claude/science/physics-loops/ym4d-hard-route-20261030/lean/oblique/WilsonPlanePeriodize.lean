import WilsonPlaneBary

/-! Reindex the exact periodic sum in WilsonDefinitions. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Filter
namespace ObliqueWilson.Time.Smeared
open Fold Wave

variable (L K j : ℕ) [NeZero L]

theorem cover_bary (p : Face (siteCount L j K)) (z : Lattice) :
    bary L K (cover (siteCount L j K) p z) = fun i =>
      (((p.val.1 i).val : ℝ) + (if i = p.val.2.1 then 1/2 else 0) +
        (if i = p.val.2.2 then 1/2 else 0)) * (L:ℝ)^(-(K:ℤ)) + physicalSide L j * (z i:ℝ) := by
  have lp : 0 < L := NeZero.pos L
  funext i
  simp only [bary,cover,siteCount,physicalSide,Int.cast_add,Int.cast_natCast,Int.cast_mul,
    Nat.cast_mul,Nat.cast_ofNat,Nat.cast_pow,pow_add,zpow_neg,zpow_natCast]
  push_cast
  field_simp
  ring

def covers (f : Point → ℝ) (D : Finset Cell) :=
  ∀ v : Cell, f (bary L K v) ≠ 0 → v ∈ D

theorem unfold_smear (G : GaugeModel) (f : Point → ℝ) (D : Finset Cell) (h : covers L K f D)
    (U : Field G (siteCount L j K)) :
    smear G L j K f U =
      ∑ v ∈ D, YangMills.Wilson.energy G U (torus (siteCount L j K) v) * f (bary L K v) := by
  let N := siteCount L j K
  let g := fun v : Cell => YangMills.Wilson.energy G U (torus N v) * f (bary L K v)
  have k (v) (o : v ∉ D) : g v = 0 :=
    mul_eq_zero_of_right _ (Classical.byContradiction fun a => o (h v a))
  have u : Summable (fun c => g (liftEquiv N c)) :=
    (liftEquiv N).summable_iff.mpr (summable_of_ne_finset_zero k)
  change _ = ∑ v ∈ D, g v
  have t : (∑' v, g v) = ∑ v ∈ D, g v := tsum_eq_sum k
  rw [← t,← (liftEquiv N).tsum_eq g,u.tsum_prod,tsum_fintype,smear]
  apply sum_congr rfl
  intro p _
  rw [← tsum_mul_left]
  apply tsum_congr
  intro z
  simp only [g,liftEquiv,Equiv.coe_fn_mk,reduce,N,cover_bary]

#print axioms cover_bary
#print axioms unfold_smear
end ObliqueWilson.Time.Smeared
