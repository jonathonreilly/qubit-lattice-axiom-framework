import WilsonPlaneCompose

/-! Products of rotations approximate the transformed path on
the near plane alone. The cost depends on the number of moved
sites, with no separation or diameter dependence. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Information.Junction
open Fold Wave Split Strip

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)

abbrev Letter (G : GaugeModel) (N : ℕ) :=
  {x : Site N // (x 2).val = 5} × (Fin 4 → G.Carrier)

def transform (w : List (Letter G N)) (U : Field G N) :=
  w.foldl (fun V p => changeLinks p.2 p.1.val V) U

variable (L : Slab N)

def result : List (Letter G N) → Obs G N
  | [] => 1
  | p::w => act ct β L p.2 p.1.val (result w)

def estimate : List (Letter G N) → Obs G N
  | [] => 1
  | p::w => step ct β L p.2 p.1.val (estimate w)

theorem ratio_eq (w : List (Letter G N)) (U : Field G N) :
    result ct β L w U = path L.depth β ct true (transform w U) / path L.depth β ct true U := by
  induction w generalizing U with
  | nil => exact (div_self (path_pos L.depth β ct true U).ne').symm
  | cons p w ih =>
    let f := path L.depth β ct true
    let V := changeLinks p.2 p.1.val U
    change f V / f U * result ct β L w V = f (transform w V) / f U
    rw [ih]
    rw [mul_comm]
    exact div_mul_div_cancel₀ (path_pos L.depth β ct true V).ne'

theorem result_kept (w : List (Letter G N)) : (both L).reads (result ct β L w) := by
  induction w with
  | nil => intro _ _; rfl
  | cons p w ih => exact keep_act ct β L p.2 p.1.val ih

theorem estimate_kept (w : List (Letter G N)) : (one N 5).reads (estimate ct β L w) := by
  induction w with
  | nil => intro _ _; rfl
  | cons p w ih => exact step_read ct β L p.2 p.1.val ih

variable (l : L.a = 5) (op : L.opposed) (s : SymmTrace G) (cy : Cyclic G)
  (tr : ∀ a, |G.normalizedRealTrace a| ≤ 1)

include l op s cy in
theorem norm_result (w : List (Letter G N)) :
    energyOf β (result ct β L w) = 1 := by
  let := probability (N:=N) G ct β
  induction w with
  | nil => simp [result,energyOf]
  | cons p w ih =>
    have h : (both L).has p.1.val := (at_both _ _).mpr (Or.inl (p.1.property.trans l.symm))
    rw [result,isometry ct β L p.2 p.1.val h op s cy _ (result_kept ct β L w),ih]

include l op s cy tr

theorem sup_estimate (w : List (Letter G N)) (U : Field G N) :
    |estimate ct β L w U| ≤ cost β ^ w.length := by
  induction w generalizing U with
  | nil => simp [estimate]
  | cons p w ih =>
    rw [estimate,List.length_cons,pow_succ']
    exact step_le ct β L p.2 p.1.val l op s cy p.1.property tr _ ih U

def err (w : List (Letter G N)) := energyOf β (result ct β L w - estimate ct β L w)

theorem word (w : List (Letter G N)) {d : ℝ} (dp : 0 ≤ d)
    (bd : ∀ r, errorAt ct β r N 2 ≤ d) :
    err ct β L w ≤ (4*cost β ^ 2)^w.length * d := by
  induction w with
  | nil => simpa [err,result,estimate,energyOf] using dp
  | cons p w ih =>
    have a := add_move ct β L p.2 p.1.val l op s cy p.1.property _ _
      (result_kept ct β L w) (estimate_kept ct β L w) (sup_estimate ct β L l op s cy tr w)
    rw [identify ct β p.2 p.1.val s cy L l op p.1.property] at a
    refine a.trans ?_
    let v := (4 * cost β ^ 2)^w.length
    have b : (cost β ^ w.length)^2 ≤ v := by
      rw [← pow_mul,Nat.mul_comm,pow_mul]
      exact pow_le_pow_left₀ (sq_nonneg _) (by linarith [sq_nonneg (cost β)]) _
    have k := mul_le_mul_of_nonneg_left (bd p.2) (sq_nonneg (cost β ^ w.length))
    have j := k.trans (mul_le_mul_of_nonneg_right b dp)
    have c : 1 ≤ cost β ^ 2 := one_le_pow₀ (cost_ge β)
    have e := mul_le_mul_of_nonneg_right c
      (show 0 ≤ v*d by unfold v; positivity)
    rw [List.length_cons,pow_succ (4*cost β^2)]
    change 2*err ct β L w + _ ≤ _
    unfold v at *
    linarith only [ih,j,e]

#print axioms ratio_eq
#print axioms estimate_kept
#print axioms norm_result
#print axioms word
end ObliqueWilson.Time.Information.Junction
