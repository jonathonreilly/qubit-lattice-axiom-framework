import WilsonPlaneIntegrate

/-! Integrate out the last time link without changing a prediction. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Cylinder
open Fold Wave Information Information.Junction Overlap.Two
open Response
attribute [local instance] Response.countable Response.prob
open Temporal
attribute [local instance] suCompact

attribute [local instance] unitHaar
variable {N : ℕ} [NeZero N] {S : Finset (Link N)} {R : Reader ℝ} {f : Obs G N}
  (B : Region N) (β : ℝ) (x : Site N)

theorem average_keep (a : R.uses S f) (last : ∀ y ∈ S, (y.1 2).val ≤ (x 2).val)
    (fit : (x 2).val+1 < N)
    (fix : ∀ y, B.has y → ((y 2).val+1 < (x 2).val+1 ∨ (x 2).val+1 < (y 2).val) ∧
      (y 2).val+1 < N) (g : Field G N → C(SU,ℝ)) (c : Continuous g)
    (e : ∀ U y, g U y = f (replace (x,2) U y)) :
    B.given ct β f = B.given ct β (⟨fun U => meanLink (g U),meanLink.continuous.comp c⟩) := by
  ext U
  let Y := B.join (G:=G) U
  let d := fun V => weight β (Y V)
  let F := fun (V : Field G N) (r : G.Carrier) => d V * g (Y V) (Y V x 2 * r)
  have j : Continuous Y := (sew_cont B.d B.k).comp (continuous_const.prodMk continuous_id)
  have b : Continuous (Function.uncurry F) := by
    have l : Continuous (fun p : Field G N × G.Carrier => g (Y p.1)) :=
      (c.comp j).comp continuous_fst
    have v : Continuous (fun p : Field G N × G.Carrier => (Y p.1 x 2 * p.2 : SU)) :=
      (((continuous_apply 2).comp ((continuous_apply x).comp (j.comp continuous_fst))).mul
        continuous_snd)
    exact ((weight_cont ct β).comp (j.comp continuous_fst)).mul
      (continuous_eval.comp (l.prodMk v))
  have z (r : G.Carrier) : (∫ V, F V r ∂base G N) =
      ∫ V, d V * f (Y V) ∂base G N := by
    refine Eq.trans ?_ (off_links B β U (atTip x r)
      (fun y h => over_fixed x r fit y (fix y h).1 (fix y h).2) f)
    apply integral_congr_ae
    filter_upwards with V
    exact congrArg (d V * ·) ((e _ _).trans (over_read x r fit a last (Y V)).symm)
  have k (V) : (∫ r, F V r ∂haar G) = d V * meanLink (g (Y V)) := by
    let : (haar G).IsMulLeftInvariant := by unfold haar; infer_instance
    unfold F
    rw [integral_const_mul]
    exact congrArg (d V * ·) (integral_mul_left_eq_self (μ:=haar G)
      (fun t : G.Carrier => g (Y V) t) (Y V x 2))
  have q := integral_integral_swap (μ:=base G N) (ν:=haar G) (f:=F)
    (b.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _))
  simp only [k,z,integral_const,probReal_univ,one_smul] at q
  exact congrArg (· / B.density ct β U) q.symm

#print axioms average_keep
end ObliqueWilson.Time.Cylinder
