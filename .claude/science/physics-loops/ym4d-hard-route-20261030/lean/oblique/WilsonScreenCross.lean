import WilsonScreenJump

/-!
For separated sites integration by parts twice gives the exact
off-diagonal entry of the matrix of local forces.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Response.Screen
open Overlap.Two Fold Wave

variable {N : ℕ} [NeZero N] (β : ℝ)
attribute [local instance] countable prob
variable (p : Face N) (i : Move) (q : Face N) (j : Move)

theorem accept_out (far : q.val.1 ∉ Local.nbr p.val.1) : outside q (accept β p i) := by
  intro U V e
  have h : ∀ x ∈ Local.nbr p.val.1, U x = V x :=
    fun x hx => e x (by rintro rfl; exact far hx)
  simp only [accept,ContinuousMap.coe_mk,rel_local β p _ h]

omit [NeZero N] in
theorem commute_rot (far : q.val.1 ∉ Local.nbr p.val.1) (U : Field G N) :
    rot β q j (rot β p i U) = rot β p i (rot β q j U) := by
  have ne : p.val.1 ≠ q.val.1 := fun e => far (e ▸ Local.self_nbr _)
  funext x a
  change moves (choose β) q j.1.castSucc j.2 j.2 x a *
    (moves (choose β) p i.1.castSucc i.2 i.2 x a * readLink U x a) =
    moves (choose β) p i.1.castSucc i.2 i.2 x a *
    (moves (choose β) q j.1.castSucc j.2 j.2 x a * readLink U x a)
  by_cases h : x = p.val.1
  · have k : x ≠ q.val.1 := h ▸ ne
    simp only [moves,if_neg k,one_mul]
  simp only [moves,if_neg h,one_mul]

omit [NeZero N] in
theorem jump_mul {v : Obs G N} (h : outside p v) (f : Obs G N) :
    jump β p i (v*f) = v * jump β p i f := by
  ext U
  have e : v (rot β p i U) = v U := (h U _ (unchanged _ _ _ _ _ U)).symm
  simp only [jump,moved,ContinuousMap.coe_mk,ContinuousMap.sub_apply,
    ContinuousMap.mul_apply,e,mul_sub]

theorem commute_force (a : q.val.1 ∉ Local.nbr p.val.1) (b : p.val.1 ∉ Local.nbr q.val.1)
    (f : Obs G N) :
    jump β p i (force β q j f) = force β q j (jump β p i f) := by
  ext U
  have e (k : Move) : accept β q k (rot β p i U) = accept β q k U :=
    (accept_out β q k p b U _ (unchanged _ _ _ _ _ U)).symm
  simp only [jump,force,flux,moved,ContinuousMap.coe_mk,ContinuousMap.sub_apply,
    ContinuousMap.add_apply,ContinuousMap.mul_apply,e,commute_rot β p i q _ a]
  ring

def cross (f : Obs G N) :=
  let v := jump β q j (jump β p i f)
  test (law G N β) (accept β q j * v) (accept β p i * v)

theorem twice (a : q.val.1 ∉ Local.nbr p.val.1) (b : p.val.1 ∉ Local.nbr q.val.1)
    (f : Obs G N) :
    test (law G N β) (force β p i f) (force β q j f) = cross β p i q j f := by
  rw [form,commute_force β p i q j a b,symmetry,form,flux,flux,
    jump_mul β q j (accept_out β p i q a)]
  rfl

#print axioms commute_rot
#print axioms commute_force
#print axioms twice
end ObliqueWilson.Response.Screen
