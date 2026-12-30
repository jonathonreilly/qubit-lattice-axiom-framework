import WilsonScreenBessel

/-!
Six moves in the three quaternion directions. Transport an arbitrary
local density while leaving an exterior multiplier fixed.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Response.Screen
open Overlap.Two Fold Wave

variable {N : ℕ} [NeZero N] (β : ℝ)
attribute [local instance] countable prob
variable (p : Face N)

abbrev Move := Fin 3 × Bool

theorem six : #(univ : Finset Move) = 6 := by decide

def rot (i : Move) := Response.turn (choose β) p i.1.castSucc i.2 i.2

def reverse (i : Move) : Move := (i.1,!i.2)

omit [NeZero N] in
@[simp] theorem unrot (i : Move) (U : Field G N) :
    rot β p (reverse i) (rot β p i U) = U :=
  cancel _ _ _ _ _ U

omit [NeZero N] in
theorem rot_cont (i : Move) : Continuous (rot β p i) := turn_cont _ _ _ _ _

def rel (i : Move) : Obs G N :=
  ⟨fun U => weight β (rot β p (reverse i) U) / weight β U,
    ((weight_cont ct β).comp (rot_cont _ _ _)).div
      (weight_cont ct β) (fun _ => (Real.exp_pos _).ne')⟩

def moved (i : Move) (a : Obs G N) : Obs G N :=
  ⟨fun U => a (rot β p i U),a.continuous.comp (rot_cont β p i)⟩

def push (i : Move) (a : Obs G N) :=
  rel β p i * moved β p (reverse i) a

def back (a : Obs G N) := ∑ i, push β p i a

def forward (f : Obs G N) := ∑ i, moved β p i f

variable {g : Obs G N}

theorem move_pair (i : Move) (a f : Obs G N) (h : outside p g) :
    test (law G N β) f (push β p i a * g) = test (law G N β) (moved β p i f) (a * g) := by
  change (∫ U, (push β p i a * g) U * f U ∂law G N β) =
    ∫ U, (a * g) U * moved β p i f U ∂law G N β
  rw [law_int ct,law_int ct,← haar_twist (choose β) p i.1.castSucc i.2 i.2
    (fun U => weight β U * ((push β p i a * g) U * f U))]
  refine congrArg (fun r : ℝ => r / ∫ U, weight β U ∂base G N) ?_
  apply integral_congr_ae
  filter_upwards with U
  have e : g (rot β p i U) = g U := (h U _ (unchanged _ _ _ _ _ U)).symm
  have pos : 0 < weight β (rot β p i U) := Real.exp_pos _
  change weight β (rot β p i U) * ((push β p i a * g) (rot β p i U) * f (rot β p i U)) = _
  simp only [push,moved,rel,ContinuousMap.coe_mk,ContinuousMap.mul_apply,unrot,e]
  field_simp

theorem six_pair (a f : Obs G N) (h : outside p g) :
    test (law G N β) f (back β p a * g) = test (law G N β) (a * g) (forward β p f) := by
  rw [back,sum_mul,map_sum,forward,map_sum]
  apply sum_congr rfl
  intro i _
  rw [move_pair β p i _ _ h,symmetry]

theorem unchanged_mass (a : Obs G N) (h : outside p g) :
    test (law G N β) 1 (back β p a * g) = 6 * test (law G N β) 1 (a * g) := by
  rw [back,sum_mul,map_sum,sum_congr rfl (fun i _ => move_pair β p i a 1 h)]
  have e (i : Move) : moved β p i 1 = 1 := by ext; rfl
  simp only [e,sum_const,six,nsmul_eq_mul,Nat.cast_ofNat]

#print axioms move_pair
#print axioms six_pair
#print axioms unchanged_mass
end ObliqueWilson.Response.Screen
