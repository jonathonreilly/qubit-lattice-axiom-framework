import RadiusLayerCharge

/-! Control the added prediction from the distant wall for bounded tests. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace ReturnPath
open Local

variable {p : ℝ} {A B H : Region N} {d : ℕ}

theorem added (hp : 1 ≤ p) (weak : 16000*|β| * p ≤ 1)
    (D : Depth N) (ha : H.sub A) (hb : H.sub B)
    (near : ∀ i, A.has i → ¬ H.has i → D.r i ≤ 1)
    (far : ∀ i, B.has i → ¬ H.has i → d ≤ D.r i)
    (r : A.reads f) (b : ∀ U, |f U| ≤ 2) :
    Q β (B.given ct β f) - Q β (H.given ct β f) ≤ 16 * (N:ℝ)^4 / p^(d-1) := by
  let z := H.given ct β f
  let v := B.given ct β f
  have hz : H.reads z := project_kept _ _ _ _ _
  have hv : B.reads v := project_kept _ _ _ _ _
  have u := H.reads_mono _ ha hz
  have hx : A.reads (f-z) := by
    intro U V
    simp only [ContinuousMap.sub_apply,r U V,u U V]
  have zero (g : Obs G N) (k : H.reads g) : test (law G N β) (f-z) g = 0 := by
    change bil β (f-z) g = 0
    rw [Columns.sym,map_sub]
    exact sub_eq_zero.mpr (project_test _ _ ct β f _ k).symm
  have eq : test (law G N β) (f-z) v = Q β v - Q β z := by
    change bil β (f-z) v = _
    rw [Columns.sym,map_sub,Columns.sym β v z]
    exact congrArg₂ (· - ·) (show bil β v f = Q β v from (project_test _ _ ct β f _ hv).symm)
      ((show bil β z v = bil β z f from project_test _ _ ct β f _ (H.reads_mono _ hb hz)).trans
        (project_test _ _ ct β f _ hz).symm)
  have bz := Information.Junction.given_abs ct β H f b
  have m : Band.mass β (f-z) ≤ 4 := by
    have s : Band.mass β (f-z) ≤ ∫ _ : Field G N, (4:ℝ) ∂law G N β := by
      apply integral_mono ((f-z).continuous.abs.integrable_of_hasCompactSupport
        (HasCompactSupport.of_compactSpace _)) (integrable_const _)
      intro U
      exact (abs_sub (f U) (z U)).trans ((add_le_add (b U) (bz U)).trans (by norm_num))
    simpa only [integral_const,probReal_univ,one_smul] using s
  have pp : 0 < p := zero_lt_one.trans_le hp
  have wp (i) : 0 ≤ charge H D p i := by unfold charge; split <;> positivity
  have start (i) (k : ¬ H.has i) (l : A.has i) : 1 ≤ charge H D p i := by
    rw [charge,if_neg k,Nat.sub_eq_zero_of_le (near i l k),pow_zero,div_one]
  have a := pinned_cost β pp.le weak wp (slope H D hp) start hx zero v _
    (Staple.trim hv (Staple.rough v))
  rw [eq] at a
  have e : ∀ U, |v U| ≤ 2 := Information.Junction.given_abs ct β B f b
  refine a.trans ((mul_le_mul_of_nonneg_left (total_charge H D hp far e)
    (show 0 ≤ Band.mass β (f-z) from integral_nonneg fun _ => abs_nonneg _)).trans ?_)
  refine (mul_le_mul_of_nonneg_right m (by positivity)).trans ?_
  exact le_of_eq (by ring)

#print axioms added
end ReturnPath
end ObliqueWilson.Time.Staple.Radius
