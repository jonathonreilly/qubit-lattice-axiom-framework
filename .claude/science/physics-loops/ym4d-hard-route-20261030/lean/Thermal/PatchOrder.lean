import Thermal.PatchLayer

/-! Order for the normalized transfer kernels. Pointwise domination
would give a different inequality and is not used. -/

namespace GapChain.Thermal
open Wilson Kernel
noncomputable section
variable {X Y : Type*} [TopologicalSpace X] [CompactSpace X]
    [TopologicalSpace Y] [CompactSpace Y]

theorem cone_plus {p q : PairFn X} (hp : InCone p) (hq : InCone q) : InCone (p+q) := by
  refine (isClosed_closure.preimage (show Continuous (fun k : PairFn X => p+k) by
    fun_prop)).closure_subset_iff.mpr ?_ hq
  exact fun _ h => cone_add hp h

theorem cone_dual {p : PairFn X}
    (h : ∀ M : PairFn X →L[ℝ] ℝ, (∀ q, InCone q → 0 ≤ M q) → 0 ≤ M p) : InCone p := by
  have hc : Convex ℝ {q : PairFn X | FiniteGram q} := by
    intro q hq r hr a b ha hb _
    exact FiniteGram.add (FiniteGram.smul hq ha) (FiniteGram.smul hr hb)
  unfold InCone
  by_contra hn
  obtain ⟨M,c,hp,hc'⟩ := geometric_hahn_banach_point_closed hc.closure isClosed_closure hn
  have h0 : c < 0 := by simpa using hc' 0 (subset_closure FiniteGram.zero)
  refine (not_lt_of_ge (h M ?_)) (hp.trans h0)
  intro q hq
  by_contra! hq'
  have he := hc' _ (cone_scale hq (div_pos_of_neg_of_neg h0 hq').le)
  rw [map_smul,smul_eq_mul,div_mul_cancel₀ _ hq'.ne] at he
  exact lt_irrefl c he

omit [CompactSpace X] [CompactSpace Y] in
theorem cone_map (L : PairFn X →L[ℝ] PairFn Y)
    (hL : ∀ f, ∃ g, L (gram f) = gram g) {p : PairFn X} (hp : InCone p) : InCone (L p) := by
  refine (isClosed_closure.preimage L.continuous).closure_subset_iff.mpr ?_ hp
  intro q hq
  apply subset_closure
  change FiniteGram q at hq
  change FiniteGram (L q)
  induction hq with
  | zero => rw [map_zero]; exact FiniteGram.zero
  | atom f =>
    obtain ⟨g,hg⟩ := hL f
    rw [hg]
    exact FiniteGram.atom _
  | add _ _ ih ik => rw [map_add]; exact ih.add ik

omit [CompactSpace X] [CompactSpace Y] in
theorem cone_pull (f : C(Y,X)) {p : PairFn X} (hp : InCone p) :
    InCone (p.comp (f.prodMap f)) :=
  cone_map (ContinuousMap.compCLM ℝ ℝ (f.prodMap f)) (fun g => ⟨g.comp f,rfl⟩) hp

omit [CompactSpace X] in
theorem cone_symm {p : PairFn X} (hp : InCone p) (x y : X) : p (x,y) = p (y,x) := by
  refine (isClosed_eq (continuous_eval_const (x,y) : Continuous (fun q : PairFn X => q (x,y)))
    (continuous_eval_const (y,x))).closure_subset_iff.mpr ?_ hp
  intro q hq
  change FiniteGram q at hq
  change q (x,y) = q (y,x)
  induction hq with
  | zero => rfl
  | atom f => exact mul_comm _ _
  | add _ _ h k => exact congrArg₂ (· + ·) h k

variable {R : Box} {β u : ℝ}

def normLayer (β u : ℝ) (s : Finset (Edge R)) : PairFn (Slice R) :=
  (u^(2*s.card)) • (patchTilt s ((1-u)*β) * temporal β R)

theorem normLayer_gram (hb : 0 < β) (hu : 0 < u) (s : Finset (Edge R)) :
    InCone (normLayer β u s) := by
  rw [normLayer,tilt_split]
  exact cone_scale (cone_mul (patch_gram _ hb.le) (patch_gram _ (mul_pos hu hb).le))
    (pow_pos hu _).le

theorem normLayer_order (hb : 0 < β) (hu : 0 < u) (h1 : u ≤ 1) (s : Finset (Edge R)) :
    InCone (temporal β R - normLayer β u s) := by
  refine cone_dual fun M hM => ?_
  rw [map_sub,normLayer,tilt_split,patch_split s,map_smul,smul_eq_mul]
  exact sub_nonneg.mpr ((le_inv_mul_iff₀ (pow_pos hu _)).mp
    (patch_comparison s M hM hb hu h1))

def markedBond (β u : ℝ) (s : Finset (Edge R)) :=
  sandwich (gaugeHaar R) (gaugeAction R) (halfWeight β R) (normLayer β u s)

theorem markedBond_order (hb : 0 < β) (hu : 0 < u) (h1 : u ≤ 1) (s : Finset (Edge R)) :
    InCone (markedBond β u s) ∧ InCone (transferKernel β R - markedBond β u s) := by
  let L := sandwich (gaugeHaar R) (gaugeAction R) (halfWeight β R)
  have hm (q : PairFn (Slice R)) (hq : InCone q) : InCone (L q) :=
    cone_map L (fun f => ⟨_,sandwich_gram _ _ _ f⟩) hq
  refine ⟨hm _ (normLayer_gram hb hu s),?_⟩
  rw [transferKernel_eq_sandwich,markedBond,← map_sub]
  exact hm _ (normLayer_order hb hu h1 s)

theorem markedBond_empty (R : Box) (β u : ℝ) :
    markedBond (R := R) β u ∅ = transferKernel β R := by
  have h : patchTilt (R := R) ∅ ((1-u)*β) = 1 := by
    ext ⟨x,y⟩
    simp [tilt_eval,patch_apply]
  rw [transferKernel_eq_sandwich,markedBond,normLayer,h]
  simp

#print axioms cone_plus
#print axioms cone_dual
#print axioms cone_map
#print axioms cone_pull
#print axioms cone_symm
#print axioms normLayer_gram
#print axioms normLayer_order
#print axioms markedBond_order
#print axioms markedBond_empty
end
end GapChain.Thermal
