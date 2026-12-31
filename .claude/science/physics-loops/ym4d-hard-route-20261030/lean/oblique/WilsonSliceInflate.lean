import WilsonSliceDilation
import WilsonSliceHilbert

/-!
Control the inflated ordered products using three ordinary
unmarked squared kernel norms. Only the difference is inflated.
-/
noncomputable section
open YangMills.Wilson MeasureTheory
namespace ObliqueWilson.Time.Transfer
open Fold Wave Split

theorem scalar_cost {x y : ℝ} (b : 0 ≤ y) (z : ℝ) :
    (min x y + z*(x-min x y))*(min x y + z*(x-min x y)) ≤
    2*(x*x+z^2*((y-x)*(y-x))) := by
  rcases le_total x y with h|h
  · rw [min_eq_left h]
    linarith only [sq_nonneg x,sq_nonneg (z*(y-x))]
  · rw [min_eq_right h]
    linarith only [sq_nonneg (y-z*(x-y)),mul_self_le_mul_self b h]

variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]

theorem kernel_cost (X Y : PairKernel G N) (b : 0 ≤ Y) (z : ℝ) :
    hs (X ⊓ Y + z • (X - X ⊓ Y)) ≤ 2*(hs X+z^2*hs (Y-X)) := by
  let J := X ⊓ Y + z • (X - X ⊓ Y)
  let E := Y-X
  let ν := (base G N).prod (base G N)
  change (∫ p, J p * J p ∂ν) ≤
    2*((∫ p, X p * X p ∂ν)+z^2*(∫ p, E p * E p ∂ν))
  have i := (bil_int E E).const_mul (z^2)
  rw [← integral_const_mul,← integral_add (bil_int X X) i,← integral_const_mul]
  exact integral_mono (bil_int J J) (((bil_int X X).add i).const_mul 2)
    (fun p => scalar_cost (b p) z)

variable (ct : Continuous G.normalizedRealTrace) (s : SymmTrace G) (cy : Cyclic G)
  (β : ℝ) (I : Slab N) (ρ : ℝ) (j k : ℕ) (z : ℝ)

def inflate := shared ct β I ρ j k + z • excess ct β I ρ j k

theorem inflate_left : readsLeft I.b (inflate ct β I ρ j k z) := by
  intro U V W
  simp only [inflate,excess,shared,ContinuousMap.add_apply,ContinuousMap.sub_apply,
    ContinuousMap.smul_apply,ContinuousMap.inf_apply,block_left ct β I ρ k U V W,
    block_left ct β I ρ (k-2*j) U V W]

theorem as_operator : weighted ct β I ρ j k z = operate I.b (inflate ct β I ρ j k z) := by
  apply LinearMap.ext
  intro f
  rw [inflate,operate_add,operate_smul]
  rfl

theorem product_mass (n : ℕ) (f : Obs G N) :
    mass β ((weighted ct β I ρ j k z ^ n) f) ≤
      hs (inflate ct β I ρ j k z)^n * mass β f := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ',Module.End.mul_apply,pow_succ',mul_assoc,as_operator] at *
    exact (op_bound _ _ _ β (inflate_left ct β I ρ j k z)).trans
      (mul_le_mul_of_nonneg_left ih (hs_nn _))

def price (c j m : ℕ) :=
  2 * (hs (blockK ct β I ρ (c+j)) +
    (hs (blockK ct β I ρ (c-2^m*j)) + hs (blockK ct β I ρ (c+2^m*j))))

variable {ρ j}
include s cy

theorem budget (hρ : 0 < ρ) (p : 0 < j) (c m : ℕ)
    (l : 2^m*j < c) (h : space I (c+2^m*j)) :
    hs (inflate ct β I ρ j (c+j) (2^m)) ≤ price ct β I ρ c j m := by
  have a := kernel_cost (blockK ct β I ρ (c+j)) _ (block_pos ct β I hρ (c+j-2*j)) (2^m)
  refine a.trans ?_
  rw [show c+j-2*j = c-j by omega]
  exact mul_le_mul_of_nonneg_left
    (add_le_add le_rfl (dilate ct s cy β I ρ c p m l h)) (by norm_num)

#print axioms kernel_cost
#print axioms product_mass
#print axioms budget
end ObliqueWilson.Time.Transfer
