import WilsonTiltSquare

/-!
Optimize the invariant multiplier. The coefficient of the squared
source in the resulting dissipation bound lies between zero and one.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Wave
open Fold
variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (d : Depth N) (ct : Continuous G.normalizedRealTrace) (β : ℝ)
  (K : ℕ → Bool) (b : ℕ)

theorem denom_pos (m : ℕ) (U : Field G N) : 0 < 4 + width d ct β K b m U :=
  add_pos_of_pos_of_nonneg (by norm_num) (width_nonneg d ct β K b m U)

def damp (m : ℕ) : Obs G N :=
  ⟨fun U => 2 / (4 + width d ct β K b m U),
   continuous_const.div (continuous_const.add (width d ct β K b m).continuous)
     (fun U => (denom_pos d ct β K b m U).ne')⟩

variable {K b} (h : Grid K b) (symm : SymmTrace G)
include h symm

theorem damp_stable (m : ℕ) : Stable d K b (damp d ct β K b m) := by
  have k := width_stable d ct β h symm m
  constructor
  · intro U V
    simp only [damp,ContinuousMap.coe_mk,k.kept U V]
  intro i U
  simp only [damp,ContinuousMap.coe_mk,k.fix]

variable [IsProbabilityMeasure (law G N β)] {f : Obs G N} (hf : Kept d (walls b 0) f)
include hf

theorem damped_square (m : ℕ) :
    let μ := law G N β
    let F := flow d ct β K b f m
    let a := damp d ct β K b m
    test μ (a*F) (a*F) ≤ 2 * test μ (a*f) f := by
  let μ := law G N β
  let a := damp d ct β K b m
  have e : a * ((4:ℝ) • f + width d ct β K b m * f) = (2:ℝ) • f := by
    ext U
    have p := denom_pos d ct β K b m U
    simp only [a,damp,ContinuousMap.mul_apply,ContinuousMap.smul_apply,ContinuousMap.add_apply,
      ContinuousMap.coe_mk,smul_eq_mul]
    field_simp
  refine (tilted_bound d ct β h hf symm (damp_stable d ct β h symm m) m).trans ?_
  rw [mul_assoc,← slide,e,map_smul,smul_eq_mul]

theorem dissipation (odd : ∀ U, f (turn U) = -f U) (n : ℕ)
    (y : Obs G N) (hy : Kept d (walls b 1) y) (near : inside d ((2*n+1)*b) y) :
    2 * test (law G N β) (damp d ct β K b (n+1) * f) f ≤
      test (law G N β) (f-y) (f-y) := by
  let μ := law G N β
  let a := damp d ct β K b (n+1)
  let F := flow d ct β K b f (n+1)
  have ka := damp_stable d ct β h symm (n+1)
  have e : test μ (a*F) (f-y) = 2 * test μ (a*f) f := by
    rw [map_sub,symmetry μ _ f,symmetry μ _ y,slide,slide μ a y,
      tilted_pair d ct β h hf ka,tilted_odd d ct β h hf ka symm odd n y hy near,sub_zero]
  have q : 0 ≤ test μ (a*F - (f-y)) (a*F - (f-y)) := (square μ).pos _
  rw [map_sub,symmetry μ (_ - _) (a*F),symmetry μ (_ - _) (f-y),map_sub,
    map_sub (test μ (f-y)),symmetry μ (f-y) (a*F),e] at q
  have l := damped_square d ct β h symm hf (n+1)
  dsimp only at l
  linarith only [q,l]

#print axioms damped_square
#print axioms dissipation
end ObliqueWilson.Wave
