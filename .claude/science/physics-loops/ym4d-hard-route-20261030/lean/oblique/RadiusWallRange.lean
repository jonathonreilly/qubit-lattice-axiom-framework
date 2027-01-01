import RadiusWallNear

/-! Intersect the three-slice and upper-half supports before averaging over site gauges. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Surface
open Overlap.Two Ward LinkMirror

def twoLayers (f : Obs G N) :=
  ∀ U V : Field G N, (∀ x : Site N, x 2 = 0 ∨ x 2 = 1 → U x = V x) → f U = f V

variable {B : ℕ} (per : N = 2*B) (size : 4 ≤ B)

theorem current_near : Columns.near (current β N) := by
  intro U V h
  have e (j : Fin 3) (i : Fin 4) (a : i ≠ 2) : contact β j i N U = contact β j i N V := by
    have m := corrected_near (N:=N) β i j a
    have r : corrected β j i N (Ward.mirror i U) = corrected β j i N (Ward.mirror i V) :=
      m _ _ fun x hx => mirror_time i a x (fun y k => h y (by rwa [k]))
    simp only [contact,ContinuousMap.add_apply,ContinuousMap.coe_mk,r,m U V h]
  simp only [decomposition,ContinuousMap.add_apply,ContinuousMap.smul_apply,
    ContinuousMap.sum_apply,Shear.odd.1 U V h,e _ 1 (by decide),e _ 3 (by decide)]

include per
theorem current_upper : Wall.reads B (current β N) := by
  intro U V eq
  have h (j : Fin 3) (i : Fin 4) (a : i ≠ 2) : both β j i N U = both β j i N V := by
    have w : Wall.reads B (ray β j i N) := upper_reads β per j i a
    have r : ray β j i N (Ward.mirror i U) = ray β j i N (Ward.mirror i V) := by
      apply w
      intro x k hx
      rcases hx with hx|⟨hx,hk⟩
      · exact congrFun (mirror_time i a x (fun y e => funext fun l =>
          eq y l (Or.inl (by rwa [e])))) k
      have v : swap i (swap i k) = k := swap_swap i k
      simp only [Ward.mirror,field,Time.reflect,invert,perm,v]
      split <;> rw [eq _ k (Or.inr ⟨by simp [Columns.site,Time.rev,a,hx],hk⟩)]
    rw [both_value,both_value,w U V eq,r]
  simp only [current,ContinuousMap.sum_apply,ContinuousMap.add_apply,
    h _ 1 (by decide),h _ 3 (by decide)]

include size
theorem support : twoLayers (H β N) := by
  intro U V eq
  have e (X Y : Field G N) (a : ∀ x : Site N, x 2 = 0 ∨ x 2 = 1 → X x = Y x) :
      current β N X = current β N Y := by
    let W := mix (Wall.upper B) Y X
    have p : current β N W = current β N Y :=
      current_upper β per _ _ (by intro x i h; simp [W,mix,h])
    refine Eq.trans ?_ p
    apply current_near
    intro x h
    rcases h with h|h
    · have g : (x 2).val = N-1 := by
        rw [h,show (-1:ZMod N) = ↑(N-1:ℕ) by
          rw [Nat.cast_sub (by omega : 1 ≤ N),ZMod.natCast_self]; simp,
          ZMod.val_natCast_of_lt (by omega)]
      funext i
      have u : ¬Wall.upper B x i := by unfold Wall.upper; omega
      simp [W,mix,u]
    funext i
    simp [W,mix,a x h]
  apply integral_congr_ae
  filter_upwards with Z
  apply e
  intro x t
  funext i
  simp only [sampleGauge,Line.changed,Fold.gauge,eq x t]

#print axioms current_near
#print axioms current_upper
#print axioms support
end Surface
end ObliqueWilson.Time.Staple.Radius
