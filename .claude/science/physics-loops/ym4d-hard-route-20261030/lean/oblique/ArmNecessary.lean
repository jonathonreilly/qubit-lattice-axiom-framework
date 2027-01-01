import ArmExtent

/-! A necessary condition on every upper witness for the final
positive term. Under short-table matching with a live first value,
the condition holds eventually, for each fixed list length. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

open Smear Probe Probe.LocalTime StressCharge Filter
open Probe.LocalTime.Recovery
variable (L : Mesh)

variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
  (g : Tables p L (Circle.localBlock L)) (ok : Probe.LocalTime.Aligned L)
  (live : 0 < (p.u 1).V)

include g ok live

theorem fourth :
    ∀ᶠ n in atTop, 0 < readings L n 0 ∧ 256 * readings L n 2 ≤ readings L n 0 := by
  have k := sixth p one_pos (show 1 ≤ R 2 by norm_num [R])
  have t : (p.u (R 2)).V < (p.u 1).V / 256 := by
    have a : R 2 ^ 6 = 4096 := by norm_num [R]
    rw [a,one_pow,one_mul] at k
    linarith only [k,live]
  have y := (Recovery.normalize (still p) origin L _ (point_grids p L _ g)
    (by rwa [point_value p one_pos])).1
  have h := Recovery.dyadic p L _ g ok (Circle.reversal L) live 2
  filter_upwards [y,h.eventually (gt_mem_nhds t)] with n a b
  have z : readings L n 0 = lag L (Circle.localBlock L) n 1 := by simp [readings]
  rw [z]
  refine ⟨a,?_⟩
  unfold Recovery.scale at b
  rw [div_mul_eq_mul_div,div_lt_div_iff₀ a (by norm_num)] at b
  apply le_of_mul_le_mul_left _ live
  unfold readings
  linarith only [b]

theorem necessary {m : ℕ} (hm : 1 ≤ m) :
    ∀ᶠ n in atTop, 0 < readings L n 0 ∧
    ∀ a b, Enclosure L (m+1) n a b →
      upperSum (m+1) a b ≤ (m+1:ℕ) * (1:ℝ) * a 0 →
      ∀ A : Slab (side L n), A.a = 5 → A.opposed →
      ∀ v : Site (side L n) → Obs G (side L n),
        Centered (L.β n) (Information.both A) v →
        Q (L.β n) (placedStress L n m - ∑ x, v x) = b m →
        ∀ r, 4 ≤ r → r ≤ step L n →
          readings L n 0 ≤ 64 * Q (L.β n)
            (onCut (Information.both A) (shiftCut L n m r) v) := by
  filter_upwards [fourth L p g ok live,room_all L (m+1)] with n k h
  refine ⟨k.1,?_⟩
  intro a b e w A l o v c t r lo hi
  have u := final_entry L hm (n:=n) h k.2 e w
  exact extent L (m:=m) (n:=n) h A l o v c (t.trans_le u) lo hi

#print axioms fourth
#print axioms necessary
end Arm
end ObliqueWilson.Time.Shear.Ward
