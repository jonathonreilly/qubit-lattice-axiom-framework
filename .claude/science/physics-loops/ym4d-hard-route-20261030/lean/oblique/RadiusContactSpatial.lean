import RadiusPinField
import ArmSmallBeta
import WilsonShearRefinement

/-! A strong coupling estimate with arbitrary spatial displacement and no volume factor, directly on the raw clover. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Contact
open Columns Smear

open Ward.Arm.Mixing ObliqueWilson.Local

theorem displaced (small : |β| ≤ 1/64000) {t : ℕ} (ok : 2*t ≤ N)
    {z : Site N} (hz : z 2 = 0) :
    |bil β (clover N) (slide 2 (t:ZMod N) (tr z (clover N)))| ≤ 64000 / 2^t := by
  let f := slide 2 (t:ZMod N) (tr z (clover N))
  have oddZ : tr z (clover N) ∈ oddSlab := Shear.tangent Shear.odd hz
  let w := Local.price (temporal N) (Time.point t)
  have l : (∫ U, |f U| ∂law G N β) ≤ 2 := by
    have h := integral_mono
      (f.continuous.abs.integrable_of_hasCompactSupport (μ:=law G N β)
        (HasCompactSupport.of_compactSpace _))
      (integrable_const (2:ℝ)) (fun U => show |f U| ≤ 2 from
        Shear.bounded (Fold.move z (Fold.move (Time.point t) U)))
    simpa only [integral_const,probReal_univ,one_smul] using h
  have a (g : Obs G N) (o : Osc g Local.source) : bil β f g ≤ 64000 / 2^t := by
    have h := Ward.Arm.Mixing.compare β small w (price_pos _ _) (price_near _ _) f
      (Ward.Arm.Mixing.keep oddZ t) (Ward.Arm.Mixing.centered β oddZ _) g _ o
    have p : Local.cost w Local.source ≤ 32000 / 2^t := by
      simpa only [length ok] using first_cost (temporal N) (Time.point t)
    exact h.trans ((mul_le_mul p l (integral_nonneg fun _ => abs_nonneg _)
      (by positivity)).trans_eq (by ring))
  have b := a _ Ward.Arm.Mixing.start
  have c := a (-clover N) (by
    refine ⟨Ward.Arm.Mixing.start.pos,?_⟩
    intro i U V e
    simp only [ContinuousMap.neg_apply,neg_sub_neg,abs_sub_comm (clover N V)]
    exact Ward.Arm.Mixing.start.change _ _ _ e)
  rw [map_neg] at c
  rw [Columns.sym,abs_le]
  exact ⟨neg_le.mp c,b⟩

theorem between (small : |β| ≤ 1/64000) {t : ℕ} (ok : 2*t ≤ N)
    {x y : Site N} (a : x 2 = 0) (b : y 2 = 0) :
    |bil β (tr x (clover N)) (slide 2 (t:ZMod N) (tr y (clover N)))| ≤ 64000 / 2^t := by
  have w := displaced β small ok (z:=y-x) (by simp [a,b])
  have k := invariant β x (clover N) (slide 2 (t:ZMod N) (tr (y-x) (clover N)))
  simp only [Columns.slide,← Columns.tr_add,show x + (Pi.single 2 (t:ZMod N) + (y-x)) =
    Pi.single 2 (t:ZMod N) + y by abel] at k w ⊢
  rwa [k]

#print axioms displaced
#print axioms between
end Contact
end ObliqueWilson.Time.Staple.Radius
