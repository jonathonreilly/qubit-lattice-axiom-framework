import ArmInnovation

/-! A bound on the even autocorrelation by the increase in
predicted second moment for six corrected link scores. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

variable {B d : ℕ} (per : N = 2*B) (lo : 4 ≤ d) (hi : d+4 ≤ B)
  (L : Slab N) (l : L.a = 5) (op : L.opposed) (s : ℕ)

include per lo hi l op

theorem misses_origin : ¬remote L d (Time.point 5) := by
  rw [remote,at_both]
  unfold Slab.opposed at op
  simp only [Pi.add_apply,Time.point,Pi.single_eq_same,← Nat.cast_add,
    ZMod.val_natCast_of_lt (by omega : d+5 < N)]
  omega

theorem variance_bound (bp : 0 ≤ β) {K : ℝ}
    (bound : ∀ (j : Fin 3) (i : Fin 4), i = 1 ∨ i = 3 →
      gain β L d s (atPatch β j i N) ≤ K) :
    Columns.time β (wallScore β s N) d ≤ 9 * K := by
  let x : Site N := Time.point 5 + Time.point d
  let D := Information.both L
  let W := wallScore β s N
  let Y := D.given ct β (tr x W)
  let h := tr (-x) Y
  have p := spatial_all β s (N:=N) (by omega)
  have a : Q β Y = Columns.time β W d := by
    unfold Y x
    rw [tr_add,← gram_plane β p]
    exact gram_eq β per lo hi (plane_near p) L l op
  have e : tr (Time.point 5) h = tr (-(Time.point d)) Y := by
    rw [show h = tr (-x) Y from rfl,← tr_add]
    rw [show Time.point 5 + -x = -(Time.point d) by unfold x; abel]
  have r : D.reads Y := project_kept _ _ _ _ _
  have b : sees L d (tr (Time.point 5) h) := by
    rw [e]
    exact pull_wall L d r
  have u : Q β h = Q β Y := Columns.invariant β (-x) Y Y
  have m : bil β h W = Q β Y := by
    rw [← Columns.invariant β x h,show h = tr (-x) Y from rfl,← tr_add,
      add_neg_cancel,tr_zero]
    exact pair_project ct β D Y r (tr x W)
  have c := against_score β L d s (misses_origin per lo hi L l op) bp (by omega) b bound
  change bil β h W ^ 2 ≤ _ at c
  rw [m,u] at c
  change Columns.time β W d ≤ _
  rw [← a]
  rcases (nonneg β Y).eq_or_lt with n|n
  · have t := bound 0 1 (Or.inl rfl)
    rw [gain_eq] at t
    exact n.symm.trans_le (mul_nonneg (by norm_num) ((nonneg β _).trans t))
  apply le_of_mul_le_mul_left _ n
  linarith only [c]

omit per lo hi l op in
theorem two_sides (f : Obs G N) :
    gain β L d s f + Q β ((Patch.patch N s).given ct β f) ≤ Q β f := by
  let J := joint L d s
  have a : Q β (f - J.given ct β f) = Q β f - Q β (J.given ct β f) :=
    Time.loss ct β J.d J.k f
  rw [gain,sub_add_cancel]
  exact sub_nonneg.mp (a ▸ nonneg β (f - J.given ct β f))

#print axioms misses_origin
#print axioms variance_bound
#print axioms two_sides
end Arm
end ObliqueWilson.Time.Shear.Ward
