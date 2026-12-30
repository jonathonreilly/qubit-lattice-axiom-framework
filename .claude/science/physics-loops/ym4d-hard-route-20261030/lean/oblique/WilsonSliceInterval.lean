import WilsonSliceSmooth

/-!
Expectations of log marginal densities for consecutive time blocks.
The additive normalization is the same for every block.
-/
noncomputable section
open MeasureTheory YangMills.Wilson
namespace ObliqueWilson.Time.Information
open Fold Wave

variable {N : ℕ} [NeZero N]
open scoped Classical in
def times (N : ℕ) [NeZero N] (P : ℕ → Prop) : Region N where
  d :=
    { r := fun x => if P (x 2).val ↔ P 0 then 0 else 1
      stable := fun _ => rfl
      origin := by simp
      near := by intros; split_ifs <;> omega
      face := by intros; split_ifs <;> omega }
  k i := decide ((i = 0) ↔ P 0)

theorem at_time (P : ℕ → Prop) (x : Site N) : (times N P).has x ↔ P (x 2).val := by
  simp only [times,Region.has,decide_eq_true_eq]
  split_ifs <;> simp_all
  tauto

def block (N : ℕ) [NeZero N] (t n : ℕ) := times N fun i => t ≤ i ∧ i < t+n

theorem in_block (x : Site N) (t n : ℕ) :
    (block N t n).has x ↔ t ≤ (x 2).val ∧ (x 2).val < t+n :=
  at_time _ _

variable {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)

def J (N : ℕ) [NeZero N] (n : ℕ) := (block N 0 n).entropy ct β

theorem translated (A B : Region N) (y : Site N)
    (h : ∀ x, A.has x ↔ B.has (y+x)) : A.entropy ct β = B.entropy ct β := by
  let e : Field G N ≃ᵐ Field G N :=
    ⟨⟨move y,move (-y),fun U => by simpa using undo (-y) U,undo y⟩,
      (move_pres _).measurable,(move_pres _).measurable⟩
  have hp : MeasurePreserving e (base G N) (base G N) := move_pres _
  have f (U : Field G N) : A.density ct β (move y U) = B.density ct β U := by
    change (∫ V, weight β (A.join (move y U) V) ∂base G N) =
      ∫ V, weight β (B.join U V) ∂base G N
    rw [← hp.integral_comp' (fun V => weight β (A.join (move y U) V))]
    apply integral_congr_ae
    filter_upwards with V
    have k : A.join (move y U) (e V) = move y (B.join U V) := by
      funext x
      have r := h x
      unfold Region.has at r
      simp only [Region.join,sew,r,Fold.move]
      rfl
    rw [k,weight,weight,translate_action]
  rw [Region.entropy,Region.entropy,← translate_int y ct β (A.logD ct β)]
  simp only [Region.logD,ContinuousMap.coe_mk,f]

theorem shifted (x : Site N) {a : ℕ} (ha : a < N) :
    ((point a+x : Site N) 2).val =
      if a+(x 2).val < N then a+(x 2).val else a+(x 2).val-N := by
  rw [Pi.add_apply,point,Pi.single_eq_same,← ZMod.natCast_zmod_val (x 2),
    ← Nat.cast_add,ZMod.natCast_zmod_val,ZMod.val_natCast]
  split
  · exact Nat.mod_eq_of_lt (by omega)
  · have := (x 2).val_lt
    rw [Nat.mod_eq_sub_mod (by omega),Nat.mod_eq_of_lt (by omega)]

theorem linear {A : Region N} (t n : ℕ) (ht : t < N) (hn : t+n ≤ N)
    (ha : ∀ x, A.has x ↔ t ≤ (x 2).val ∧ (x 2).val < t+n) :
    A.entropy ct β = J ct β N n := by
  symm
  apply translated ct β _ _ (point t)
  intro x
  rw [in_block,ha,shifted x ht]
  have := (x 2).val_lt
  split <;> omega

theorem wrapped {A : Region N} (t z : ℕ) (ht : t < N) (hz : z < t)
    (ha : ∀ x, A.has x ↔ (x 2).val ≤ z ∨ t ≤ (x 2).val) :
    A.entropy ct β = J ct β N (N-t+z+1) := by
  symm
  apply translated ct β _ _ (point t)
  intro x
  rw [in_block,ha,shifted x ht]
  have := (x 2).val_lt
  split <;> omega

#print axioms translated
#print axioms linear
#print axioms wrapped
end ObliqueWilson.Time.Information
