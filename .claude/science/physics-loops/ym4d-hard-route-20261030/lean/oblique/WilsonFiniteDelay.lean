import WilsonDelay

/-!
At each fixed cutoff a finite constant delay works at every time.
The delay depends on the law and may diverge in a scaling limit.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Wave
open Fold
variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (d : Depth N) (ct : Continuous G.normalizedRealTrace) (β : ℝ)
namespace Orbit
variable {b : ℕ} {K : ℕ → Bool} (h : Grid K b) (symm : SymmTrace G)

include h ct symm in
theorem fixed_margin :
    ∃ δ : ℝ, 0 < δ ∧ ∀ i (U : Field G N), δ ≤ 1 - q d β K b i U ^ 2 := by
  let m := univ.sup d.r
  have full (i : ℕ) (hi : m ≤ i) (U : Field G N) :
      Fold.shift d K (i*b) U = turn U := by
    rw [Fold.shift,if_pos (h.keep i)]
    funext x
    have a : d.r x ≤ m := le_sup (f := d.r) (mem_univ x)
    exact if_pos ((a.trans hi).trans (Nat.le_mul_of_pos_right _ h.pos))
  obtain ⟨V,_,l⟩ := isCompact_univ.exists_isMinOn Set.univ_nonempty
    (margin_cont d ct β symm K b (m+1)).continuousOn
  refine ⟨margin d β K b (m+1) V,margin_pos d ct β symm K b _ _,fun i U => ?_⟩
  refine (show margin d β K b (m+1) V ≤ margin d β K b (m+1) U from
    l (Set.mem_univ U)).trans ?_
  by_cases e : i < m+1
  · exact margin_le d β K b _ U i e
  have a : q d β K b i U = q d β K b m U := by
    simp only [q,response,full i (by omega) U,full m le_rfl U]
  rw [a]
  exact margin_le d β K b _ U m (Nat.lt_succ_self m)

theorem projected_lower {δ : ℝ} (dp : 0 < δ)
    (small : ∀ i (U : Field G N), δ ≤ 1 - q d β K b i U ^ 2) (j : ℕ) (U : Field G N) :
    δ^2 ≤ available d ct β symm K b j U := by
  let a := weakest d ct β symm K b (2*j+1)
  have l (k : ℕ) (V : Field G N) : δ ≤ margin d β K b k V := by
    induction k with
    | zero =>
      have e := small 0 V
      simpa only [margin] using e.trans (sub_le_self _ (sq_nonneg _))
    | succ k ih => exact le_min ih (small k V)
  let c : Obs G N := δ^2 • (1 : Obs G N)
  have r : c ≤ a*a := by
    intro V
    change δ^2 * 1 ≤ a V * a V
    rw [mul_one,← sq]
    exact pow_le_pow_left₀ dp.le (l _ V) _
  have t := project_mono d ct β (walls b 0) r
  rw [fixed d ct β (show Kept d (walls b 0) c from fun _ _ => rfl)] at t
  have a' : δ^2 * 1 ≤ available d ct β symm K b j U := t U
  rwa [mul_one] at a'

def flat (G : GaugeModel) (N : ℕ) (w : ℝ) : Obs G N := ⟨fun _ => w,continuous_const⟩

theorem flat_slow (b n : ℕ) {s : ℝ} (sp : 0 ≤ s) : slow d ct β b n (flat G N s) := by
  intro j _ U
  let z := delay (flat G N s) (j+1)
  have eq (x : Obs G N) (k : ∀ V W, x V = x W) : compress d ct β b 1 x = x := by
    have a (K : ℕ → Bool) : project d K ct β x = x := fixed d ct β (fun V W => k _ _)
    rw [compress,pow_one,Module.End.mul_apply,a,sweep,Module.End.mul_apply,a,a]
  change compress d ct β b 1 (z*z) U - z U * compress d ct β b 1 z U ≤ (s+(j:ℝ)+1)^3
  rw [eq (z*z) (fun _ _ => rfl),eq z (fun _ _ => rfl),ContinuousMap.mul_apply,sub_self]
  positivity

variable [IsProbabilityMeasure (law G N β)]
include h symm in
theorem fixed_period :
    ∃ s : ℝ, 0 < s ∧ ∀ n : ℕ, (∑ j ∈ range n, count 4 j * corr d ct β b j) ≤
      16 * s^4 * corr d ct β b 0 := by
  obtain ⟨δ,dp,small⟩ := fixed_margin d ct β h symm
  let s := 160/δ^2
  have sp : 0 < s := by unfold s; positivity
  refine ⟨s,sp,fun n => ?_⟩
  have p (j : ℕ) (_ : j < n) (U : Field G N) :
      160 ≤ (flat G N s U + (j:ℝ) + 1) * available d ct β symm K b (j+2) U := by
    have l := projected_lower d ct β symm dp small (j+2) U
    rw [show (160:ℝ) = s * δ^2 from (div_mul_cancel₀ _ (by positivity : δ^2 ≠ 0)).symm]
    exact mul_le_mul (show s ≤ s + (j:ℝ) + 1 by linarith [Nat.cast_nonneg (α := ℝ) j])
      l (sq_nonneg _) (show 0 ≤ s + (j:ℝ) + 1 by positivity)
  have ok := delay_clock d ct β symm (w := flat G N s) (fun _ => sp.le) (fun _ _ => rfl)
    (fun _ _ _ => rfl) p (flat_slow d ct β b n sp.le)
  refine (clock_bound d ct β h symm ok).trans (le_of_eq ?_)
  have e : delay (flat G N s) 0 * evolve d ct β b 0 = s^2 • evolve d ct β b 0 := by
    ext U
    simp [delay,flat]
  rw [weightedPower,e,map_smul,symmetry,map_smul,smul_eq_mul,smul_eq_mul,
    corr_pair d ct β b h.pos 0 0]
  norm_num
  ring

#print axioms fixed_margin
#print axioms projected_lower
#print axioms fixed_period
end Orbit
end ObliqueWilson.Wave
