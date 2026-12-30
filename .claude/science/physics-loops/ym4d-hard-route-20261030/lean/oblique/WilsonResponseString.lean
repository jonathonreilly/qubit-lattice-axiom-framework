import WilsonResponseStep
import WilsonFourth

/-!
Exponential bound in the number of separated link tests. It applies
to strings linear in each of the chosen links even with arbitrary
continuous observables depending on the untested sites.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Response
open Overlap.Two Fold Wave

variable {N : ℕ} [NeZero N] (β : ℝ) (d : Step) (p : Face N)
attribute [local instance] countable prob

def spaced (D : Finset (Face N)) : Prop :=
  ∀ p ∈ D, ∀ q ∈ D, q ≠ p → q.val.1 ∉ Local.nbr p.val.1

theorem many (hn : 2 ≤ N) (f g : Obs G N) (D : Finset (Face N))
    (sep : spaced D) (lin : ∀ p ∈ D, harmonic (choose β) p f)
    (out : ∀ p ∈ D, outside p g) :
    test (law G N β) f g ^ 2 ≤
      factor β ^ D.card * (test (law G N β) f f * test (law G N β) g g) := by
  classical
  let μ := law G N β
  induction D using Finset.induction_on generalizing g with
  | empty => simpa only [card_empty,pow_zero,one_mul] using Orbit.cs β f g
  | @insert p D hp ih =>
    have s : spaced D := fun a ha b hb => sep a (mem_insert_of_mem ha) b (mem_insert_of_mem hb)
    have op := out p (mem_insert_self _ _)
    have t := ih (improve β p g) s (fun a ha => lin a (mem_insert_of_mem ha))
      (fun q hq => improve_out β p q
        (sep p (mem_insert_self _ _) q (mem_insert_of_mem hq) (by rintro rfl; exact hp hq))
        (out q (mem_insert_of_mem hq)))
    rw [preserve β p op (lin p (mem_insert_self _ _))] at t
    rw [card_insert_of_notMem hp,pow_succ]
    refine t.trans ?_
    have a : 0 ≤ test μ f f := (Wave.square μ).pos _
    have b := mul_le_mul_of_nonneg_left (shrink β p hn op)
      (mul_nonneg (pow_nonneg (factor_bounds β).1 D.card) a)
    rw [← mul_assoc (factor β ^ D.card) (test μ f f)]
    exact b.trans_eq (by ring)

def readLink (U : Field G N) (x : Site N) (a : Fin 4) : SU := U x a

/-- After cyclic permutation the word starts at the chosen outgoing
link. The rest may depend arbitrarily on the other sites. -/
def singleVisit (p : Face N) (f : Obs G N) : Prop :=
  ∃ B : Field G N → SU, (∀ U V, Local.agreeOff p.val.1 U V → B U = B V) ∧
    ∀ U, f U = τ (readLink U p.val.1 p.val.2.1 * B U)

omit [NeZero N] in
theorem fundamental {f : Obs G N} (h : singleVisit p f) : harmonic d p f := by
  obtain ⟨B,b,e⟩ := h
  ext U
  have a (s : Bool) :
      pull d p s f U = τ (spin d (fst 0) s * (readLink U p.val.1 p.val.2.1 * B U)) := by
    change f (turn d p 0 s s U) = _
    rw [e,← b U (turn d p 0 s s U) (unchanged d p 0 s s U)]
    change τ (moves d p 0 s s p.val.1 p.val.2.1 * readLink U p.val.1 p.val.2.1 * B U) = _
    simp only [moves,leg,↓reduceIte,mul_assoc]
  simp only [ContinuousMap.add_apply,ContinuousMap.smul_apply,smul_eq_mul,a,e,
    linear,↓reduceIte,Bool.false_eq_true]
  ring

theorem string_bound (hn : 2 ≤ N) (f g : Obs G N) (D : Finset (Face N))
    (sep : spaced D) (visits : ∀ p ∈ D, singleVisit p f)
    (out : ∀ p ∈ D, outside p g) :
    (∫ U, f U * g U ∂law G N β)^2 ≤
      factor β ^ D.card * ((∫ U, f U^2 ∂law G N β) * (∫ U, g U^2 ∂law G N β)) := by
  have t := many β hn f g D sep (fun p hp => fundamental _ p (visits p hp)) out
  rw [symmetry _ f g] at t
  simp only [sq]
  rw [sq] at t
  exact t

#print axioms many
#print axioms fundamental
#print axioms string_bound
end ObliqueWilson.Response
