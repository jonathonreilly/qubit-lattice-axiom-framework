import WilsonSliceSusMirror

/-! Reflection of a three-plane test is in the opposite slab. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Columns
open Fold Wave Response
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ)
variable {B d : ℕ} (per : N = 2*B) (lo : 4 ≤ d) (hi : d+4 ≤ B)

theorem opposite_keep {f : Obs G N} (h : near f) :
    Kept (slab per lo hi).depth (tailMask 3) (theta (d:ZMod N) f) := by
  intro U V
  apply h (Time.reflect _ _)
  intro x hx
  have e : (rev (d:ZMod N) x 2).val = 2*d+1 ∨ (rev (d:ZMod N) x 2).val = 2*d ∨
      (rev (d:ZMod N) x 2).val = 2*d-1 := by
    simp only [rev,↓reduceIte]
    rcases hx with a|a|a
    · left
      rw [a,sub_neg_eq_add,← two_mul,← Nat.cast_two (R:=ZMod N),← Nat.cast_mul,
        ← Nat.cast_one (R:=ZMod N),← Nat.cast_add,ZMod.val_natCast,Nat.mod_eq_of_lt (by omega)]
    · right; left
      rw [a,sub_zero,← two_mul,← Nat.cast_two (R:=ZMod N),← Nat.cast_mul,
        ZMod.val_natCast,Nat.mod_eq_of_lt (by omega)]
    · right; right
      rw [a,← two_mul,← Nat.cast_two (R:=ZMod N),← Nat.cast_mul,
        ← Nat.cast_one (R:=ZMod N),← Nat.cast_sub (by omega : 1 ≤ 2*d),
        ZMod.val_natCast,Nat.mod_eq_of_lt (by omega)]
  let y := rev (d:ZMod N) x
  have b : (y-Pi.single 2 1 : Site N) 2 = (((y 2).val-1:ℕ):ZMod N) := by
    change (y 2).val = _ ∨ (y 2).val = _ ∨ (y 2).val = _ at e
    rw [Pi.sub_apply,Pi.single_eq_same,Nat.cast_sub (by omega : 1 ≤ (y 2).val)]
    simp
  have t : 3 ≤ (slab per lo hi).depth.r y := by
    rw [Slab.exterior]
    simp only [slab,cut,y]
    omega
  have p : 3 ≤ (slab per lo hi).depth.r (y-Pi.single 2 1) := by
    rw [Slab.exterior,b,ZMod.val_natCast,Nat.mod_eq_of_lt (by have := (y 2).val_lt; omega)]
    simp only [slab,cut,y]
    omega
  funext i
  unfold y at t p
  by_cases a : i = 2 <;> simp [Time.reflect,invert,perm,a,sew,tailMask,t,p]

include per lo hi in
theorem positive {f : Obs G N} (h : near f) :
    0 ≤ bil β f (theta (d:ZMod N) f) := by
  let L := slab per lo hi
  let g := Curvature.view ct β L f
  let μ := law G N β
  have fix : theta (d:ZMod N) g = g :=
    fixed_view β (inside per lo hi h) (opposite per _)
  have e : test μ (theta (d:ZMod N) f) g = test μ (theta (d:ZMod N) f) f :=
    project_test _ _ ct β _ _ (opposite_keep per lo hi h)
  have u : test μ g g = test μ g f :=
    project_test _ _ ct β f _ (project_kept _ _ _ _ _)
  change 0 ≤ test μ f (theta (d:ZMod N) f)
  rw [symmetry,← e,symmetry,adjoint ct (su_symm 2 (by decide)) (su_cyclic 2 (by decide)) β,
    fix,symmetry,← u]
  exact (Wave.square μ).pos _

include per lo hi in
theorem mirror {f g : Obs G N} (h : near f) (k : near g) :
    2*bil β f (theta (d:ZMod N) g) ≤
      bil β f (theta (d:ZMod N) f) + bil β g (theta (d:ZMod N) g) := by
  have a : near (f-g) := by
    intro U V e
    simp only [ContinuousMap.sub_apply,h U V e,k U V e]
  have p := positive β per lo hi a
  have t : bil β g (theta (d:ZMod N) f) = bil β f (theta (d:ZMod N) g) :=
    adjoint ct (su_symm 2 (by decide)) (su_cyclic 2 (by decide)) β _ g f
  rw [theta_sub,map_sub,sym β (f-g),sym β (f-g),map_sub,map_sub,
    sym β _ f,sym β _ g,sym β _ f,sym β _ g] at p
  linarith only [p,t]

#print axioms opposite_keep
#print axioms positive
#print axioms mirror

end ObliqueWilson.Time.Columns
