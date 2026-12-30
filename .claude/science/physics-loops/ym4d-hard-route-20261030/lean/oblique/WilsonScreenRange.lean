import WilsonScreenTilt

/-! The reweighting uses only links near the chosen origin. -/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Response.Screen
open Overlap.Two Fold Wave

variable {N : ℕ} [NeZero N] (β : ℝ)
attribute [local instance] countable prob
variable (p : Face N)
open Local

variable {U V : Field G N}

omit [NeZero N] in
theorem rot_local (i : Move) (e : ∀ x ∈ nbr p.val.1, U x = V x) :
    ∀ x ∈ nbr p.val.1, rot β p i U x = rot β p i V x := by
  intro x hx
  funext a
  exact congrArg (fun w : Fin 4 → SU =>
    moves (choose β) p i.1.castSucc i.2 i.2 x a * w a) (e x hx)

theorem rel_local (i : Move) (e : ∀ x ∈ nbr p.val.1, U x = V x) :
    rel β p i U = rel β p i V := by
  simp only [rel,ContinuousMap.coe_mk,rot,Response.ratio]
  apply congrArg Real.exp
  apply congrArg (β * ·)
  apply sum_congr rfl
  intro a ha
  have m (x) (hx : x ∈ dst a.val.1) : x ∈ nbr p.val.1 :=
    mem_biUnion.mpr ⟨a.val.1,(mem_filter.mp ha).2,hx⟩
  exact congrArg₂ (· - ·) (Local.read_face a (fun x hx => e x (m x hx)))
    (Local.read_face a (fun x hx => rot_local β p (reverse i) e x (m x hx)))

theorem common_local (e : ∀ x ∈ nbr p.val.1, U x = V x) :
    common β p U = common β p V := by
  simp only [common,ContinuousMap.coe_mk,rel_total,rel_local β p _ e]

theorem tilt_out (l : ℝ) (q : Face N) (far : q.val.1 ∉ nbr p.val.1) :
    outside q (tiltAt β p l) := by
  intro U V a
  have e : ∀ x ∈ nbr p.val.1, U x = V x :=
    fun x hx => a x (by rintro rfl; exact far hx)
  simp only [tiltAt,ContinuousMap.sub_apply,ContinuousMap.add_apply,
    ContinuousMap.smul_apply,ContinuousMap.one_apply,common_local β p e,
    back,ContinuousMap.sum_apply,push,ContinuousMap.mul_apply,moved,ContinuousMap.coe_mk,
    rel_local β p _ e,common_local β p (rot_local β p _ e)]

#print axioms rel_local
#print axioms tilt_out
end ObliqueWilson.Response.Screen
