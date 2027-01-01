import StapleWindow

/-! Resampling just the central plane. Compare the Wilson
weight at two choices of its outgoing links, fixing the rest. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple
open Fold Wave Information Response Columns Shear
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}
namespace Strip
variable {s j : ℕ} {H : Finset ℕ} {q : ℝ}
open ObliqueWilson.Local

def rest (N : ℕ) [NeZero N] (j : ℕ) := times N (· ≠ j)

theorem off (x : Site N) (j : ℕ) :
    (rest N j).has x ↔ (x 2).val ≠ j := at_time _ _

theorem area (N : ℕ) [NeZero N] (j : ℕ) :
    (univ.filter fun x : Site N => (x 2).val = j).card ≤ N^3 := by
  let m : Site N → Fin 3 → ZMod N := fun x => ![x 0,x 1,x 3]
  have e : (univ.filter fun x : Site N => (x 2).val = j).card ≤
      (univ : Finset (Fin 3 → ZMod N)).card := by
    apply card_le_card_of_injOn m (fun x _ => mem_univ _)
    intro x hx y hy a
    have b := ZMod.val_injective N (((mem_filter.mp hx).2).trans (mem_filter.mp hy).2.symm)
    funext i
    fin_cases i
    · exact congrFun a 0
    · exact congrFun a 1
    · exact b
    · exact congrFun a 2
  simpa [ZMod.card] using e

theorem change_plane (j : ℕ) (U V W : Field G N) :
    let A := rest N j
    |action G (A.join U V) - action G (A.join U W)| ≤ 160 * (N:ℝ)^3 := by
  let A := rest N j
  let c (i : Site N) : ℝ := if (i 2).val = j then 160 else 0
  have h : Osc (fun T => action G (A.join U T)) c := by
    refine ⟨fun _ => by unfold c; split <;> norm_num,?_⟩
    intro i X Y a
    have r (x) (v : x ≠ i) : A.join U X x = A.join U Y x := by
      simp only [Region.join,sew,a x v]
    unfold c
    split
    · have k : put i (A.join U X) (A.join U Y) = A.join U Y := by
        funext x
        by_cases e : x = i
        · simp [put,e]
        simp [put,e,r x e]
      have z := delta_max (su_bound 2 (by decide)) i (A.join U X) (A.join U Y)
      rwa [delta,k] at z
    next v =>
      have b : A.has i := (off _ _).mpr v
      unfold Region.has at b
      have k : A.join U X = A.join U Y := by
        funext x
        by_cases e : x = i
        · subst x
          simp [Region.join,sew,b]
        exact r x e
      rw [k,sub_self,abs_zero]
  refine le_trans (h.total V W) ?_
  unfold c
  rw [← sum_filter,sum_const,nsmul_eq_mul,mul_comm]
  exact mul_le_mul_of_nonneg_left (by exact_mod_cast area N j) (by norm_num)

def fraction (N : ℕ) := Real.exp (-(160 * |β| * (N:ℝ)^3))

theorem floor (j : ℕ) (U V : Field G N) :
    let A := rest N j
    fraction β N * A.density ct β U ≤ weight β (A.join U V) := by
  let A := rest N j
  have e (W : Field G N) :
      fraction β N * weight β (A.join U W) ≤ weight β (A.join U V) := by
    have z := mul_le_mul_of_nonneg_left (change_plane j U V W) (abs_nonneg β)
    rw [← abs_mul,abs_le] at z
    rw [fraction,weight,weight,← Real.exp_add,Real.exp_le_exp]
    linarith only [z.2]
  have k : Continuous (fun W => weight β (A.join U W)) :=
    (weight_cont ct β).comp ((sew_cont A.d A.k).comp (continuous_const.prodMk continuous_id))
  have t := integral_mono ((integrable (base G N) k).const_mul (fraction β N))
    (integrable_const _) e
  rw [integral_const_mul,integral_const,probReal_univ,one_smul] at t
  exact t

#print axioms area
#print axioms change_plane
#print axioms floor
end Strip
end ObliqueWilson.Time.Staple
