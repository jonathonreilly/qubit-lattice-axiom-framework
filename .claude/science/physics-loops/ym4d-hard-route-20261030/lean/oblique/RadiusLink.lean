import RadiusGenerate

/-! Cost of translating a field. A gauge invariant test
on one spatial plane has the same cost for conjugate
translations at each of its sites. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Spatial
open Response.Screen
open Sweep

namespace Links
open Overlap.Two
variable {a j : ℕ} {v : Obs G N}

def left (R : Field G N) (v : Obs G N) : Obs G N :=
  ⟨fun U => v (R * U),v.continuous.comp (continuous_const.mul continuous_id)⟩

def changeOne (x : Site N) (k : Fin 4) (g : G.Carrier) : Field G N :=
  fun y l => if y=x ∧ l=k then g else 1

def cost (v : Obs G N) (R : Field G N) := Q β (v - left R v)

omit [NeZero N] in
theorem one_prod (x : Site N) (k : Fin 4) (s t : G.Carrier) :
    changeOne x k (s*t) = changeOne x k s * changeOne x k t := by
  funext y l
  simp only [changeOne,Pi.mul_apply]
  by_cases b : y=x ∧ l=k <;> simp [b]

theorem gauge_int (h : Site N → G.Carrier) (g : Field G N → ℝ) :
    (∫ U, g (Fold.gauge h U) ∂law G N β) = ∫ U, g U ∂law G N β := by
  have eq : Fold.vary 1 h = Fold.gauge h := by
    funext U
    simp [Fold.vary]
  rw [law_int ct,law_int ct,← Fold.vary_int (1 : Field G N) h (fun U => weight β U * g U),eq]
  simp only [weight,action,Fold.gauge_face (su_cyclic 2 (by decide))]

theorem conjugate (m : neutral j v) {x : Site N} (e : (x 2).val = j)
    (k : Fin 4) (s g : G.Carrier) :
    cost β v (changeOne x k (g⁻¹*s*g)) = cost β v (changeOne x k s) := by
  let h := fun y : Site N => if y=x then (g : G.Carrier) else 1
  have z : ∀ y, (y 2).val ≠ j → (y 2).val ≠ j+1 → h y = 1 :=
    fun y u _ => if_neg (by rintro rfl; exact u e)
  let R := changeOne x k s
  let S := changeOne x k (g⁻¹*s*g)
  have t (U : Field G N) : R * Fold.gauge h U = Fold.gauge h (S * U) := by
    funext y l
    simp only [Fold.gauge,Pi.mul_apply,R,S,changeOne]
    by_cases b : y=x ∧ l=k
    · simp [b,show h x = g from if_pos rfl]
      group
    simp [b]
  let w := v-left R v
  have b (U : Field G N) : w (Fold.gauge h U) = (v-left S v) U := by
    simp only [w,left,ContinuousMap.sub_apply,ContinuousMap.coe_mk,t,m h z]
  have r := gauge_int β h (fun U => w U * w U)
  simp only [b] at r
  exact r

#print axioms one_prod
#print axioms gauge_int
#print axioms conjugate
end Links
end Spatial
end ObliqueWilson.Time.Staple.Radius
