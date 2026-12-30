import WilsonBand

/-!
If the center is predictable from a remote shell, two observables
on disjoint lists of intermediate layers must nearly agree.
All expectations in the conclusion use the original Wilson law.
-/
noncomputable section
open MeasureTheory YangMills.Wilson StressCharge
namespace ObliqueWilson.Wave.Band
open Fold
variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (d : Depth N) (ct : Continuous G.normalizedRealTrace) (β : ℝ)
  [IsProbabilityMeasure (law G N β)]

theorem telescope (E O : ℕ → Bool) (k : ℕ) (v : Obs G N) :
    let w := avg (go d ct β O E) k v
    let q := (square (law G N β)).q
    R k^2 * q (project d E ct β w - project d O ct β w) ≤ q v := by
  let S := go d ct β O E
  let w := avg S k v
  let g := project d E ct β w
  let h := project d O ct β w
  let Q := reflect d O ct β
  let F := square (law G N β)
  have same : Q (S w) = reflect d E ct β w := twice d ct β O _
  have a : Q ((1-S : Op G N) w) = (-2:ℝ) • (g-h) := by
    rw [LinearMap.sub_apply,Module.End.one_apply,map_sub,same]
    change ((2:ℝ) • h - w) - ((2:ℝ) • g - w) = _
    module
  have e : F.q ((1-S : Op G N) w) = 4 * F.q (g-h) := by
    rw [← show F.q (Q ((1-S : Op G N) w)) = _ from reflect_iso d O ct β _,a,F.scale]
    norm_num
  have c : Commute (avg S k) (1-S) :=
    (Commute.one_right _).sub_right (commute S k)
  have id : (1-S : Op G N) w = (R k)⁻¹ • ((1-S^(2^k) : Op G N) v) := by
    unfold w
    rw [← Module.End.mul_apply,← c.eq,cancel,LinearMap.smul_apply]
  rw [id,F.scale] at e
  have z : R k^2 * (4 * F.q (g-h)) = F.q ((1-S^(2^k) : Op G N) v) := by
    rw [← e,← mul_assoc]
    have := R_pos k
    field_simp
  have iso : ∀ f, F.q (S f) = F.q f := (reverse d ct β O E).iso
  change R k^2 * F.q (g-h) ≤ F.q v
  linarith only [z,diff_bound S F iso (2^k) v]

theorem projection_bound (E : ℕ → Bool) (w : Obs G N) :
    (square (law G N β)).q (project d E ct β w) ≤ (square (law G N β)).q w :=
  min_square _ _ _ (project_test d E ct β w _ (project_kept d E ct β w)).symm

def readout (g : Obs G N) := ∫ U, mark G 0 U * g U ∂law G N β

theorem read_inner {g : Obs G N} {r : ℕ → ℕ} (inc : StrictMono r)
    {k : ℕ} (hg : Kept d (mask r k 0) g) :
    readout β g = test (law G N β) (probe d ct β (r 0)) g := by
  have t : Kept d (tailMask (r 0)) g := by
    apply Kept.mono d hg
    exact fun _ hi => decide_eq_true (within inc (by decide) hi).1
  rw [symmetry]
  exact test_prediction d ct β _ g.continuous t

def antisymmetric (f : Obs G N) := ∀ U, f (turn U) = -f U

omit [IsProbabilityMeasure (law G N β)] in
theorem back_odd (E O : ℕ → Bool) (s : SymmTrace G) (k z : ℕ) :
    antisymmetric (avg (go d ct β O E) k (probe d ct β z)) := by
  have step (K : ℕ → Bool) (v : Obs G N) (odd : antisymmetric v) :
      antisymmetric (reflect d K ct β v) := by
    intro U
    change (2:ℝ)*project d K ct β v (turn U) - v (turn U) = -(2*project d K ct β v U - v U)
    rw [project_odd d ct β s K odd,odd U]
    ring
  let S := go d ct β O E
  have shift (v : Obs G N) (odd : antisymmetric v) (i : ℕ) : antisymmetric ((S^i) v) := by
    induction i with
    | zero => simpa using odd
    | succ i ih =>
      rw [pow_succ',Module.End.mul_apply]
      exact step O _ (step E _ ih)
  induction k with
  | zero =>
    rw [avg,Module.End.one_apply]
    exact predict_turn d s β z
  | succ k ih =>
    intro U
    have p := shift _ ih (2^k) U
    unfold S at p
    simp only [avg,LinearMap.smul_apply,Module.End.mul_apply,LinearMap.add_apply,
      Module.End.one_apply,ContinuousMap.smul_apply,ContinuousMap.add_apply,smul_eq_mul,ih U,p]
    ring

include ct in
theorem witness {r : ℕ → ℕ} (inc : StrictMono r) (a : 2 < r 0)
    {k z : ℕ} (far : r (2*2^k) ≤ z) :
    let q := (square (law G N β)).q
    let p := powerAt d β G z
    ∃ g h : Obs G N, Kept d (mask r k 0) g ∧ Kept d (mask r k 1) h ∧
      readout β g = p ∧ q g ≤ p ∧ q h ≤ p ∧ R k^2 * q (g-h) ≤ p ∧
      (SymmTrace G → antisymmetric g ∧ antisymmetric h) := by
  let E := mask r k 0
  let O := mask r k 1
  let v := probe d ct β z
  let f := probe d ct β (r 0)
  let S := go d ct β O E
  let w := avg S k v
  let g := project d E ct β w
  let h := project d O ct β w
  let F := square (law G N β)
  have kg : Kept d E g := project_kept d E ct β w
  have kf : Kept d E f := by
    intro U V
    apply predict_layer d ct β a
    intro x hx
    have t : E (r 0) := mem r k 0 0 (by positivity)
    simp [sew,hx,t]
  have read : readout β g = powerAt d β G z := by
    rw [read_inner d ct β inc kg]
    exact (project_test d E ct β w f kf).trans (backward_mean d ct β inc a far)
  have eq : F.q v = powerAt d β G z := by
    change (∫ U, predict d β z U * predict d β z U ∂law G N β) =
      ∫ U, (predict d β z U)^2 ∂law G N β
    simp only [sq]
  have cost : F.q w ≤ powerAt d β G z :=
    (contraction S F (reverse d ct β O E).iso k v).trans eq.le
  exact ⟨g,h,kg,project_kept d O ct β w,read,(projection_bound d ct β E w).trans cost,
    (projection_bound d ct β O w).trans cost,(telescope d ct β E O k v).trans eq.le,
    fun s => ⟨project_odd d ct β s E (back_odd d ct β E O s k z),
      project_odd d ct β s O (back_odd d ct β E O s k z)⟩⟩

#print axioms telescope
#print axioms read_inner
#print axioms witness
end ObliqueWilson.Wave.Band
