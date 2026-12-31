import WilsonPlaneCorners

/-! All fixed separations in one statement. There is no condition
on a thermal partition or limiting Gibbs measure. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Cylinder
open Fold Wave Information Information.Junction Overlap.Two
open Response
attribute [local instance] Response.countable Response.prob
open Temporal
attribute [local instance] suCompact
open Curvature
variable {N : ℕ} [NeZero N] (L : Slab N) (β : ℝ)
open Filter

def contrastMap : C((ℝ × ℝ) × (ℝ × ℝ),ℝ) :=
  ⟨fun z => z.1.1 + z.1.2 - (z.2.1 + z.2.2),by fun_prop⟩

def source := ((corn.pair corn).pair (corn.pair corn)).post contrastMap

def twiceSource := (source.pair source).post (⟨fun z => z.1-z.2,by fun_prop⟩ : C(ℝ × ℝ,ℝ))

theorem read_source {a t : ℕ} (p : 3 ≤ a) (q : a ≤ t) (fit : t+6 < N) :
    source.uses (stripLinks N (t+6)) (mark G (Time.point (5+a))) := by
  let x := Time.point (N:=N) (5+a)
  have v : (x 2).val = 5+a := by
    simp only [x,Time.point,Pi.single_eq_same,ZMod.val_natCast,
      Nat.mod_eq_of_lt (show 5+a < N by omega)]
  have h (i j) (b : i < j) (d : 2 ≠ i) :=
    corner_read x i j b d fit (by omega) (by omega)
  exact Reader.uses.post contrastMap (((h 0 2 (by decide) (by decide)).pair
    (h 0 3 (by decide) (by decide))).pair
    ((h 1 2 (by decide) (by decide)).pair (h 1 3 (by decide) (by decide))))

theorem lags (bp : 0 < β) (w : ℝ) (t : ℕ) {ε : ℝ} (ep : 0 < ε) :
    ∀ᶠ q : ℕ in atTop, ∀ {N : ℕ} [NeZero N], (∃ H, N = 2*H ∧ 4*q+2 ≤ H) →
      ∀ a b : ℕ, 3 ≤ a → a ≤ t → 3 ≤ b → b ≤ t →
      w^2 * (corr G N β (2*a) - 2*corr G N β (a+b) + corr G N β (2*b) -
        evidence β (best ct β N a b) a b) < ε := by
  filter_upwards [eventually_ge_atTop (t+10),
    recover β bp (show 5 ≤ t+6 by omega) twiceSource w ep] with q k d
  intro N _ per a b u v s z
  obtain ⟨H,e,j⟩ := per
  let L : Slab N := ⟨5,5+H,by decide,by omega,by omega⟩
  have l : L.a = 5 := rfl
  have op : L.opposed := by simp only [L,Slab.opposed]; omega
  have pa : Ready H a := ⟨u,by omega⟩
  have pb : Ready H b := ⟨s,by omega⟩
  rw [match_loss L β e pa pb l rfl op]
  refine d ⟨H,e,j⟩ L l op (stripLinks N (t+6)) (fun _ h => (mem_filter.mp h).2) _ ?_
  have fit : t+6 < N := by omega
  exact Reader.uses.post (⟨fun z => z.1-z.2,by fun_prop⟩ : C(ℝ × ℝ,ℝ))
    ((read_source u v fit).pair (read_source s z fit))

#print axioms read_source
#print axioms lags
end ObliqueWilson.Time.Cylinder
