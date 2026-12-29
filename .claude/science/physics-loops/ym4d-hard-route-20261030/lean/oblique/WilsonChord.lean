import WilsonStall

/-!
The 16 choices on a patch consist of a link move and one of
eight signed frame elements. Only the part of the log likelihood
increment varying with the frame is constrained.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Overlap
abbrev Moves := Bool × Fin 4 × Bool

def Chord (f g : Moves → ℝ) : Prop :=
  ∃ (a : ℝ) (u : Fin 4 → ℝ), ∑ j, (u j)^2 = 1 ∧
    ∀ j s, (g (true,j,s) - f (true,j,s)) - (g (false,j,s) - f (false,j,s)) =
      a + if s then u j else -u j

theorem chord {f g : Moves → ℝ} (h : Chord f g) :
    ∃ i j, (g j - f j) + 1/2 ≤ (g i - f i) := by
  obtain ⟨a,u,norm,e⟩ := h
  have w : ∃ j, 1/2 ≤ |u j| := by
    by_contra! no
    have b : (∑ j, (u j)^2) < ∑ _ : Fin 4, (1:ℝ)/4 := by
      apply sum_lt_sum_of_nonempty univ_nonempty
      intro j _
      nlinarith only [(abs_lt.mp (no j)).1,(abs_lt.mp (no j)).2]
    norm_num [norm] at b
  obtain ⟨j,hj⟩ := w
  have p := e j true
  have q := e j false
  simp only [Bool.false_eq_true,↓reduceIte] at p q
  by_contra! no
  have s := no (true,j,true) (false,j,true)
  have t := no (false,j,false) (true,j,false)
  have v := no (false,j,true) (true,j,true)
  have w := no (true,j,false) (false,j,false)
  exact (not_lt.mpr hj) (abs_lt.mpr (by constructor <;> linarith only [p,q,s,t,v,w]))

open Fold
variable {I : Type*} [Fintype I] [DecidableEq I] {N : ℕ} [NeZero N]
  {G : GaugeModel} [SecondCountableTopology G.Carrier]

theorem obstruction (d : Depth N) (r : ℕ) (hr : 2 < r) (β : ℝ)
    (ct : Continuous G.normalizedRealTrace) (symm : SymmTrace G)
    (p : (I → Moves) → Field G N → Field G N) (cp : ∀ s, Continuous (p s))
    (pres : ∀ s, ∀ f : Field G N → ℝ, (∫ U, f (p s U) ∂base G N) = ∫ U, f U ∂base G N)
    (fixed : ∀ s U, predict d β r (p s U) = predict d β r U)
    (logs : ∀ U, ∃ (x y : ℝ) (f g : I → Moves → ℝ),
      (∀ l i j, f l i ≤ f l j + 6) ∧ (∀ l, Chord (f l) (g l)) ∧
      (∀ s, -β * action G (p s U) = x + ∑ i, f i (s i)) ∧
      (∀ s, -β * action G (flip d r (p s U)) = y + ∑ i, g i (s i))) :
    (1 - (1 - Real.exp (-6)/3200) ^ Fintype.card I) * powerAt d β G r ≤
      paidAt d β G r (r+1) := by
  have e : factor (floorAmp Moves) = 1 - Real.exp (-6)/3200 := by
    have t : Fintype.card Moves = 16 := by simp [Moves]
    have a : (Real.exp (-3))^2 = Real.exp (-6) := by rw [sq,← Real.exp_add]; norm_num
    rw [factor,floorAmp,t,div_pow,a,Real.sq_sqrt (by positivity)]
    push_cast
    ring
  rw [← e]
  apply stall d r β ct symm hr (p := p)
  refine ⟨cp,pres,fixed,?_⟩
  intro U
  obtain ⟨x,y,f,g,a,b,u,v⟩ := logs U
  exact ⟨x,y,f,g,a,fun l => chord (b l),u,v⟩

#print axioms chord
#print axioms obstruction
end ObliqueWilson.Overlap
