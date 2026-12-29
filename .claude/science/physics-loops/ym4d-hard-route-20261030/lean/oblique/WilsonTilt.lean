import WilsonResistance

/-!
An invariant multiplier may depend on both parities of walls.
Pairings with a tilted test are computed before estimating its size.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Wave
open Fold
variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (d : Depth N) (ct : Continuous G.normalizedRealTrace) (β : ℝ)
  {K : ℕ → Bool} {b : ℕ}

structure Stable (d : Depth N) (K : ℕ → Bool) (b : ℕ) (a : Obs G N) : Prop where
  kept : Kept d K a
  fix : ∀ (j : ℕ) U, a (flip d (j*b) U) = a U

omit [NeZero N] [SecondCountableTopology G.Carrier] in
theorem Stable.mul {d : Depth N} {a z : Obs G N} (ha : Stable d K b a) (hz : Stable d K b z) :
    Stable d K b (a*z) where
  kept U V := by simp only [ContinuousMap.mul_apply,ha.kept U V,hz.kept U V]
  fix j U := by simp only [ContinuousMap.mul_apply,ha.fix,hz.fix]

theorem slide (μ : Measure (Field G N)) [IsFiniteMeasure μ] (a x y : Obs G N) :
    test μ x (a*y) = test μ (a*x) y := by
  change (∫ U, a U * y U * x U ∂μ) = ∫ U, y U * (a U * x U) ∂μ
  apply integral_congr_ae
  filter_upwards with U
  ring

variable [IsProbabilityMeasure (law G N β)] (h : Grid K b)
  {f a : Obs G N} (hf : Kept d (walls b 0) f) (ha : Stable d K b a)
include h hf ha

theorem tilted_send {g : Obs G N} (hg : Kept d K g) (l : ℕ) :
    test (law G N β) (a*g) (send d ct β K b f l) =
    ∫ U, f U * (a U * g (flip d (l*b) U)) ∂law G N β := by
  have k : Kept d K (a*g : Obs G N) := by
    intro U V
    simp only [ContinuousMap.mul_apply,ha.kept U V,hg U V]
  rw [send,move_test d ct β K (h.keep l) (Kept.mono d hf (h.sub 0)) k]
  simp only [ContinuousMap.mul_apply,ha.fix]

theorem tilted_zero (j : ℕ) {g : Obs G N} (hg : Kept d K g)
    (eq : ∀ U, g (flip d ((2*j+1)*b) U) = g (flip d (2*j*b) U)) :
    test (law G N β) (a*g) (edge d ct β K b f j) = 0 := by
  rw [edge,map_sub,tilted_send d ct β h hf ha hg,tilted_send d ct β h hf ha hg]
  simp only [eq,sub_self]

theorem tilted_base (j : ℕ) :
    test (law G N β) (a*f) (edge d ct β K b f j) = 0 :=
  tilted_zero d ct β h hf ha j (Kept.mono d hf (h.sub 0))
    (same_flips d b h.pos hf (fun _ => by omega))

theorem tilted_odd (symm : SymmTrace G) (odd : ∀ U, f (turn U) = -f U)
    (n : ℕ) (g : Obs G N) (hg : Kept d (walls b 1) g)
    (near : inside d ((2*n+1)*b) g) :
    test (law G N β) (a*g) (flow d ct β K b f (n+1)) = 0 := by
  let μ := law G N β
  let t := send d ct β K b f
  let L := test μ (a*g)
  have k := Kept.mono d hg (h.sub 1)
  have step (i : ℕ) : L (flow d ct β K b f (i+1)) = L f + L (t (2*i+1)) := by
    induction i with
    | zero =>
      have e : L (t 0) = L f := by
        unfold L t
        rw [tilted_send d ct β h hf ha k]
        simp only [first_odd d hg h.pos]
        rfl
      simp only [flow,Nat.zero_add,sum_range_one,edge,mul_zero,map_add,map_smul,map_sub,smul_eq_mul]
      change 2 * L f + (L (t 1) - L (t 0)) = _
      rw [e]
      ring
    | succ i ih =>
      have e : L (t (2*(i+1))) = L (t (2*i+1)) := by
        unfold L t
        rw [tilted_send d ct β h hf ha k,tilted_send d ct β h hf ha k]
        simp only [same_flips d b h.pos (j := 2*(i+1)) (k := 2*i+1) hg (fun _ => by omega)]
      rw [flow,sum_range_succ,← add_assoc,← flow,map_add,ih,edge,map_sub,e]
      ring
  let m := univ.sup d.r
  have big (x : Site N) : d.r x ≤ (2*m+1)*b := by
    have l : d.r x ≤ m := le_sup (f := d.r) (mem_univ x)
    exact (show d.r x ≤ 2*m+1 by omega).trans (Nat.le_mul_of_pos_right _ h.pos)
  have e : L (t (2*n+1)) = L (t (2*m+1)) := by
    unfold L t
    rw [tilted_send d ct β h hf ha k,tilted_send d ct β h hf ha k]
    apply integral_congr_ae
    filter_upwards with U
    congr 2
    apply near
    intro x hx
    rw [Fold.flip,if_pos hx,Fold.flip,if_pos (big x)]
  have r : t (2*m+1) = -f := all_turn d ct β symm K _ (h.keep _) big f odd
  change L _ = 0
  rw [step,e,r,map_neg,add_neg_cancel]

#print axioms tilted_odd
#print axioms tilted_base
end ObliqueWilson.Wave
