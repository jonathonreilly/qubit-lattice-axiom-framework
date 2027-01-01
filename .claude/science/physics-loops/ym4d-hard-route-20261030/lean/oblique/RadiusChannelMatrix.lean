import RadiusChannelRegular

/-! Represent arbitrary signed combinations on one finite common cut. This gives both positivity and a two-clock Cauchy inequality for the normalized sums. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Channel
open Shear.Smear Shear.Probe Shear.Probe.LocalTime Filter Topology
variable (L : Mesh)

open Columns
variable {ι : Type*} [Fintype ι] (c : ι → ℝ)

def mixed (n : ℕ) (x y : ι → ℕ) :=
  ∑ i, ∑ j, (c i * c j) * value L n (x i + y j)

variable {n : ℕ} {x y : ι → ℕ}

theorem mixed_form (X Y : ι → Obs G (side L n))
    (e : ∀ i j, bil (L.β n) (X i) (Y j) = Averages.raw L n (x i + y j)) :
    mixed L c n x y = (unit L n)⁻¹ *
      bil (L.β n) (∑ i, c i • X i) (∑ j, c j • Y j) := by
  rw [bil_sum]
  simp only [mixed,map_sum,mul_sum]
  refine sum_congr rfl fun i _ => sum_congr rfl fun j _ => ?_
  rw [Columns.sym,map_smul,Columns.sym,map_smul,smul_eq_mul,smul_eq_mul,e,value]
  ring

def fits (n : ℕ) (x : ι → ℕ) :=
  ∀ i, 4 ≤ x i ∧ x i+4 ≤ L.B n+1

theorem finite_form (s : 8 ≤ base L n) (b : base L n ≤ L.B n+1)
    (hx : fits L n x) (hy : fits L n y) :
    0 ≤ mixed L c n x x ∧ mixed L c n x y ^ 2 ≤ mixed L c n x x * mixed L c n y y := by
  let d := L.B n+1-4
  have lo : 4 ≤ d := by unfold d; omega
  have hi : d+4 ≤ L.B n+1 := by unfold d; omega
  let p := predictAt (N:=side L n) (L.β n) rfl lo hi (clover (side L n))
  have k (z w : ι → ℕ) (a : fits L n z) (r : fits L n w) :
      mixed L c n z w = (unit L n)⁻¹ *
        bil (L.β n) (∑ i, c i • p (z i)) (∑ j, c j • p (w j)) := by
    apply mixed_form L c (fun i => p (z i)) (fun j => p (w j))
    intro i j
    exact Shear.gram _ rfl lo hi Shear.odd (a i).1 (Nat.le_sub_of_add_le (a i).2)
      (r j).1 (Nat.le_sub_of_add_le (r j).2)
  rw [k x x hx hx,k x y hx hy,k y y hy hy,mul_pow,
    mul_mul_mul_comm (unit L n)⁻¹ (bil _ _ _),← sq]
  exact ⟨mul_nonneg (scale_nn L s b) (nonneg _ _),
    mul_le_mul_of_nonneg_left (Orbit.cs _ _ _) (sq_nonneg _)⟩

#print axioms mixed_form
#print axioms finite_form
end Channel
end ObliqueWilson.Time.Staple.Radius
