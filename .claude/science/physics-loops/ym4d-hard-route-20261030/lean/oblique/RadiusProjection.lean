import RadiusLoss
import WilsonPlaneClamp

/-! Pass from errors of binary decisions to the variance seen
on a second region. The reference region is common to both. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

variable {A B H : Region N} {K δ : ℝ}

theorem projection (h : Cuts β A B H K δ) (p : 1 ≤ K)
    (ha : H.sub A) (hb : H.sub B) (r : A.reads f) (b : ∀ U, |f U| ≤ 2) :
    Q β (B.given ct β f) - Q β (H.given ct β f) - 128*δ ≤
      Binary.factor K * (Q β f - Q β (H.given ct β f) - 128*δ) := by
  let z := H.given ct β f
  let v := B.given ct β f
  have hz : H.reads z := project_kept _ _ _ _ _
  have l := H.reads_mono _ ha hz
  have u := H.reads_mono _ hb hz
  have hv : B.reads v := project_kept _ _ _ _ _
  have hx : A.reads (f-z) := by
    intro U V
    simp only [ContinuousMap.sub_apply,r U V,l U V]
  have hy : B.reads (v-z) := by
    intro U V
    simp only [ContinuousMap.sub_apply,hv U V,u U V]
  have zero : H.given ct β (f-z) = 0 := by
    rw [map_sub,show H.given ct β z = z from Wave.fixed _ _ _ hz]
    exact sub_self _
  have eq : B.given ct β (f-z) = v-z := by
    rw [map_sub,show B.given ct β z = z from Wave.fixed _ _ _ u]
  have t : Q β (v-z) ≤ Q β (f-z) := by rw [← eq]; exact Strip.ceiling _ _ _
  have bz := Information.Junction.given_abs ct β H f b
  have bv := Information.Junction.given_abs ct β B f b
  have bd (g : Obs G N) (a : ∀ U, |g U| ≤ 2) (U) : |(g-z) U| ≤ 4 := by
    rw [ContinuousMap.sub_apply]
    exact (abs_sub _ _).trans ((add_le_add (a U) (bz U)).trans (by norm_num))
  have s := Radius.loss β h (by linarith only [p]) hx hy (bd _ b) (bd _ bv) zero t
  have e : Q β (f-z) = Q β f - Q β z :=
    difference β f z (project_test _ _ _ _ f _ hz).symm
  have j : Q β (f-v) = Q β f - Q β v :=
    difference β f v (project_test _ _ _ _ f _ hv).symm
  rw [sub_sub_sub_cancel_right,e,j] at s
  have k : 0 < K := by linarith only [p]
  change Q β v - Q β z - 128*δ ≤ Binary.factor K * (Q β f - Q β z - 128*δ)
  rw [Binary.factor,sub_mul,one_mul,one_div,inv_mul_eq_div]
  have c := (div_le_iff₀ (by positivity : 0 < 16*K^2)).mpr
    (show Q β f - Q β z - 128*δ ≤ (Q β f - Q β v) * (16*K^2) by linarith only [s])
  linarith only [c]

theorem transport {A' B' H' : Region N} {y : Site N}
    (a : Triple.carries y A A') (b : Triple.carries y B B') (t : Triple.carries y H H')
    (h : Cuts β A B H K δ) : Cuts β A' B' H' K δ := by
  intro x z r u i
  obtain ⟨g,l,v⟩ := h _ _ (Triple.move_reads (Triple.undo_carries a) r)
    (Triple.move_reads (Triple.undo_carries b) u) i
  refine ⟨tr y g,Triple.move_reads t l,?_⟩
  rw [Triple.same_error β (-y) x z] at v
  rw [← Triple.same_error β (-y) x (tr y g),← tr_add,neg_add_cancel,tr_zero]
  exact v

#print axioms projection
#print axioms transport
end ObliqueWilson.Time.Staple.Radius
