import WilsonSliceSusRowSum

/-!
A function of links based at times −1,0,1 can be reflected
against another such function. Project on the far half first.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Columns
open Fold Wave Response
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ)

def near (f : Obs G N) :=
  ∀ U V : Field G N, (∀ x : Site N, x 2 = -1 ∨ x 2 = 0 ∨ x 2 = 1 → U x = V x) → f U = f V

variable {B d : ℕ} (per : N = 2*B) (lo : 4 ≤ d) (hi : d+4 ≤ B)

def slab (per : N = 2*B) (lo : 4 ≤ d) (hi : d+4 ≤ B) :=
  cut per (a:=d) ⟨le_trans (by decide : 3 ≤ 4) lo,le_trans (Nat.le_succ _) hi⟩

theorem inside {f : Obs G N} (h : near f) :
    Kept (slab per lo hi).depth (fun k => decide (k = 0)) f := by
  let L := slab per lo hi
  intro U V
  apply h
  intro x hx
  have k : L.depth.r x = 0 := by
    change L.level _ = _
    have b : L.a = d := rfl
    have c : L.b = B+d := rfl
    have a : (x 2).val = N-1 ∨ (x 2).val = 0 ∨ (x 2).val = 1 := by
      rcases hx with e|e|e
      · left
        have z : (-1 : ZMod N) = ↑(N-1 : ℕ) := by
          rw [Nat.cast_sub (by omega : 1 ≤ N),ZMod.natCast_self]; simp
        rw [e,z,ZMod.val_natCast,Nat.mod_eq_of_lt (by omega)]
      · simp [e]
      · right; right
        rw [e,← Nat.cast_one (R:=ZMod N),ZMod.val_natCast,Nat.mod_eq_of_lt (by omega)]
    unfold Slab.level
    split_ifs <;> omega
  simp [sew,show (slab per lo hi).depth.r x = 0 from k]

variable {L : Slab N} {g : Obs G N}
  (kg : Kept L.depth (fun k => decide (k = 0)) g)
include kg

theorem held {U V : Field G N} (same : ∀ x, L.depth.r x = 3 → U x = V x) :
    Curvature.view ct β L g U = Curvature.view ct β L g V := by
  let w := fun A Y : Field G N => Fold.weight β (sew L.depth (tailMask 3) A Y)
  have pos (A Y) : 0 < w A Y := Real.exp_pos _
  let t := w U U / w V U
  have scale (Y) : w U Y = t * w V Y := by
    unfold t
    rw [div_mul_eq_mul_div,eq_div_iff (pos V U).ne']
    unfold w Fold.weight
    rw [← Real.exp_add,← Real.exp_add,← mul_add,← mul_add,additive L.depth same,
      add_comm (action G (sew L.depth (tailMask 3) V Y))]
  have center (A Y) : g (sew L.depth (tailMask 3) A Y) = g Y := by
    apply Band.same_kept L.depth kg
    intro x hx
    simp only [decide_eq_true_eq] at hx
    simp [sew,tailMask,hx]
  let p := fun A => ∫ Y, w A Y * g Y ∂base G N
  let z := fun A => ∫ Y, w A Y ∂base G N
  have zp (A) : 0 < z A :=
    marginal_pos L.depth _ (weight_cont ct β) (fun _ => Real.exp_pos _) _
  have eq (A) : Curvature.view ct β L g A = p A / z A := by
    change marginal L.depth (tailMask 3) (fun Y => Fold.weight β Y * g Y) A /
      marginal L.depth (tailMask 3) (Fold.weight β) A = _
    simp only [marginal,center,p,w,z]
  have e : p U = t * p V := by simp only [p,scale,mul_assoc,integral_const_mul]
  have r : z U = t * z V := by simp only [z,scale,integral_const_mul]
  rw [eq,eq,div_eq_div_iff (zp U).ne' (zp V).ne',e,r]
  ring

theorem fixed_view (op : L.opposed) :
    theta (L.a : ZMod N) (Curvature.view ct β L g) = Curvature.view ct β L g := by
  have inv : Band.invariant (Curvature.view ct β L g) := by
    apply Band.projected_invariant L.depth ct (su_cyclic 2 (by decide)) β _ kg
    intro i j hi hj
    simp only [tailMask,decide_eq_true_eq] at hi hj
    unfold Nat.dist
    omega
  ext U
  let V := Time.reflect (L.a : ZMod N) U
  let f := fun y : Site N =>
    let x := y - Pi.single 2 1
    if L.depth.r x = 3 then (U x 2)⁻¹ * V x 2 else 1
  have e (x : Site N) (hx : L.depth.r x = 3) : f x = 1 := by
    simp only [f,L.disjoint x hx,↓reduceIte]
  change Curvature.view ct β L g V = _
  rw [← inv f V]
  apply held β kg
  intro x hx
  funext i
  simp only [Fold.gauge,e x hx,one_mul]
  by_cases a : i = 2
  · subst i
    have r : f (x + Pi.single 2 1) = (U x 2)⁻¹ * V x 2 := by
      simp only [f,add_sub_cancel_right,hx,↓reduceIte]
    rw [r]
    group
  have r : L.depth.r (x + Pi.single i 1) = 3 := by
    apply (L.wall _).mpr
    simpa [Ne.symm a] using (L.wall x).mp hx
  simp [e _ r,V,Time.reflect,invert,perm,a,L.mirror_wall op x hx]

#print axioms inside
#print axioms fixed_view

end ObliqueWilson.Time.Columns
