import WilsonRoute
import WilsonCurrent

/-!
Pair the cut differences with the odd tests in the other order
to obtain a telescoping sum. At the last cut the whole lattice
has been reflected.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Wave
open Fold
variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (d : Depth N) (ct : Continuous G.normalizedRealTrace) (β : ℝ)
  [IsProbabilityMeasure (law G N β)] {K : ℕ → Bool} {b : ℕ}

omit [NeZero N] [SecondCountableTopology G.Carrier] [IsProbabilityMeasure (law G N β)] in
theorem first_odd {g : Obs G N} (hg : Kept d (walls b 1) g) (bp : 0 < b) (U : Field G N) :
    g (flip d (0*b) U) = g U := by
  rw [← hg (flip d (0*b) U) U]
  congr 1
  funext x
  by_cases h : walls b 1 (d.r x)
  · classical
    obtain ⟨l,hl⟩ := of_decide_eq_true (p := ∃ l : ℕ, d.r x = (1+2*l)*b) h
    have a : ¬ d.r x ≤ 0*b := by rw [hl,mul_le_mul_iff_of_pos_right bp]; omega
    simp only [sew,Fold.flip,h,a,↓reduceIte]
  · simp [sew,h]

omit [IsProbabilityMeasure (law G N β)] in
theorem all_turn (symm : SymmTrace G) (K : ℕ → Bool) (i : ℕ)
    (hi : K i) (big : ∀ x, d.r x ≤ i) (f : Obs G N)
    (odd : ∀ U, f (turn U) = -f U) :
    move d ct β K i f = -f := by
  have full : flip (G := G) d i = turn := by
    funext U x
    exact if_pos (big x)
  have w (U : Field G N) : weight β (turn U) = weight β U := by
    have e := action_block symm (turn U)
    have p (q : Face N) : block (turn U) q = block U q := by
      rw [block,turn_turn,block,add_comm]
    simp_rw [p] at e
    have a : action G (turn U) = action G U := by linarith only [e,action_block symm U]
    rw [weight,weight,a]
  ext U
  let m := marginal d K (weight (G := G) β)
  have me : m (flip d i U) = m U := by
    have hp := flip_pres (G := G) d i
    let e : Field G N ≃ᵐ Field G N :=
      ⟨⟨flip d i,flip d i,Fold.flip_flip d i,Fold.flip_flip d i⟩,hp.measurable,hp.measurable⟩
    have he : MeasurePreserving e (base G N) (base G N) := hp
    unfold m marginal
    rw [← he.integral_comp' (fun V => weight β (sew d K (flip d i U) V))]
    apply integral_congr_ae
    filter_upwards with V
    have h := commute_sew d K i U V
    rw [Fold.shift,if_pos hi] at h
    change weight β (sew d K (flip d i U) (flip d i V)) = _
    rw [← h,full,w]
  have p : 0 < m U := marginal_pos d K (weight_cont ct β) (fun _ => Real.exp_pos _) U
  change m (flip d i U) / m U * f (flip d i U) = - f U
  rw [me,div_self p.ne',one_mul,full,odd]

variable (h : Grid K b) {f : Obs G N} (hf : Kept d (walls b 0) f)
include h hf

theorem flow_even (n : ℕ) (g : Obs G N) (hg : Kept d (walls b 0) g) :
    test (law G N β) g (flow d ct β K b f n) = 2 * test (law G N β) g f := by
  rw [flow,map_add,map_smul,map_sum,smul_eq_mul]
  rw [sum_eq_zero (fun j _ => edge_even d ct β h hf j hg),add_zero]

theorem walk_odd (n : ℕ) (g : Obs G N) (hg : Kept d (walls b 1) g) :
    test (law G N β) g (flow d ct β K b f (n+1)) =
      test (law G N β) g f + test (law G N β) g (send d ct β K b f (2*n+1)) := by
  have k := Kept.mono d hf (h.sub 0)
  have l := Kept.mono d hg (h.sub 1)
  let μ := law G N β
  let t := send d ct β K b f
  induction n with
  | zero =>
    have e : test μ g (t 0) = test μ g f := by
      rw [show t 0 = move d ct β K (0*b) f from rfl,move_test d ct β K (h.keep 0) k l]
      simp only [first_odd d hg h.pos]
      rfl
    simp only [flow,Nat.zero_add,sum_range_one,edge,mul_zero,map_add,map_smul,map_sub,smul_eq_mul]
    change 2 * test μ g f + (test μ g (t 1) - test μ g (t 0)) = _
    rw [e]
    ring
  | succ n ih =>
    have e : test μ g (t (2*(n+1))) = test μ g (t (2*n+1)) := by
      unfold t send
      rw [move_test d ct β K (h.keep _) k l,move_test d ct β K (h.keep _) k l]
      simp only [same_flips d b h.pos (j := 2*(n+1)) (k := 2*n+1) hg (fun _ => by omega)]
    rw [flow,sum_range_succ,← add_assoc,← flow,map_add,ih,edge,map_sub,e]
    ring

theorem flow_odd (symm : SymmTrace G) (odd : ∀ U, f (turn U) = -f U)
    (n : ℕ) (big : ∀ x, d.r x ≤ (2*n+1)*b)
    (g : Obs G N) (hg : Kept d (walls b 1) g) :
    test (law G N β) g (flow d ct β K b f (n+1)) = 0 := by
  rw [walk_odd d ct β h hf n g hg,send,all_turn d ct β symm K _ (h.keep _) big f odd,
    map_neg,add_neg_cancel]

/-- The path can end as soon as it covers the odd test. -/
theorem local_odd (symm : SymmTrace G) (odd : ∀ U, f (turn U) = -f U)
    (n : ℕ) (g : Obs G N) (hg : Kept d (walls b 1) g)
    (near : inside d ((2*n+1)*b) g) :
    test (law G N β) g (flow d ct β K b f (n+1)) = 0 := by
  let m := univ.sup d.r
  have big (x : Site N) : d.r x ≤ (2*m+1)*b := by
    have a : d.r x ≤ m := le_sup (f := d.r) (mem_univ x)
    exact (show d.r x ≤ 2*m+1 by omega).trans (Nat.le_mul_of_pos_right _ h.pos)
  have e (U : Field G N) :
      g (flip d ((2*n+1)*b) U) = g (flip d ((2*m+1)*b) U) := by
    apply near
    intro x hx
    rw [Fold.flip,if_pos hx,Fold.flip,if_pos (big x)]
  have k := Kept.mono d hf (h.sub 0)
  have l := Kept.mono d hg (h.sub 1)
  have a := flow_odd d ct β h hf symm odd m big g hg
  rw [walk_odd d ct β h hf _ g hg,send,move_test d ct β K (h.keep _) k l] at a ⊢
  simp_rw [e]
  exact a

#print axioms local_odd
#print axioms flow_even
#print axioms flow_odd
end ObliqueWilson.Wave
