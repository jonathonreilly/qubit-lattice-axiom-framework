import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Linarith

/-!
Two fields of slot labels on the observed links. The true field
also pays a boundary term. A disagreement component avoiding
that boundary may be exchanged at fixed lists. An arbitrary
component with prescribed labels may be erased from the decoder.
-/
noncomputable section
open Finset Real
namespace HaarLists
namespace Box

variable {E I F : Type*} [DecidableEq E]
abbrev Pair (E I : Type*) := (E → I) × (E → I)

def put (s : Finset E) (x y : E → I) (e : E) : I :=
  if e ∈ s then x e else y e

def swap (s : Finset E) (u : Pair E I) : Pair E I :=
  (put s u.2 u.1, put s u.1 u.2)

def diff [Fintype E] [DecidableEq I] (u : Pair E I) :=
  univ.filter (fun e => u.1 e ≠ u.2 e)

theorem same [Fintype E] [DecidableEq I] (s : Finset E) (u : Pair E I) :
    diff (swap s u) = diff u := by
  ext e; by_cases h : e ∈ s <;> simp [diff, swap, put,h,ne_comm]

theorem twice (s : Finset E) (u : Pair E I) : swap s (swap s u) = u := by
  apply Prod.ext <;> funext e <;> by_cases h : e ∈ s <;> simp [swap,put,h]

/-- The face action and its link support. The normalization and
inverse temperature are included in a. -/
structure Interaction (F E I : Type*) where
  support : F → Finset E
  a : F → (E → I) → ℝ
  depends : ∀ f x y, (∀ e ∈ support f, x e = y e) → a f x = a f y

variable (P : Interaction F E I)

/-- Every face touching s has equal labels outside s. -/
def Closed (s : Finset E) (x y : E → I) : Prop :=
  ∀ f, (∃ e ∈ P.support f, e ∈ s) →
    ∀ i ∈ P.support f, i ∉ s → x i = y i

variable [Fintype F]

def energy (x : E → I) := ∑ f, P.a f x

theorem split_energy (s : Finset E) (x y : E → I) (h : Closed P s x y) :
    energy P (put s y x) + energy P (put s x y) = energy P x + energy P y := by
  unfold energy
  rw [← sum_add_distrib,← sum_add_distrib]
  apply sum_congr rfl
  intro f _
  by_cases k : ∃ e ∈ P.support f, e ∈ s
  · rw [P.depends f (put s y x) y, P.depends f (put s x y) x, add_comm]
    all_goals
      intro i hi
      by_cases r : i ∈ s
      · simp [put,r]
      · simp [put,r,h f k i hi r]
  · have d (i) (hi : i ∈ P.support f) : i ∉ s := fun r => k ⟨i,hi,r⟩
    rw [P.depends f (put s y x) x, P.depends f (put s x y) y]
    all_goals intro i hi; simp [put,d i hi]

theorem change (s : Finset E) (x y k : E → I) (h : Closed P s x y)
    (fixed : ∀ i ∈ s, y i = k i) :
    energy P (put s x y) - energy P y = energy P x - energy P (put s k x) := by
  have eq : put s k x = put s y x := by
    funext e; by_cases r : e ∈ s
    · simp [put,r,fixed e r]
    · simp [put,r]
  rw [eq]
  linarith only [split_energy P s x y h]

def weight (b : (E → I) → ℝ) (u : Pair E I) :=
  exp (-(energy P u.1 + energy P u.2) - b u.1)

variable [Fintype E] [DecidableEq I] [Fintype I]

/-- Choose the exchanged components from the disagreement set
alone. Boundary and closedness are checked for every possible pair. -/
theorem switch (b : (E → I) → ℝ) (select : Finset E → Finset E)
    (h : ∀ u : Pair E I, Closed P (select (diff u)) u.1 u.2)
    (free : ∀ u : Pair E I, b (put (select (diff u)) u.2 u.1) = b u.1)
    (g : Pair E I → ℝ) :
    ∑ u, weight P b u * g (swap (select (diff u)) u) = ∑ u, weight P b u * g u := by
  let T (u : Pair E I) := swap (select (diff u)) u
  have inv : Function.Involutive T := by
    intro u; unfold T; rw [same,twice]
  have w (u) : weight P b (T u) = weight P b u := by
    unfold weight T swap
    dsimp only
    rw [split_energy P _ _ _ (h u), free u]
  calc
    _ = ∑ u, weight P b (T u) * g (T u) := by simp_rw [w]; rfl
    _ = _ := Equiv.sum_comp (inv.toPerm) (fun u => weight P b u * g u)

#print axioms change
#print axioms switch
end Box
end HaarLists
