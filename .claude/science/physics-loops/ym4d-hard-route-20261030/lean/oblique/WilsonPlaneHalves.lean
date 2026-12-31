import WilsonPlaneBudget
import WilsonSliceCurvatureWall

/-!
The two arcs meet only at time zero. Condition on all the links
based on that plane. The observable may read a whole block.
-/
noncomputable section
open MeasureTheory YangMills.Wilson
namespace ObliqueWilson.Time.Curvature
open Fold Wave Information

variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)

def future (N : ℕ) [NeZero N] (d : ℕ) := Information.block N 0 (d+1)
def before (N : ℕ) [NeZero N] (t : ℕ) := times N (fun i => i ≤ 0 ∨ N-t ≤ i)

theorem in_future (d : ℕ) (x : Site N) : (future N d).has x ↔ (x 2).val ≤ d := by
  rw [future,in_block]
  omega

def halves {N : ℕ} [NeZero N] {d t : ℕ} (fit : d+t < N) : Diagram N where
  E := Strip.one N 0
  D := future N d
  A := before N t
  B := times N fun i => i ≤ d ∨ N-t ≤ i
  ed := by intro x h; rw [Strip.has] at h; rw [in_future,h]; omega
  ea := by intro x h; rw [Strip.has] at h; rw [before,at_time,h]; omega
  ab := by intro x h; rw [before,at_time] at h; rw [at_time]; omega
  db := by intro x h; rw [in_future] at h; rw [at_time]; omega
  meet := by intro x h k; rw [before,at_time] at h; rw [in_future] at k; rw [Strip.has]; omega

theorem info {d t : ℕ} (fit : d+t < N) :
    (halves fit).info ct β = Strip.gain ct β N d t := by
  by_cases z : t = 0
  · subst t
    have e : (halves fit).B.entropy ct β = J ct β N (d+1) := by
      apply Information.linear ct β 0 (d+1) (by omega) (by omega)
      intro x
      simp only [halves,at_time]
      have := (x 2).val_lt
      omega
    have a : (halves fit).A.entropy ct β = J ct β N 1 := by
      apply Information.linear ct β 0 1 (by omega) (by omega)
      intro x
      simp only [halves,before,at_time]
      have := (x 2).val_lt
      omega
    rw [Diagram.info,e,a]
    change J ct β N (d+1) - J ct β N (d+1) - (J ct β N 1 - J ct β N 1) = _
    simp [Strip.gain,Strip.rise]
  have a : (halves fit).A.entropy ct β = J ct β N (N-(N-t)+0+1) :=
    wrapped ct β (N-t) 0 (by omega) (by omega) (fun x => at_time _ x)
  have e : (halves fit).B.entropy ct β = J ct β N (N-(N-t)+d+1) :=
    wrapped ct β (N-t) d (by omega) (by omega) (fun x => at_time _ x)
  rw [Diagram.info,e,a,show N-(N-t)+d+1=d+1+t by omega,show N-(N-t)+0+1=t+1 by omega]
  rfl

def planeMean (f : Obs G N) := (Strip.one N 0).given ct β f
def ahead (d : ℕ) (f : Obs G N) := (future N d).given ct β f

theorem on_plane (f : Obs G N) : wall (planeMean ct β f) := by
  intro U V e
  apply Band.same_kept _ (project_kept _ _ _ _ f)
  intro x hx
  apply e x
  rw [← ZMod.natCast_zmod_val (x 2),(Strip.has _ _).mp hx,Nat.cast_zero]

theorem loss_bound (s : SymmTrace G) (cy : Cyclic G)
    (p : Partition N) {q d t : ℕ} (lo : 3 ≤ t) (hd : 3 ≤ d)
    (hq : 1 ≤ q) (fit : d+q*t+2*p.t ≤ N)
    {f : Obs G N} (hf : (before N t).reads f) {M : ℝ} (bd : ∀ U, |f U| ≤ M) :
    q * energyOf β (ahead ct β d f - planeMean ct β f) ≤ 4*M^2 * p.cost ct β := by
  let := probability (N:=N) G ct β
  have := p.lengths
  have h := Nat.mul_le_mul_right t hq
  rw [one_mul] at h
  have a := (halves (by omega : d+t < N)).loss_bound ct β f hf bd
  rw [info] at a
  refine (mul_le_mul_of_nonneg_left a (Nat.cast_nonneg q)).trans ?_
  rw [mul_left_comm]
  exact mul_le_mul_of_nonneg_left (Strip.bound ct β p s cy lo hd hq fit) (by positivity)

#print axioms info
#print axioms on_plane
#print axioms loss_bound
end ObliqueWilson.Time.Curvature
