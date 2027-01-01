import Thermal.CollarMarginal

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {o : Fin (N 0)} {E : Finset (Site N)} {r d : ℕ} {β w m : ℝ}
variable {f g : Config N → ℝ}

/-- Keep the two intervening bands. Use independent variables on
their two sides, including every link direction. -/
def bulkFill (o : Fin (N 0)) (r d : ℕ) (U : Config N) (z : Config N × Config N) : Config N :=
  fun e => if ribbonHeight o e.1 < r then z.1 e else
    if r+d < ribbonHeight o e.1 then z.2 e else U e

def bulkNear (o : Fin (N 0)) (r : ℕ) (U X : Config N) : Config N :=
  fun e => if ribbonHeight o e.1 < r then X e else U e

def bulkFar (o : Fin (N 0)) (s : ℕ) (U X : Config N) : Config N :=
  fun e => if s < ribbonHeight o e.1 then X e else U e

def bulkReads (P : Site N → Prop) (f : Config N → ℝ) :=
  ∀ V W : Config N, (∀ e : Link N, P e.1 → V e = W e) → f V = f W

theorem bulk_fill_cont (o : Fin (N 0)) (r d : ℕ) :
    Continuous (Function.uncurry (bulkFill o r d)) := by
  refine continuous_pi fun e => ?_
  simp only [Function.uncurry,bulkFill]
  split
  · exact (continuous_apply _).comp (continuous_fst.comp continuous_snd)
  split
  · exact (continuous_apply _).comp (continuous_snd.comp continuous_snd)
  exact (continuous_apply _).comp continuous_fst

theorem bulk_near_cont (o : Fin (N 0)) (r : ℕ) (U : Config N) :
    Continuous (bulkNear o r U) := by
  refine continuous_pi fun e => ?_
  unfold bulkNear
  split
  · exact continuous_apply _
  exact continuous_const

theorem bulk_far_cont (o : Fin (N 0)) (s : ℕ) (U : Config N) :
    Continuous (bulkFar o s U) := by
  refine continuous_pi fun e => ?_
  unfold bulkFar
  split
  · exact continuous_apply _
  exact continuous_const

theorem bulk_four (o : Fin (N 0)) (r d : ℕ) (E : Finset (Site N))
    (U X Y : Config N) :
    let V := bulkNear o r U X
    let W := bulkFar o (r+d) U Y
    let T := bulkFill o r d U (X,Y)
    collarAgrees E (fun x => r ≤ ribbonHeight o x) U V ∧
    collarAgrees E (fun x => ribbonHeight o x ≤ r+d) U W ∧
    collarAgrees E (fun x => ribbonHeight o x ≤ r+d) V T ∧
    collarAgrees E (fun x => r ≤ ribbonHeight o x) W T := by
  dsimp only
  refine ⟨fun e h _ => ?_, fun e h _ => ?_, fun e h _ => ?_, fun e h _ => ?_⟩
  · simp [bulkNear,not_lt.mpr h]
  · simp [bulkFar,not_lt.mpr h]
  · simp [bulkNear,bulkFill,not_lt.mpr h]
  · simp [bulkFar,bulkFill,not_lt.mpr h]

theorem bulk_inner (hf : bulkReads (fun x => ribbonHeight o x ≤ r) f)
    (U X Y Z : Config N) :
    f (refit E (bulkFill o r d U (X,Y)) Z) = f (refit E (bulkNear o r U X) Z) := by
  apply hf
  intro e he
  simp [refit,bulkFill,bulkNear,not_lt.mpr (he.trans (Nat.le_add_right r d))]

theorem bulk_outer (hg : bulkReads (fun x => r+d ≤ ribbonHeight o x) g)
    (U X Y Z : Config N) :
    g (refit E (bulkFill o r d U (X,Y)) Z) = g (refit E (bulkFar o (r+d) U Y) Z) := by
  apply hg
  intro e he
  simp [refit,bulkFill,bulkFar,not_lt.mpr ((Nat.le_add_right r d).trans he)]

#print axioms bulk_fill_cont
#print axioms bulk_near_cont
#print axioms bulk_far_cont
#print axioms bulk_four
#print axioms bulk_inner
#print axioms bulk_outer
end
end GapChain.Thermal
