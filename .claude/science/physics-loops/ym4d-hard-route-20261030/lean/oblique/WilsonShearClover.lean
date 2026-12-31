import WilsonShearSquare

/-! Off-diagonal clover with active axes 2 and 0. Contract the
imaginary components in a common frame. The factor β is left out. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear
open Fold Wave Response Columns
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ)

open Tangent

def alt (F : Bool → Bool → ℝ) :=
  (F true true - F false true - (F true false - F false false))/4

def term (U : Field G N) (b : Fin 4) :=
  alt fun s t => alt fun u v =>
    contraction (plaquette U 2 b s t) (plaquette U 0 b u v)

omit [NeZero N] in
theorem term_cont (b : Fin 4) : Continuous (fun U : Field G N => term U b) := by
  have a {F : Field G N → Bool → Bool → ℝ}
      (h : ∀ s t, Continuous (fun U => F U s t)) : Continuous (fun U => alt (F U)) :=
    (((h _ _).sub (h _ _)).sub ((h _ _).sub (h _ _))).div_const _
  unfold term
  apply a
  intro s t
  apply a
  intro u v
  have p := plaquette_cont (N:=N) 2 b s t
  have q := plaquette_cont (N:=N) 0 b u v
  exact (ct.comp (p.inv.mul q)).sub ((ct.comp p).mul (ct.comp q))

def clover (N : ℕ) : Obs G N :=
  ⟨fun U => term U 1 + term U 3, (term_cont _).add (term_cont _)⟩

omit [NeZero N] in
theorem gauge_invariant : Band.invariant (clover N) := by
  intro h U
  have e (b : Fin 4) : term (Fold.gauge (G:=G) h U) b = term U b := by
    unfold term
    refine congrArg alt ?_
    funext s t
    refine congrArg alt ?_
    funext u v
    rw [based,based]
    exact simultaneous_conjugation _ _ (h 0)
  exact congrArg₂ (· + ·) (e 1) (e 3)

omit [NeZero N] in
theorem local_term (b : Fin 4) (hb : b ≠ 2)
    (U V : Field G N) (e : ∀ x : Site N, x 2 = -1 ∨ x 2 = 0 ∨ x 2 = 1 → U x = V x) :
    term U b = term V b := by
  have p (a : Fin 4) (s t : Bool) :
      plaquette U a b s t = plaquette V a b s t := by
    have z : U 0 = V 0 := e 0 (Or.inr (Or.inl rfl))
    have off (i : Fin 4) (v : Bool) :
        offset (N:=N) i v 2 = -1 ∨ offset (N:=N) i v 2 = 0 ∨ offset (N:=N) i v 2 = 1 := by
      by_cases w : i = 2 <;> cases v <;> simp [offset,w,Ne.symm]
    have a₁ := e _ (off a s)
    have b₁ := e _ (off b t)
    have a₂ : U (offset a s - Pi.single b 1) = V (offset a s - Pi.single b 1) :=
      e _ (by simpa [Ne.symm hb] using off a s)
    have b₂ : U (offset b t - Pi.single a 1) = V (offset b t - Pi.single a 1) :=
      e _ (by by_cases w : a = 2 <;> simp [offset,w,Ne.symm hb])
    have k (i : Fin 4) : U (0-Pi.single i 1) = V (0-Pi.single i 1) :=
      e _ (by by_cases w : i = 2 <;> simp [w])
    simp only [plaquette,edge,z,a₁,b₁,a₂,b₂,k]
  simp only [term,p]

omit [NeZero N] in
theorem odd : clover N ∈ oddSlab := by
  constructor
  · intro U V e
    exact congrArg₂ (· + ·) (local_term 1 (by decide) U V e) (local_term 3 (by decide) U V e)
  intro r
  ext U
  have p (b : Fin 4) (hb : b ≠ 2) : term (Time.reflect r U) b =
      -term (Fold.move (Pi.single 2 (2*r)) U) b := by
    unfold term
    simp only [flip_square,turn,hb,show (0:Fin 4) ≠ 2 by decide,↓reduceIte]
    generalize Fold.move (Pi.single 2 (2*r)) U = V
    let F (s t : Bool) := alt fun u v =>
      contraction (plaquette V 2 b s t) (plaquette V 0 b u v)
    change alt (fun s t => F (!s) t) = -alt F
    simp only [alt,Bool.not_true,Bool.not_false]
    ring
  change term (Time.reflect r U) 1 + term (Time.reflect r U) 3 =
    -(term (Fold.move (Pi.single 2 (2*r)) U) 1 + term (Fold.move (Pi.single 2 (2*r)) U) 3)
  rw [p 1 (by decide),p 3 (by decide),neg_add]

#print axioms gauge_invariant
#print axioms odd
end ObliqueWilson.Time.Shear
