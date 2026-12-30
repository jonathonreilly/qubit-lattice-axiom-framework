import WilsonOrbitBound
import WilsonProfile

/-!
Apply the orbit estimate up to the outermost depth used by the
evolved source. The bound needs the smallest squared overlap among
these cuts and has no factor for the number of cuts.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Wave
open Fold
variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (d : Depth N) (ct : Continuous G.normalizedRealTrace) (β : ℝ)
namespace Orbit
variable {K : ℕ → Bool} {b : ℕ} (h : Grid K b) (symm : SymmTrace G)

def margin (K : ℕ → Bool) (b : ℕ) : ℕ → Field G N → ℝ
  | 0 => fun _ => 1
  | i+1 => fun U => min (margin K b i U) (1 - q d β K b i U ^ 2)

include ct symm

theorem margin_cont (K : ℕ → Bool) (b m : ℕ) : Continuous (margin (G := G) d β K b m) := by
  induction m with
  | zero => exact continuous_const
  | succ i ih =>
    exact ih.min (continuous_const.sub ((q_cont d ct β symm K b i).pow 2))

theorem margin_pos (K : ℕ → Bool) (b m : ℕ) (U : Field G N) : 0 < margin d β K b m U := by
  induction m with
  | zero => exact one_pos
  | succ i ih =>
    have l : |q d β K b i U| < 1 := response_lt d K ct symm β (i*b) U
    have e := mul_self_lt_mul_self (abs_nonneg _) l
    rw [← sq, sq_abs,one_mul] at e
    exact lt_min ih (sub_pos.mpr e)

omit ct symm [SecondCountableTopology G.Carrier] in
theorem margin_le (K : ℕ → Bool) (b m : ℕ) (U : Field G N) (i : ℕ) (hi : i < m) :
    margin d β K b m U ≤ 1 - q d β K b i U ^ 2 := by
  induction m with
  | zero => omega
  | succ m ih =>
    rw [margin]
    rcases Nat.lt_or_eq_of_le (Nat.le_of_lt_succ hi) with l|rfl
    · exact (min_le_left _ _).trans (ih l)
    exact min_le_right _ _

def weakest (symm : SymmTrace G) (K : ℕ → Bool) (b m : ℕ) : Obs G N :=
  ⟨margin d β K b m,margin_cont d ct β symm K b m⟩

include h

theorem weakest_stable (m : ℕ) : Stable d K b (weakest d ct β symm K b m) := by
  induction m with
  | zero => exact ⟨fun _ _ => rfl,fun _ _ => rfl⟩
  | succ m ih =>
    constructor
    · intro U V
      change min (weakest d ct β symm K b m (sew d K U V))
        (1 - q d β K b m (sew d K U V)^2) = _
      rw [ih.kept U V,q_keep d β K b m U V]
      rfl
    intro i U
    change min (weakest d ct β symm K b m (flip d (i*b) U))
      (1 - q d β K b m (flip d (i*b) U)^2) = _
    rw [ih.fix i U]
    rcases eq_or_ne m i with eq|ne
    · subst i
      have e := (model d K ct symm β).q_neg (m*b) U
      change q d β K b m (Fold.shift d K (m*b) U) = -q d β K b m U at e
      rw [Fold.shift,if_pos (h.keep m)] at e
      rw [e,neg_sq]
      rfl
    rw [q_other d ct β h symm ne]
    rfl

variable [IsProbabilityMeasure (law G N β)]

theorem step (j : ℕ) :
    let a := weakest d ct β symm K b (2*(j+2)+1)
    let f := evolve d ct β b j
    test (law G N β) (a*a*f) f ≤ 8 * (corr d ct β b (2*j) - corr d ct β b (2*(j+1))) := by
  let μ := law G N β
  let f := evolve d ct β b j
  have k := evolve_even d ct β h.pos j
  have odd (U : Field G N) : f (flip d (2*(j+2)*b) U) = - f U := by
    rw [← show f (turn U) = -f U from evolve_odd d ct β symm b j U]
    apply evolve_inside d ct β h.pos j
    intro x hx
    exact if_pos (by rw [show 2*(j+2) = 4+2*j by omega]; exact hx)
  have a := separation d ct β h symm k (project_kept d (walls b 1) ct β f) (j+2) odd
    (weakest_stable d ct β h symm (2*(j+2)+1)) (fun U => (margin_pos d ct β symm K b _ U).le)
    (fun U i e => margin_le d β K b _ U i (by omega))
  have s : sweep d ct β b f = evolve d ct β b (j+1) := by
    rw [evolve,pow_succ',Module.End.mul_apply]
    rfl
  have p : test μ f f = corr d ct β b (2*j) := by
    rw [two_mul]; exact corr_pair d ct β b h.pos j j
  have r : test μ f (evolve d ct β b (j+1)) = corr d ct β b (2*j+1) := by
    rw [two_mul,add_assoc]; exact corr_pair d ct β b h.pos j (j+1)
  rw [energy d ct β k,map_sub (test μ f),s,p,r] at a
  exact a.trans (mul_le_mul_of_nonneg_left (sub_le_sub_left
    (corr_anti d ct β b h.pos (by omega)) _) (by norm_num))

#print axioms margin_pos
#print axioms weakest_stable
#print axioms step
end Orbit
end ObliqueWilson.Wave
