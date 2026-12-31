import WilsonPlaneRecurse

/-! A bounded spatial patch recovers a fixed bounded-depth
observation uniformly in the outer period. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Filter
namespace ObliqueWilson.Time.LocalTrial
open Fold Wave Information Information.Junction Information.Patch Overlap.Two
open Response Cylinder
attribute [local instance] Response.countable Response.prob Cylinder.suCompact

variable (β : ℝ) (bp : 0 < β) {t k : ℕ}

theorem bottom (k : ℕ) : uniformAt β 5 k := by
  intro d R ε ep
  filter_upwards [eventually_ge_atTop d] with q a
  intro N _ size L l op fit S b f h
  have r : (window N q).reads f := by
    intro U V
    apply agrees h
    rintro ⟨x,i⟩ m
    have v : (window N q).has x := (patch_at _ _).mpr
      ⟨(b.ok _ m).2.antisymm (b.ok _ m).1,enlarge_range (b.near _ m) (by omega)⟩
    unfold Region.has at v
    simp [fetch,sew,v]
    rfl
  have z := (window N q).reads_mono (both L) (contained _ L l) r
  unfold window at r
  rw [err,Tangent.projected β L l,self_given β _ _ z,self_given β _ _ r,sub_self]
  simpa [energyOf] using ep.le

include bp

theorem all_layers (ht : 5 ≤ t) : ∀ n, uniformAt β t n := by
  induction t, ht using Nat.le_induction with
  | base => exact bottom β
  | succ t g ih =>
    intro n
    induction n with
    | zero => exact lower_depth β ih
    | succ n a => exact reduce_count β bp (by omega) a

theorem patch_cylinder (ht : 5 ≤ t) (d : ℕ) (R : Reader ℝ) (w : ℝ)
    {ε : ℝ} (ep : 0 < ε) :
    ∀ᶠ q : ℕ in atTop, ∀ {N : ℕ} [NeZero N], 2*q+3 < N →
      ∀ L : Slab N, L.a = 5 → L.opposed → t+1 < L.b →
      ∀ (S : Finset (Link N)), inRange t S → confined d S →
      ∀ f : Obs G N, R.uses S f →
        w^2 * energyOf β ((both L).given ct β f - (window N q).given ct β f) < ε := by
  have p : 0 < 2*(w^2+1) := by positivity
  filter_upwards [all_layers β bp ht (Fintype.card R.I) d R (div_pos ep p)] with q h
  intro N _ size L l op fit S b c f a
  obtain ⟨T,u,k,v⟩ := a.thin
  have y := (le_div_iff₀ p).mp (h size L l op fit T
    ⟨fun e m => b e (u m),(card_filter_le _ _).trans k,fun e m => c e (u m)⟩ f v)
  have z : w^2 * err L β q f < ε := by linarith only [err_nn L β q f,y,ep]
  rw [err,Tangent.projected β L l] at z
  exact z

#print axioms bottom
#print axioms all_layers
#print axioms patch_cylinder
end ObliqueWilson.Time.LocalTrial
