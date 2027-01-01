import RadiusConsecutiveParity

/-! Two-sided ordinary variance bounds for arbitrary coefficients on every time, even and odd. The two parities may have opposite signs. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Noise
open Columns

variable {B : ℕ} (per : N = 2*B) (hn : 8 ≤ N) (bp : 0 ≤ β) (a d : ℕ → ℝ)

def complete (N B : ℕ) (a d : ℕ → ℝ) := max 1 β • twin N B a d

omit [NeZero N] in
theorem complete_eq :
    complete β N B a d = slide 2 4 (row β N B a) + slide 2 3 (row β N B d) := by
  rw [complete,twin,center,← slide_add,show (-1:ZMod N) + 4 = 3 by ring,
    ← move_train,← move_train,smul_add,row,row,map_smul,map_smul]

theorem complete_zero : (∫ U, complete β N B a d U ∂law G N β) = 0 := by
  let A := slide 2 4 (row β N B a)
  let D := slide 2 3 (row β N B d)
  have u : (∫ U, A U ∂law G N β) = 0 :=
    (translate_int (Pi.single 2 4) ct β (row β N B a)).trans (centered β B a)
  have v : (∫ U, D U ∂law G N β) = 0 :=
    (translate_int (Pi.single 2 3) ct β (row β N B d)).trans (centered β B d)
  rw [complete_eq]
  change (∫ U, A U + D U ∂law G N β) = 0
  rw [integral_add (A.continuous.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _))
    (D.continuous.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)),u,v,add_zero]

include per hn bp

theorem parity_floor :
    floorCost * (∑ i ∈ range B, a i^2) ≤ Q β (complete β N B a d) := by
  rw [complete,scaleQ,group_twin per]
  exact packed_floor β hn per bp _ _ _

theorem full_floor :
    floorCost/2 * ((∑ i ∈ range B, a i^2) + ∑ i ∈ range B, d i^2) ≤
      Q β (complete β N B a d) := by
  have e := parity_floor β per hn bp d (behindIndex B a)
  have k : slide 2 1 (complete β N B a d) = complete β N B d (behindIndex B a) := by
    rw [complete,map_smul,turn_twin per,complete]
  rw [← k,show Q β (slide 2 1 (complete β N B a d)) = Q β (complete β N B a d) from
    invariant β _ _ _] at e
  linarith only [e,parity_floor β per hn bp a d]

theorem full_ceiling :
    Q β (complete β N B a d) ≤
      265420800 * ((∑ i ∈ range B, a i^2) + ∑ i ∈ range B, d i^2) := by
  let A := slide 2 4 (row β N B a)
  let D := slide 2 3 (row β N B d)
  have u : Q β A = Q β (row β N B a) := invariant β _ _ _
  have v : Q β D = Q β (row β N B d) := invariant β _ _ _
  have e : Q β (A+D) = Q β A + Q β D + 2 * bil β A D := by
    rw [Q,map_add,Columns.sym,Columns.sym β (A+D) D,map_add,map_add,Columns.sym β D A,Q,Q]
    ring
  rw [complete_eq,e]
  linarith only [u,v,Columns.two β A D,(variance_bounds β per hn bp a).2,
    (variance_bounds β per hn bp d).2]

#print axioms complete_eq
#print axioms complete_zero
#print axioms parity_floor
#print axioms full_floor
#print axioms full_ceiling
end Noise
end ObliqueWilson.Time.Staple.Radius
