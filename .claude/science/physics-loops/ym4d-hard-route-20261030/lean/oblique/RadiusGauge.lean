import RadiusResponse

/-! With a shared pin the moving plane still has its own
gauge symmetry. Gauge transformations on the next plane can
absorb all outgoing temporal links from the moving plane. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Spatial
open Response.Screen
variable (p : Face N) (i : Move)

open Sweep
variable {a j t : ℕ}

def neutral (j : ℕ) (v : Obs G N) : Prop :=
  ∀ g : Site N → G.Carrier, (∀ x, (x 2).val ≠ j → (x 2).val ≠ j+1 → g x = 1) →
    ∀ U, v (Fold.gauge g U) = v U

def spatialTest (a j : ℕ) (v : Obs G N) : Prop :=
  ∀ U V : Field G N, (∀ x, (x 2).val = a → U x = V x) →
    (∀ x, (x 2).val = j → ∀ k, k ≠ (2 : Fin 4) → U x k = V x k) → v U = v V

theorem tip (x : Site N) (k : Fin 4) (hi : (x 2).val+1 < N) :
    ((x+Pi.single k 1 : Site N) 2).val = (x 2).val ∨
      ((x+Pi.single k 1 : Site N) 2).val = (x 2).val+1 := by
  by_cases h : k = 2
  · subst k
    right
    rw [Pi.add_apply,Pi.single_eq_same,← ZMod.val_natCast_of_lt hi]
    simp only [Nat.cast_add,Nat.cast_one,ZMod.natCast_zmod_val]
  left
  simp [Ne.symm h]

theorem neutral_mean (lo : a+2 ≤ j) (hi : j+2 ≤ t) (room : t+1 < N)
    (k : (wallsAt N a t).reads f) : neutral j (readAt β a j f) := by
  intro g h U
  refine Band.project_gauge _ ct (su_cyclic 2 (by decide)) β _ g ?_ U
  intro V
  apply Band.same_kept _ k
  intro x m
  change (wallsAt N a t).has x at m
  simp only [wallsAt,Strip.has,mem_insert,mem_singleton] at m
  funext i
  have := tip x i (by omega)
  rw [Fold.gauge,h x (by omega) (by omega),h _ (by omega) (by omega),one_mul,inv_one,mul_one]

theorem temporal (lo : a+2 ≤ j) (hi : j+1 < N)
    (k : (wallsAt N a j).reads f) (u : neutral j f) : spatialTest a j f := by
  intro U V h v
  let g := fun y : Site N =>
    let x := y - Pi.single 2 1
    if (x 2).val = j then (V x 2)⁻¹ * U x 2 else 1
  have z (y : Site N) (q : (y 2).val ≠ j+1) : g y = 1 := by
    let x := y - Pi.single 2 1
    have e : (x 2).val ≠ j := by
      intro m
      apply q
      have b : (((x 2).val + 1:ℕ) : ZMod N) = y 2 := by
        rw [Nat.cast_add,ZMod.natCast_zmod_val,Nat.cast_one]
        simp [x]
      rw [← b,ZMod.val_natCast_of_lt (by omega),m]
    exact if_neg e
  rw [← u g (fun y _ q => z y q) U]
  apply Band.same_kept _ k
  intro x m
  change (wallsAt N a j).has x at m
  simp only [wallsAt,Strip.has,mem_insert,mem_singleton] at m
  funext i
  rw [Fold.gauge,z x (by omega),one_mul]
  rcases m with r|r
  · have := tip x i (by omega)
    rw [z _ (by omega),inv_one,mul_one,h x r]
  by_cases e : i = 2
  · subst i
    have w : g (x+Pi.single 2 1) = (V x 2)⁻¹ * U x 2 := by simp [g,r]
    rw [w]
    group
  rw [z _ (by simp [Ne.symm e,r]),inv_one,mul_one,v x r i e]

#print axioms tip
#print axioms neutral_mean
#print axioms temporal
end Spatial
end ObliqueWilson.Time.Staple.Radius
