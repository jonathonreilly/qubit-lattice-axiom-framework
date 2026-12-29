import WilsonRead
import WilsonLoss

/-!
An observable on the unmodified periodic Wilson law, with common
factors for both of the displacements in the signed sum.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Fold
variable {N : ℕ} {G : GaugeModel}

theorem mark_cont (ct : Continuous G.normalizedRealTrace) (x : Site N) :
    Continuous (mark G x) := by
  have e : mark G x = fun U => 4 * (tilt G x true U - tilt G x false U) := by
    funext U
    unfold mark tilt
    ring
  rw [e]
  exact continuous_const.mul ((tilt_cont G ct x true).sub (tilt_cont G ct x false))

variable (c : Cutoff) (n : ℕ)

abbrev periodN := siteCount c.L c.m c.K

def distance := radius ((↑(10 * c.L^c.K * n : ℕ)) : ZMod (periodN c))

theorem same_height (a : ℕ) : (diagonal (periodN c)).r (site c a n) = distance c n := by
  change radius (height (site c a n)) = _
  unfold distance height site
  simp only [Matrix.cons_val_zero, Matrix.cons_val_one]
  congr 1
  push_cast
  ring

/-- Keep two layers near each measurement and any specified
intermediate layers. Trivial cuts handle small and wrapped periods. -/
def keep (s : Finset ℕ) (k : ℕ) :=
  decide (k ≤ 2 ∨ k ∈ s ∨ distance c n ≤ k + 2)

def cuts (s : Finset ℕ) := s.filter fun i => 2 ≤ i ∧ i + 2 < distance c n

def score (G : GaugeModel) (U : Field G (periodN c)) :=
  mark G 0 U * ((n:ℝ)^2 * (mark G (site c 2 n) U - mark G (site c 1 n) U) +
    Offset.critical * mark G (site c 1 n) U)

def dressed (G : GaugeModel) (s : Finset ℕ) (U : Field G (periodN c)) :=
  score c n G U * factors (diagonal _) (keep c n s) c.beta (cuts c n s) U

theorem score_cont (ct : Continuous G.normalizedRealTrace) :
    Continuous (score c n G) :=
  (mark_cont ct _).mul ((continuous_const.mul ((mark_cont ct _).sub (mark_cont ct _))).add
    (continuous_const.mul (mark_cont ct _)))

theorem score_odd (s : Finset ℕ) (i : ℕ) (hi : i ∈ cuts c n s) (U : Field G (periodN c)) :
    score c n G (flip (diagonal _) i U) = -score c n G U := by
  obtain ⟨_,a,b⟩ := mem_filter.mp hi
  have h (j : ℕ) : i + 2 < (diagonal _).r (site c j n) := by rwa [same_height]
  rw [score,inner _ a,outer _ (h 2),outer _ (h 1),neg_mul]
  rfl

theorem score_keep (s : Finset ℕ) : Kept (diagonal _) (keep c n s) (score c n G) := by
  have e : Kept (diagonal (periodN c)) (keep c n s) (mark G 0) := by
    apply mark_keep
    intro k _ h
    rw [Depth.origin,zero_add] at h
    simp [keep,h]
  have l (j : ℕ) : Kept (diagonal _) (keep c n s) (mark G (site c j n)) := by
    apply mark_keep
    intro k h _
    rw [same_height] at h
    simp [keep,h]
  intro U V
  rw [score,e U V,l 1 U V,l 2 U V]
  rfl

variable [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (symm : SymmTrace G)
include ct symm

theorem fold_score (s : Finset ℕ) :
    (∫ U, dressed c n G s U ∂law G (periodN c) c.beta) =
    (n:ℝ)^2 * (pair G c.beta (site c 2 n) - pair G c.beta (site c 1 n)) +
    Offset.critical * pair G c.beta (site c 1 n) := by
  have ks : ∀ i ∈ cuts c n s, keep c n s i := by
    intro i hi
    simp [keep,(mem_filter.mp hi).1]
  have : IsProbabilityMeasure (law G (periodN c) c.beta) := probability G ct _
  let p := fun j U => mark G 0 U * mark G (site c j n) U
  have h (j : ℕ) : Integrable (p j) (law G (periodN c) c.beta) :=
    ((mark_cont ct _).mul (mark_cont ct _)).integrable_of_hasCompactSupport
      (HasCompactSupport.of_compactSpace _)
  have eq : score c n G =
      fun U => (n:ℝ)^2 * (p 2 U - p 1 U) + Offset.critical * p 1 U := by
    funext U
    unfold score p
    ring
  unfold dressed
  rw [← fold_int _ _ ct symm _ (score_cont c n ct) (score_keep c n s) ks (score_odd c n s),
    eq,integral_add ((h 2).sub' (h 1) |>.const_mul _) ((h 1).const_mul _),
    integral_const_mul,integral_const_mul,integral_sub (h 2) (h 1)]
  rfl

#print axioms same_height
#print axioms score_keep
#print axioms fold_score
end ObliqueWilson.Fold
