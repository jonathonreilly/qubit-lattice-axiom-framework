import WilsonSliceCurvatureGap

/-!
Project an arbitrary spatial wall observable onto the opposite slab.
Its prediction is unchanged by time reflection. No invariance under
gauge transformations is needed for the observable at time zero.
-/
noncomputable section
open MeasureTheory YangMills.Wilson
namespace ObliqueWilson.Time.Curvature
open Fold Wave

variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (cy : Cyclic G) (β : ℝ)
  (L : Slab N) {g : Obs G N}

def spatialOnly (g : Obs G N) :=
  ∀ U V : Field G N, (∀ x : Site N, x 2 = 0 → ∀ i : Fin 4, i ≠ 2 → U x i = V x i) → g U = g V

omit [NeZero N] [SecondCountableTopology G.Carrier] in
theorem spatialOnly.wall (h : spatialOnly g) : Curvature.wall g :=
  fun U V e => h U V fun x hx i _ => congrFun (e x hx) i

omit [SecondCountableTopology G.Carrier] in
theorem at_zero (x : Site N) (hx : x 2 = 0) : L.depth.r x = 0 := by
  have := L.left
  change L.level _ = _
  simp only [Slab.level,hx,ZMod.val_zero]
  split_ifs <;> omega

def view (g : Obs G N) := project L.depth (tailMask 3) ct β g

theorem held (h : wall g) {U V : Field G N}
    (same : ∀ x, L.depth.r x = 3 → U x = V x) :
    view ct β L g U = view ct β L g V := by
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
    apply h
    intro x hx
    simp [sew,tailMask,at_zero L x hx]
  let p := fun A => ∫ Y, w A Y * g Y ∂base G N
  let z := fun A => ∫ Y, w A Y ∂base G N
  have zp (A) : 0 < z A :=
    marginal_pos L.depth _ (weight_cont ct β) (fun _ => Real.exp_pos _) _
  have eq (A) : view ct β L g A = p A / z A := by
    change marginal L.depth (tailMask 3) (fun Y => Fold.weight β Y * g Y) A /
      marginal L.depth (tailMask 3) (Fold.weight β) A = _
    simp only [marginal,center,p,w,z]
  have e : p U = t * p V := by simp only [p,scale,mul_assoc,integral_const_mul]
  have r : z U = t * z V := by simp only [z,scale,integral_const_mul]
  rw [eq,eq,div_eq_div_iff (zp U).ne' (zp V).ne',e,r]
  ring

include cy in
theorem view_fixed (h : wall g) (op : L.opposed) :
    theta (L.a : ZMod N) (view ct β L g) = view ct β L g := by
  have kg : Kept L.depth (fun i => decide (i = 0)) g := by
    intro U V
    apply h
    intro x hx
    simp [sew,at_zero L x hx]
  have inv : Band.invariant (view ct β L g) := by
    apply Band.projected_invariant L.depth ct cy β _ kg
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
  change view ct β L g V = _
  rw [← inv f V]
  apply held ct β L h
  intro x hx
  funext i
  simp only [Fold.gauge,e x hx,one_mul]
  by_cases hi : i = 2
  · subst i
    have r : f (x + Pi.single 2 1) = (U x 2)⁻¹ * V x 2 := by
      simp only [f,add_sub_cancel_right,hx,↓reduceIte]
    rw [r]
    group
  have r : L.depth.r (x + Pi.single i 1) = 3 := by
    apply (L.wall _).mpr
    simpa [Ne.symm hi] using (L.wall x).mp hx
  simp [e _ r,V,Time.reflect,invert,perm,hi,L.mirror_wall op x hx]

#print axioms held
#print axioms view_fixed
end ObliqueWilson.Time.Curvature
