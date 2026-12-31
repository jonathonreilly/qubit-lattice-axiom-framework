import WilsonPlaneHalfRatio

/-!
Both one-sided predictions coincide and have unit second moment.
The result uses opposite walls, with both endpoints retained.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Information.Junction
open Fold Wave Split Strip

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)
variable (r : Fin 4 → G.Carrier) (x : Site N) (L : Slab N)
  (hx : (both L).has x) (op : L.opposed) (s : SymmTrace G) (cy : Cyclic G)

def wallRatio : Obs G N :=
  let f := path L.depth β ct true
  ⟨fun U => f (changeLinks r x U) / f U,
    (f.continuous.comp (change_cont r x)).div f.continuous
      (fun U => (path_pos _ _ _ _ U).ne')⟩

omit [SecondCountableTopology G.Carrier] in
theorem trivial_half (up : Bool) : halfRatio ct β 1 x L up = 1 := by
  ext U
  have a : changeLinks (G:=G) 1 x U = U := by
    funext y i
    simp [changeLinks]
  exact (congrArg (fun V => piece L.depth β up V / piece L.depth β up U) a).trans
    (div_self (Real.exp_pos _).ne')

theorem trivial_wall : wallRatio ct β 1 x L = 1 := by
  ext U
  have a : changeLinks (G:=G) 1 x U = U := by
    funext y i
    simp [changeLinks]
  exact (congrArg (fun V => path L.depth β ct true V / path L.depth β ct true U) a).trans
    (div_self (path_pos _ _ _ _ _).ne')

include hx op s cy

theorem joint_ratio (u : Fin 4 → G.Carrier) :
    (both L).given ct β (halfRatio ct β r x L false * halfRatio ct β u x L true) =
      wallRatio ct β r x L * wallRatio ct β u x L := by
  ext U
  let d := L.depth
  let f := halfRatio ct β r x L false * halfRatio ct β u x L true
  have a (V : Field G N) :
      weight β V * f V =
      piece d β true (changeLinks u x V) * piece d β false (changeLinks r x V) := by
    rw [← pieces d]
    simp only [f,halfRatio,d,ContinuousMap.coe_mk,ContinuousMap.mul_apply]
    have p : 0 < piece L.depth β true V := Real.exp_pos _
    have q : 0 < piece L.depth β false V := Real.exp_pos _
    field_simp
  change (∫ V, weight β ((both L).join U V) * f ((both L).join U V) ∂base G N) /
    marginal d Split.wall (weight β) U = _
  simp_rw [a,move_wall u x L hx,move_wall r x L hx]
  rw [← paths ct β L,← factorize, path_same ct β L op s cy,path_same ct β L op s cy]
  simp only [ContinuousMap.mul_apply,wallRatio,ContinuousMap.coe_mk]
  rw [div_mul_div_comm,mul_comm (path _ _ _ _ (changeLinks r x U))]

theorem predict_half (up : Bool) :
    (both L).given ct β (halfRatio ct β r x L up) = wallRatio ct β r x L := by
  cases up
  · simpa only [trivial_half,trivial_wall,mul_one] using joint_ratio ct β r x L hx op s cy 1
  simpa only [trivial_half,trivial_wall,one_mul] using joint_ratio ct β 1 x L hx op s cy r

theorem wall_unit : energyOf β (wallRatio ct β r x L) = 1 := by
  let := probability (N:=N) G ct β
  have a := (both L).mean ct β (relative ct β r x)
  rw [mean_relative,relative_product ct β r x L,joint_ratio ct β r x L hx op s cy] at a
  exact a

#print axioms joint_ratio
#print axioms predict_half
#print axioms wall_unit
end ObliqueWilson.Time.Information.Junction
