import WilsonPlaneHalves

/-!
The half-period projection and the aligned prediction have equal
pairings with every test on the forward block. Both read that block.
-/
noncomputable section
open MeasureTheory YangMills.Wilson
namespace ObliqueWilson.Time.Curvature
open Fold Wave Information

variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)
variable {a b t H' : ℕ}

def pastMark (N : ℕ) (a : ℕ) : Obs G N := ⟨mark G (-point a),mark_cont ct _⟩
def difference (N : ℕ) (a b : ℕ) := pastMark ct N a - pastMark ct N b

omit [SecondCountableTopology G.Carrier] in
theorem mark_before (l : 5 ≤ a) (u : a+2 ≤ t) (fit : t+3 ≤ N) :
    (before N t).reads (pastMark ct N a) := by
  let L : Slab N := ⟨N-t,N-3,by omega,by omega,by omega⟩
  have e : (-(point a : Site N) 2).val = N-a := by
    rw [point,Pi.single_eq_same,show -(a:ZMod N) = ↑(N-a) by simp [Nat.cast_sub (by omega : a ≤ N)],
      ZMod.val_natCast,Nat.mod_eq_of_lt (by omega)]
  have h : 5 ≤ L.depth.r (-point a) :=
    L.far _ (by rw [Pi.neg_apply,e]; simp only [L]; omega)
      (by rw [Pi.neg_apply,e]; simp only [L]; omega)
  have s : L.closed.sub (before N t) := by
    intro x hx
    rw [Slab.in_closed] at hx
    exact (at_time _ _).mpr (Or.inr hx.1)
  apply L.closed.reads_mono _ s
  apply mark_keep L.depth (tailMask 3)
  intro i e _
  simp only [tailMask,decide_eq_true_eq]
  omega

omit [NeZero N] [SecondCountableTopology G.Carrier] in
theorem uniform (tr : ∀ g, |G.normalizedRealTrace g| ≤ 1) (U : Field G N) :
    |difference ct N a b U| ≤ 8 := by
  change |mark G (-point a) U - mark G (-point b) U| ≤ 8
  apply (abs_sub _ _).trans
  linarith only [Local.mark_max tr (-point a) U,Local.mark_max tr (-point b) U]

variable (per : N = 2*H') (x : Ready H' a) (y : Ready H' b)

omit [SecondCountableTopology G.Carrier] in
theorem shift_future {g : Obs G N} (h : (future N H').reads g) :
    Kept (cut per x).depth (tailMask 3) (fun U => g (move (point a) U)) := by
  intro U V
  apply Band.same_kept _ h
  intro z hz
  have u := (in_future _ _).mp hz
  unfold Ready at x
  have e : 3 ≤ (cut per x).depth.r (point a + z) := by
    rw [Slab.exterior,Information.shifted z (by omega : a < N),if_pos (by omega)]
    simp only [cut]
    omega
  simp [Fold.move,sew,tailMask,e]

theorem aligned_future : (future N H').reads (aligned per x ct β) := by
  intro U V
  apply predict_layer (cut per x).depth ct β (by decide)
  intro z hz
  rw [Slab.wall] at hz
  simp only [cut] at hz
  have i : (future N H').has (-point a+z) := by
    rw [in_future,Pi.add_apply,Pi.neg_apply,point,Pi.single_eq_same,
      ← ZMod.natCast_zmod_val (z 2)]
    rcases hz with h|h
    · simp [h]
    · rw [h,Nat.cast_add,show -(a:ZMod N)+(↑H'+↑a)=↑H' by abel,ZMod.val_natCast,
        Nat.mod_eq_of_lt (by unfold Ready at x; omega)]
  simp [Fold.move,sew,show (future N H').k _ = true from i]

variable [IsProbabilityMeasure (law G N β)]

include per x in
theorem aligned_test {g : Obs G N} (h : (future N H').reads g) :
    test (law G N β) g (aligned per x ct β) = test (law G N β) g (pastMark ct N a) := by
  change (∫ U, aligned per x ct β U * g U ∂law G N β) = ∫ U, mark G (-point a) U * g U ∂law G N β
  rw [← translate_int (point a) ct β (fun U => aligned per x ct β U * g U),
    ← translate_int (point a) ct β (fun U => mark G (-point a) U * g U)]
  have k (U : Field G N) : move (-point a) (move (point a) U) = U := by
    simpa using undo (-point a) U
  simp only [aligned,ContinuousMap.coe_mk,k,translate_mark,add_neg_cancel]
  exact (test_prediction (cut per x).depth ct β 3 (g.continuous.comp (move_cont _))
    (shift_future per x h)).symm

include per x y in
theorem aligned_norm (s : SymmTrace G) (cy : Cyclic G) :
    energyOf β (ahead ct β H' (difference ct N a b)) =
      corr G N β (2*a) - 2*corr G N β (a+b) + corr G N β (2*b) := by
  let μ := law G N β
  let v := aligned per x ct β
  let u := aligned per y ct β
  let f := ahead ct β H' (difference ct N a b)
  have k (g : Obs G N) (hg : (future N H').reads g) :
      test μ g f = test μ g (v-u) := by
    rw [show test μ g f = _ from project_test _ _ ct β (difference ct N a b) _ hg,
      map_sub,aligned_test ct β per x hg,aligned_test ct β per y hg,difference,map_sub]
  have h : (future N H').reads (v-u) :=
    Diagram.sub_reads (aligned_future ct β per x) (aligned_future ct β per y)
  change test μ f f = _
  rw [k f (project_kept _ _ _ _ _),symmetry,k (v-u) h,
    map_sub,symmetry μ (v-u) v,symmetry μ (v-u) u,map_sub,map_sub,symmetry μ u v]
  simp only [μ,v,u,gram per _ _ ct β s cy,corr,two_mul]
  ring

#print axioms mark_before
#print axioms uniform
#print axioms aligned_future
#print axioms aligned_test
#print axioms aligned_norm
end ObliqueWilson.Time.Curvature
