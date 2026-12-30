import WilsonScreenWeak
import WilsonGaugeProduct

/-!
A long enough list in a gapless matched theory must contain many
layers where even the entire prediction loss is too small. The
measurement is the sum of log((t+1)/t) over such layers.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Response.Screen
open Overlap.Two Fold Wave

variable {N : ℕ} [NeZero N] (β : ℝ)
attribute [local instance] countable prob
open StressCharge Filter Wave.Band Wave.Band.Transverse

def weakLength (c : Cutoff) (j m : ℕ) :=
  lengthAt c.beta (Fold.box (periodN c)) (shell c j) (shell c (j+m))

theorem scale10 (c : Cutoff) (j k : ℕ) :
    (shell c (j+k) : ℝ)^10 = (shell c j : ℝ)^10 * 1024^k := by
  have e : shell c (j+k) = shell c j * 2^k := by
    rw [shell,shell,index,index,show j+k+7 = j+7+k by omega,pow_add,mul_assoc]
  rw [e,Nat.cast_mul,Nat.cast_pow,Nat.cast_ofNat,mul_pow,← pow_mul,Nat.mul_comm k,pow_mul]
  norm_num

theorem prefix_bound (c : Cutoff) (j : ℕ) {k m : ℕ} (hk : k ≤ m) :
    1024^k * power c G (j+k) ≤ Real.exp (10*weakLength c j m) * power c G j := by
  have hr : 0 < shell c j := lt_trans (by decide : 0 < 2)
    ((start c).trans_le ((growing c).monotone (Nat.zero_le j)))
  have a := iterate c.beta (Fold.box (periodN c)) hr
    ((growing c).monotone (Nat.le_add_right j k))
  rw [sized,sized,scale10,mul_assoc,mul_left_comm (Real.exp _)] at a
  have b : 0 < (shell c j:ℝ)^10 := by positivity
  apply (le_of_mul_le_mul_left a b).trans
  apply mul_le_mul_of_nonneg_right _ (Band.power_nn c G j)
  apply Real.exp_le_exp.mpr
  apply mul_le_mul_of_nonneg_left _ (by norm_num)
  unfold weakLength lengthAt
  refine sum_le_sum_of_subset_of_nonneg ?_ (fun t _ _ => missed_nn _ _ t)
  exact Ico_subset_Ico le_rfl ((growing c).monotone (Nat.add_le_add_left hk j))

variable {A : Axis} {n : ℕ} (P : Rotation A n) (hd : 6 ≤ n)
  {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
  (curl : ∀ t, 0 < t → A.signal t = (p.u t).H)
  {ι : Type*} (u : ι → Cutoff) (l : Filter ι)
  (w : ι → ℝ) (space : ∀ k, ∀ᶠ i in l, room (u i) k) (matchAxis : matched p G u l w)

include P hd curl space matchAxis in
theorem required (low : ¬Gap A) (j : ℕ) :
    ∀ᶠ m : ℕ in atTop, ∀ᶠ i in l,
      4^m * floorW P < Real.exp (10*weakLength (u i) j m) *
        (Transverse.factor (j+8) * (w i ^ 2 * power (u i) G j)) := by
  filter_upwards [peaks P hd p curl ct u l w space matchAxis low j] with m hit
  obtain ⟨k,hk,b⟩ := hit
  filter_upwards [b] with i h
  have a := mul_le_mul_of_nonneg_left
    (mul_le_mul_of_nonneg_left (prefix_bound (u i) j hk.le) (sq_nonneg (w i)))
    (Transverse.factor_pos (j+8)).le
  rw [mul_left_comm ((1024:ℝ)^k)] at h
  exact (h.trans_le a).trans_eq (by ring)

#print axioms scale10
#print axioms prefix_bound
#print axioms required
end ObliqueWilson.Response.Screen
