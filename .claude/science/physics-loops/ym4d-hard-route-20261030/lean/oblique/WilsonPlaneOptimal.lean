import WilsonPlaneMarks

/-!
The best continuous trial is itself continuous. Its error is
exactly the squared loss of discarding the rest of the forward
block. The zero second moment case is included.
-/
noncomputable section
open MeasureTheory YangMills.Wilson
namespace ObliqueWilson.Time.Curvature
open Fold Wave Information

variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)

variable {a b H' : ℕ}

def best (N : ℕ) [NeZero N] (a b : ℕ) := planeMean ct β (difference ct N a b)

omit [SecondCountableTopology G.Carrier] in
theorem wall_reads {g : Obs G N} (k : wall g) : (Strip.one N 0).reads g := by
  intro U V
  apply k
  intro x hx
  have h : (Strip.one N 0).has x := (Strip.has _ _).mpr (by simp [hx])
  simp [sew,show (Strip.one N 0).k _ = true from h]

section
variable [IsProbabilityMeasure (law G N β)]

theorem pair_best {g : Obs G N} (k : wall g) :
    test (law G N β) g (best ct β N a b) = read β g a - read β g b := by
  rw [best,planeMean,Region.given,project_test _ _ ct β _ _ (wall_reads k),difference,map_sub]
  rfl

theorem attain (a b : ℕ) :
    evidence β (best ct β N a b) a b = energyOf β (best ct β N a b) := by
  rw [evidence,← pair_best ct β (g:=best ct β N a b) (on_plane ct β _)]
  let z := energyOf β (best ct β N a b)
  change z^2 / z = z
  by_cases h : z = 0
  · simp [h]
  field_simp

theorem optimal {g : Obs G N} (k : wall g) :
    evidence β g a b ≤ evidence β (best ct β N a b) a b := by
  rw [attain,evidence,← pair_best ct β k]
  rcases ((Wave.square (law G N β)).pos g).eq_or_lt with h|h
  · rw [show energyOf β g = 0 from h.symm,div_zero]
    exact (Wave.square (law G N β)).pos _
  exact (div_le_iff₀' h).mpr (Orbit.cs β _ _)

theorem lost (d : ℕ) (f : Obs G N) :
    energyOf β (ahead ct β d f - planeMean ct β f) =
      energyOf β (ahead ct β d f) - energyOf β (planeMean ct β f) := by
  apply split_norm
  have k : (Strip.one N 0).sub (future N d) := by
    intro x hx
    rw [Strip.has] at hx
    rw [in_future,hx]
    omega
  have j : (Strip.one N 0).reads (planeMean ct β f) := project_kept _ _ _ _ _
  change _ = test (law G N β) (planeMean ct β f) (planeMean ct β f)
  exact (project_test _ _ ct β f _ ((Strip.one N 0).reads_mono _ k j)).trans
    (project_test _ _ ct β f _ j).symm
end

variable (s : SymmTrace G) (cy : Cyclic G) (tr : ∀ g, |G.normalizedRealTrace g| ≤ 1)
  (per : N = 2*H') (x : Ready H' a) (y : Ready H' b)
include s cy per x y

theorem formula :
    corr G N β (2*a) - 2*corr G N β (a+b) + corr G N β (2*b) -
      evidence β (best ct β N a b) a b =
    energyOf β (ahead ct β H' (difference ct N a b) - best ct β N a b) := by
  let := probability (N:=N) G ct β
  rw [attain,best,lost,aligned_norm ct β per x y s cy]

include tr in
theorem lower (p : Partition N) {q t : ℕ} (hq : 1 ≤ q)
    (la : 5 ≤ a) (lb : 5 ≤ b) (ua : a+2 ≤ t) (ub : b+2 ≤ t)
    (fit : H'+q*t+2*p.t ≤ N) :
    q * (corr G N β (2*a) - 2*corr G N β (a+b) + corr G N β (2*b) -
      evidence β (best ct β N a b) a b) ≤ 256 * p.cost ct β := by
  have := p.lengths
  have j := Nat.mul_le_mul_right t hq
  rw [one_mul] at j
  have h : (before N t).reads (difference ct N a b) :=
    Diagram.sub_reads (mark_before ct la ua (by omega)) (mark_before ct lb ub (by omega))
  have l := loss_bound ct β s cy p (by omega : 3 ≤ t) (by omega) hq fit h (uniform ct tr)
  rw [formula ct β s cy per x y]
  rw [show (4:ℝ)*8^2 = 256 by norm_num] at l
  exact l

#print axioms attain
#print axioms optimal
#print axioms lost
#print axioms formula
#print axioms lower
end ObliqueWilson.Time.Curvature
