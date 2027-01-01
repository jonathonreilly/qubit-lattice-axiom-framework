import RadiusRetainTerm

/-! A reflection inequality for possibly unnormalized densities. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Seam
open LinkMirror Overlap.Two

abbrev Fn (N : ℕ) := Field G N → ℝ
def energy (D F : Fn N) := ∫ U, D U * (F U * F (J U)) ∂base G N
def total (D : Fn N) := ∫ U, D U ∂base G N
def moment (D F : Fn N) := ∫ U, D U * F U ∂base G N

structure Upper (B : ℕ) (F : Fn N) : Prop where
  c : Continuous F
  h : reads B F

structure RP (B : ℕ) (D : Fn N) : Prop where
  c : Continuous D
  eq : ∀ U, D (J U) = D U
  pos : ∀ F, Upper B F → 0 ≤ energy D F

variable {B : ℕ} {F H D : Fn N}

omit [NeZero N] in
theorem Upper.mul (x : Upper B F) (y : Upper B H) : Upper B (fun U => F U * H U) :=
  ⟨x.c.mul y.c,prod_reads x.h y.h⟩

theorem RP.mass (z : RP B D) : 0 ≤ total D := by
  have a := z.pos (fun _ => 1) ⟨continuous_const,fun _ _ _ => rfl⟩
  simpa only [total,energy,one_mul,mul_one] using a

theorem RP.cs (z : RP B D) (a : Upper B F) :
    moment D F ^ 2 ≤ total D * energy D F := by
  rw [mul_comm]
  apply Orbit.quad (z.pos _ a)
  intro t
  let G₀ : Fn N := fun U => 1 - t*F U
  have h : Upper B G₀ := ⟨continuous_const.sub (continuous_const.mul a.c),
    fun U V e => by simp only [G₀,a.h U V e]⟩
  have c : Continuous (fun U => D U * F U) := z.c.mul a.c
  have y : (∫ U, D U * F (J U) ∂base G N) = moment D F := by
    simpa only [z.eq,moment] using J_int c
  have i (W : Fn N) (b : Continuous W) : Integrable W (base G N) :=
    b.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  have e (U) : D U * (G₀ U * G₀ (J U)) =
      D U - t * (D U * F U) - t * (D U * F (J U)) +
        t^2 * (D U * (F U * F (J U))) := by unfold G₀; ring
  have l := z.pos G₀ h
  unfold energy at l
  simp_rw [e] at l
  have b := i (fun U => D U * F (J U)) (z.c.mul (a.c.comp J_cont))
  have d := i (fun U => D U * (F U * F (J U))) (z.c.mul (a.c.mul (a.c.comp J_cont)))
  have j : Integrable (fun U => D U - t * (D U * F U)) (base G N) :=
    (i D z.c).sub ((i _ c).const_mul t)
  have k : Integrable (fun U => D U - t * (D U * F U) - t * (D U * F (J U))) (base G N) :=
    j.sub (b.const_mul t)
  rw [integral_add k (d.const_mul _),integral_sub j (b.const_mul t),
    integral_sub (i D z.c) ((i _ c).const_mul t),integral_const_mul,integral_const_mul,
    integral_const_mul,y] at l
  unfold total energy moment
  unfold moment at l
  linarith only [l]

#print axioms Upper.mul
#print axioms RP.mass
#print axioms RP.cs
end Seam
end ObliqueWilson.Time.Staple.Radius
