import WilsonShearIncident

/-! Read the difference of the incoming and outgoing imaginary
coordinates. Put the spatial edge first in both square holonomies. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear
open Fold Wave Response Columns
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ)

namespace Wall
local notation "R" => Time.reflect (G:=G) (N:=N) 0
variable {B : ℕ}

open Information Information.Junction Overlap.Two
variable (d : Step) (j : Fin 3) {i : Fin 4} (hi : i ≠ 2) (per : N = 2*B)

def impulse (a i : Fin 4) (t : Bool) (U : Field G N) :=
  coord (plaquette U i a t true) j.succ - coord (plaquette U i a t false) j.succ

omit [NeZero N] in
theorem impulse_cont (a i : Fin 4) (t : Bool) :
    Continuous (impulse (N:=N) j a i t) := by
  have : IsTopologicalGroup SU := G.topologicalGroup
  have c : Continuous (fun r : SU => coord r j.succ) := by
    have e : (fun r : SU => coord r j.succ) = (fun r => τ (axes j.succ true * r)) :=
      funext fun r => (evaluate r j.succ true).symm
    rw [e]
    exact (show Continuous τ from ct).comp (continuous_const.mul continuous_id)
  exact (c.comp (plaquette_cont i a t true)).sub (c.comp (plaquette_cont i a t false))

omit [NeZero N] in
theorem at_origin (U : Field G N) (i a : Fin 4) (t s : Bool) :
    plaquette (R U) i a t s = plaquette U i a (turn i t) (turn a s) := by
  rw [flip_square]
  have m : Fold.move (Pi.single 2 (2*(0:ZMod N))) U = U := by
    funext x k
    simp [Fold.move]
  rw [m]

omit [NeZero N] in
include hi in
theorem read_hol (U : Field G N) :
    coord (Cylinder.hol 0 i U) j.succ - coord (Cylinder.hol 0 i (R U)) j.succ =
      impulse j 2 i true U := by
  have e (V : Field G N) : Cylinder.hol 0 i V = plaquette V i 2 true true := by
    simp [Cylinder.hol,plaquette,edge,offset]
    rfl
  simp only [e,at_origin,turn,hi,↓reduceIte,Bool.not_true,impulse]

include hi per
theorem signed (U : Field G N) :
    arm β d j B i U - arm β d j B i (R U) = β*d.y * impulse j 2 i true U := by
  have n : 2 ≤ N := by have := NeZero.pos N; omega
  let p := Cylinder.pla (0:Site N) hi
  have e (V : Field G N) (s : Bool) : Tangent.shift d j 0 i p V s =
      (d.x-1) * τ (Cylinder.hol 0 i V) +
        (if s then d.y else -d.y) * coord (Cylinder.hol 0 i V) j.succ := by
    rw [Tangent.shift,Tangent.energyAfter,Cylinder.energy_hol,Cylinder.energy_hol,
        Cylinder.rotate_hol 0 hi n,Response.linear]
    ring
  have h (s : Bool) := remove_wall d j hi per U s
  simp only [show Cylinder.pla (0:Site N) hi = p from rfl,e] at h
  rw [← read_hol j hi]
  unfold arm
  have g₁ := h true
  have g₂ := h false
  simp only [↓reduceIte,Bool.false_eq_true] at g₁ g₂
  linarith only [congrArg (β * ·) g₁,congrArg (β * ·) g₂]

omit hi per in
theorem chosen (bp : 1 ≤ β) : ∃ u : Step, 0 < u.y ∧ 80 * β * u.y^2 = 1 := by
  have p : 0 < β := by linarith
  let z := 1 / (80 * β)
  have a : 0 < z := by unfold z; positivity
  have b : z ≤ 1 := (div_le_iff₀ (by positivity : 0 < 80 * β)).mpr (by linarith)
  refine ⟨⟨Real.sqrt (1-z),Real.sqrt z,?_,Real.sqrt_nonneg _,?_⟩, Real.sqrt_pos.2 a,?_⟩
  · rw [Real.sq_sqrt (by linarith),Real.sq_sqrt a.le]
    ring
  · exact Real.sqrt_le_iff.mpr ⟨by norm_num,by linarith⟩
  change 80 * β * (Real.sqrt z)^2 = 1
  rw [Real.sq_sqrt a.le,mul_one_div,div_self (by positivity)]

theorem normal (bp : 1 ≤ β) :
    (∫ U, β^2 * (impulse j 2 i true U)^4 ∂law G N β) ≤ 1843200 := by
  obtain ⟨u,a,b⟩ := chosen β bp
  have p := (fourth β per (arm_reads β u j (i:=i) per) (arm_cont _ _ _)).trans
    (mul_le_mul_of_nonneg_left (force_bound β u j hi per a (by linarith) b.le) (by norm_num))
  have k (U : Field G N) : (arm β u j B i U - arm β u j B i (R U))^4 =
      (β^2 * (impulse j 2 i true U)^4)/6400 := by
    rw [signed β u j hi per]
    linear_combination (β^2 * (impulse j 2 i true U)^4 / 6400) * congrArg (· ^ 2) b
  simp_rw [k] at p
  rw [integral_div] at p
  linarith only [p]

#print axioms signed
#print axioms normal
end Wall
end ObliqueWilson.Time.Shear
