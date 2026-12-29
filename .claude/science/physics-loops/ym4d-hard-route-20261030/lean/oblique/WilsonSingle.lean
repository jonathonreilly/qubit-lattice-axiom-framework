import WilsonFrame
import WilsonIncidence

/-!
One of the two alternatives at a patch is a left multiplication
of the chosen tangent link. Six faces bound the change in the
true log density. No bound on the other links is needed.
-/
noncomputable section
open YangMills.Wilson Finset
namespace ObliqueWilson.Overlap
open Fold
variable {G : GaugeModel} {β : ℝ} (w : Frame G β)

private def price (G : GaugeModel) (β : ℝ) (p q : G.Carrier) :=
  |(-β)*((1-G.normalizedRealTrace p) - (1-G.normalizedRealTrace q))|

variable (cy : Cyclic G) (symm : SymmTrace G)
include cy
private theorem direct (a b c : G.Carrier) :
    price G β (a*(w.R*b)*c) (a*b*c) ≤ 1 := by
  unfold price
  rw [mul_assoc a,mul_assoc a b,cy a,cy a]
  simp only [mul_assoc]
  convert! w.small (b*(c*a)) using 1
  congr 1
  ring

include symm in
private theorem backward (a b c : G.Carrier) :
    price G β (a*(w.R*b)⁻¹*c) (a*b⁻¹*c) ≤ 1 := by
  unfold price
  rw [← symm (a*(w.R*b)⁻¹*c),← symm (a*b⁻¹*c)]
  simp only [mul_inv_rev,inv_inv,← mul_assoc]
  simpa only [price,← mul_assoc] using direct w cy c⁻¹ b a⁻¹

variable {N : ℕ}

def alter (R : G.Carrier) (y : Site N) (U : Field G N) : Field G N :=
  fun x a => if x = y ∧ a = 2 then R * U x a else U x a

omit cy in
theorem different (y : Site N) (R : G.Carrier) (U : Field G N) : Same y (alter R y U) U := by
  intro x a h
  exact if_neg (fun ⟨p,q⟩ => h.elim (· p) (· q))

omit cy in
theorem forward_ne (hn : 2 ≤ N) (x : Site N) (a : Fin 4) : x+e N a ≠ x := by
  have : NeZero N := ⟨by omega⟩
  have u : (1 : ZMod N) ≠ 0 := by
    intro z
    have t : ((↑(1:ℕ)) : ZMod N).val = 1 % N := ZMod.val_natCast _ _
    rw [Nat.cast_one,z,ZMod.val_zero,Nat.mod_eq_of_lt (by omega)] at t
    omega
  intro h
  have g := congrFun h a
  simp [e] at g
  exact u g

include symm in
theorem face_price (hn : 2 ≤ N) (y : Site N) (U : Field G N) (p : Face N)
    (hp : p ∈ incident y) :
    |(-β)*(energy G (alter w.R y U) p - energy G U p)| ≤ 1 := by
  have no (a : Fin 4) : y - e N a ≠ y := by
    intro h
    apply forward_ne hn y a
    exact (congrArg (fun x => x+e N a) h.symm).trans (sub_add_cancel _ _)
  have plus (a : Fin 4) : y + e N a ≠ y := forward_ne hn y a
  have first (a b c l : G.Carrier) : price G β (w.R*a*b*c⁻¹*l⁻¹) (a*b*c⁻¹*l⁻¹) ≤ 1 := by
    simpa only [one_mul,mul_assoc] using direct w cy 1 a (b*c⁻¹*l⁻¹)
  have second (a b c l : G.Carrier) : price G β (a*(w.R*b)*c⁻¹*l⁻¹) (a*b*c⁻¹*l⁻¹) ≤ 1 := by
    simpa only [mul_assoc] using direct w cy a b (c⁻¹*l⁻¹)
  have last (a b c l : G.Carrier) : price G β (a*b*c⁻¹*(w.R*l)⁻¹) (a*b*c⁻¹*l⁻¹) ≤ 1 := by
    simpa only [mul_one] using backward w cy symm (a*b*c⁻¹) l 1
  simp only [incident,mem_insert,mem_singleton] at hp
  rcases hp with rfl|rfl|rfl|rfl|rfl|rfl <;>
    simp only [energy,square,seamFace,alter,plus,← show ∀ a, e N a = Pi.single a 1 from fun _ => rfl,
      no,sub_add_cancel,and_self, false_and, and_false,
      show (0:Fin 4) ≠ 2 by decide,show (1:Fin 4) ≠ 2 by decide,show (3:Fin 4) ≠ 2 by decide,
      ↓reduceIte]
  · exact last _ _ _ _
  · exact last _ _ _ _
  · exact first _ _ _ _
  · exact second _ _ _ _
  · exact second _ _ _ _
  · exact backward w cy symm _ _ _

variable [NeZero N]

include symm in
theorem action_price (hn : 2 ≤ N) (y : Site N) (U : Field G N) :
    |(-β)*(action G (alter w.R y U) - action G U)| ≤ 6 := by
  let F := fun p => (-β)*(energy G (alter w.R y U) p - energy G U p)
  have a : (∑ p ∈ incident y, F p) = ∑ p, F p := by
    apply sum_subset (subset_univ _)
    intro p _ h
    simp only [F,remote y (different y w.R U) p h,sub_self,mul_zero]
  rw [action,action,← sum_sub_distrib,mul_sum,← a]
  refine (abs_sum_le_sum_abs _ _).trans ?_
  calc
    _ ≤ ∑ _ ∈ incident y, (1:ℝ) := sum_le_sum fun p hp => face_price w cy symm hn y U p hp
    _ ≤ _ := by
      rw [sum_const,nsmul_eq_mul,mul_one]
      exact_mod_cast six y

#print axioms face_price
#print axioms action_price
end ObliqueWilson.Overlap
