import WilsonPlaneIsometry

/-! Uniform pointwise control for the path ratio and its projection. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Information.Junction
open Fold Wave Split Strip

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)

theorem le_given (R : Region N) (f : Obs G N) {B : ℝ} (h : ∀ U, f U ≤ B) (U : Field G N) :
    R.given ct β f U ≤ B := by
  let w : Obs G N := ⟨weight β,weight_cont ct β⟩
  let a := fun V => w (R.join U V)
  let b := fun V => f (R.join U V)
  have c : Continuous (R.join (G:=G) U) :=
    (sew_cont R.d R.k).comp (continuous_const.prodMk continuous_id)
  have i := integrable (base G N) (w.continuous.comp c)
  have j := integrable (base G N) ((w.continuous.comp c).mul (f.continuous.comp c))
  have e : (∫ V, a V * b V ∂base G N) ≤ ∫ V, B * a V ∂base G N := by
    refine integral_mono j (i.const_mul _) (fun V => ?_)
    change a V * b V ≤ B * a V
    rw [mul_comm]
    exact mul_le_mul_of_nonneg_right (h _) (Real.exp_pos _).le
  rw [integral_const_mul] at e
  exact (div_le_iff₀ (R.pos ct β U)).mpr e

theorem given_abs (R : Region N) (f : Obs G N) {B : ℝ} (h : ∀ U, |f U| ≤ B) (U : Field G N) :
    |R.given ct β f U| ≤ B := by
  refine abs_le.mpr ⟨?_,le_given ct β R f (fun V => (abs_le.mp (h V)).2) U⟩
  have a := le_given ct β R (-f) (B:=B)
    (fun V => neg_le.mp (abs_le.mp (h V)).1) U
  rw [map_neg,ContinuousMap.neg_apply] at a
  exact neg_le.mp a

def cost (β : ℝ) := 1 + cap β

theorem cost_ge : 1 ≤ cost β := le_add_of_nonneg_right (Real.exp_pos _).le

theorem bound_wall (L : Slab N) (r : Fin 4 → G.Carrier) (x : Site N)
    (hx : (both L).has x) (op : L.opposed) (s : SymmTrace G) (cy : Cyclic G)
    (tr : ∀ a, |G.normalizedRealTrace a| ≤ 1) (U : Field G N) :
    |wallRatio ct β r x L U| ≤ cost β := by
  have h : ∀ V, relative ct β r x V ≤ cost β := fun V => by
    unfold cost
    linarith only [(abs_le.mp (relative_bound ct β r x tr V)).1]
  have e := le_given ct β (both L) (relative ct β r x) h U
  rw [relative_product ct β r x L,joint_ratio ct β r x L hx op s cy,ContinuousMap.mul_apply,
    ← sq,← sq_abs] at e
  exact le_of_sq_le_sq (e.trans (le_self_pow₀ (cost_ge β) (by decide : (2:ℕ) ≠ 0)))
    (zero_le_one.trans (cost_ge β))

#print axioms given_abs
#print axioms bound_wall
end ObliqueWilson.Time.Information.Junction
