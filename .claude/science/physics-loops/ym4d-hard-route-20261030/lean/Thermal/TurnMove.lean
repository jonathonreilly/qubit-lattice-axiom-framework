import Thermal.TurnPrefix

namespace GapChain.Thermal
open Wilson
noncomputable section

variable {R : Box}

variable {hv : R.Valid} {β : ℝ} {d : Fin 3} {m : ℕ}

theorem axis_shift (hm : m < spatialSides R d) {y : Slice R} (hy : treeUnit hv y)
    (x : Slice R) {k : PairFn (Slice R)} (hk : endGauge k) (g : SU2) :
    hideAll (localOrder hv) k (x,turnLine (axisSet R d m) g * y) =
      hideAll (localOrder hv) k (x,y * rotateLink (highSite hv,d) (g^m)) := by
  obtain ⟨a,ha⟩ := axis_frame hv d m g
  rw [← hide_endGauge hk (localOrder hv) x _ a]
  exact top_compare k x (frame_tree ha hy) (tree_change hy _ _) (frame_top hm ha y)

def topAmp (hv : R.Valid) (k : PairFn (Slice R)) (x y : Slice R) (d : Fin 3) (u : SU2) :=
  hideAll (localOrder hv) k (x,y * rotateLink (highSite hv,d) u)

theorem axis_mid (hb : 0 ≤ β) (t : ℕ) (hm : m < spatialSides R d)
    {y : Slice R} (hy : treeUnit hv y) (x : Slice R) (u g : SU2) :
    let f := topAmp hv (cylinder β R t) x y d
    f u ^ 2 ≤ linePrice β (axisSet R d m) g * f (u*g^m) * f (u*(g⁻¹)^m) := by
  have hh := hide_mid (s := localOrder hv)
    (fun e he => axis_visible hv hm _ (List.mem_filter.mp he).1)
    (show 0 < linePrice β (axisSet R d m) g from Real.exp_pos _)
    (cylinder_strict β R t) (turn_cylinder hb hv (axis_straight R d m) g t)
    x (y * rotateLink (highSite hv,d) u)
  rw [axis_shift hm (tree_change hy d u) x (cylinder_endGauge _ _ _),
    axis_shift hm (tree_change hy d u) x (cylinder_endGauge _ _ _)] at hh
  simpa only [topAmp,rotate_mul,mul_assoc] using hh

#print axioms axis_shift
#print axioms axis_mid
end
end GapChain.Thermal
