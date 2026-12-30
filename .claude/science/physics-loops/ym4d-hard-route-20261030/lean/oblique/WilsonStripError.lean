import WilsonFront

/-!
A two-layer response minimizes weighted squared error over all
odd functions that avoid the open strip. The weight can use
either side and can vanish.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Wave.Orbit
open Fold
variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (d : Depth N) (ct : Continuous G.normalizedRealTrace) (β : ℝ)
  [IsProbabilityMeasure (law G N β)] (symm : SymmTrace G)
  {r s : ℕ}

theorem strip_pair (rs : r < s) {y : Obs G N} (loc : avoids d r s y)
    (odd : ∀ U, y (flip d r U) = -y U) :
    test (law G N β) 1 y = test (law G N β) (stripResponse d ct β symm r s) y := by
  let K := screen r s
  let x := project d K ct β y
  let q := stripResponse d ct β symm r s
  let μ := law G N β
  have kr : K r := by simp [K,screen]
  have ks : K s := by simp [K,screen]
  have o := strip_odd d ct β K symm rs kr ks loc odd
  have t := fold_int d K ct symm β x.continuous (project_kept d K ct β y) (s := {r})
    (by simpa only [mem_singleton,forall_eq] using kr)
    (by simpa only [mem_singleton,forall_eq] using o)
  simp only [factors,prod_singleton] at t
  rw [← project_test d K ct β y 1 (by intro U V; rfl),
    ← project_test d K ct β y q (response_kept d ct β symm kr ks)]
  change (∫ U, x U * 1 ∂μ) = ∫ U, x U * q U ∂μ
  simp only [mul_one]
  exact t

theorem strip_optimal (rs : r < s) {g x : Obs G N} (lg : avoids d r s g)
    (even : ∀ U, g (flip d r U) = g U) (lx : avoids d r s x)
    (odd : ∀ U, x (flip d r U) = -x U) :
    let q := stripResponse d ct β symm r s
    error β g x = error β g q + test (law G N β) g ((x-q)*(x-q)) := by
  let μ := law G N β
  let q := stripResponse d ct β symm r s
  have kq : Kept d (screen r s) q := response_kept d ct β symm
    (by simp [screen]) (by simp [screen])
  have lq : avoids d r s q := by
    intro U V e
    rw [← kq U V]
    have a : sew d (screen r s) U V = V := by
      funext z
      by_cases k : screen r s (d.r z)
      · have h : d.r z = r ∨ d.r z = s := of_decide_eq_true k
        simpa only [sew,if_pos k] using e z (by omega)
      · simp [sew,k]
    rw [a]
  have a := strip_pair d ct β symm rs (y := g*(x-q))
    (fun U V e => by simp only [ContinuousMap.mul_apply,ContinuousMap.sub_apply,
      lg U V e,lx U V e,lq U V e])
    (fun U => by
      have b : q (flip d r U) = -q U := response_odd d ct β symm r s U
      simp only [ContinuousMap.mul_apply,ContinuousMap.sub_apply,even,odd,b]
      ring)
  rw [slide,slide,mul_one] at a
  have id : (1-x)*(1-x) =
      (1-q)*(1-q) + (x-q)*(x-q) - (2:ℝ) • ((x-q)-q*(x-q)) := by
    ext U
    simp only [ContinuousMap.mul_apply,ContinuousMap.sub_apply,ContinuousMap.add_apply,
      ContinuousMap.smul_apply,ContinuousMap.one_apply,smul_eq_mul]
    ring
  change error β g x = error β g q + _
  rw [error,error,id,map_sub,map_add,map_smul,map_sub,slide μ q,mul_comm q g,a,sub_self,smul_zero,sub_zero]

theorem strip_error {b : ℕ} {K : ℕ → Bool} (h : Grid K b) (j : ℕ)
    (rs : (4+2*j)*b < s) (ks : K s) {x : Obs G N}
    (lx : avoids d ((4+2*j)*b) s x) (odd : ∀ U, x (flip d ((4+2*j)*b) U) = -x U) :
    let f := source d ct β b
    exposure d ct β b symm K j ≤ error β (f*f) x := by
  let f := source d ct β b
  let r := (4+2*j)*b
  let q := stripResponse d ct β symm r s
  have le : 4*b ≤ r := Nat.mul_le_mul_right _ (by omega)
  have eq (U V) (same : ∀ y, d.r y ≤ r → U y = V y) : f U = f V :=
    predict_layer d ct β (by have := h.pos; omega : 2 < 4*b)
      (fun y hy => same y (hy.le.trans le))
  have lg : avoids d r s (f*f) := by
    intro U V e
    simp only [ContinuousMap.mul_apply,eq U V (fun y hy => e y (Or.inl hy))]
  have even (U) : (f*f) (flip d r U) = (f*f) U := by
    have a : f (flip d r U) = -f U := (eq _ (turn U) (fun _ hx => if_pos hx)).trans
      (predict_turn d symm β (4*b) U)
    simp only [ContinuousMap.mul_apply,a,neg_mul_neg]
  refine (strip_bound d ct β symm h j rs.le ks).trans ?_
  rw [strip_optimal d ct β symm rs lg even lx odd]
  apply le_add_of_nonneg_right
  exact integral_nonneg fun U => mul_nonneg (mul_self_nonneg _) (mul_self_nonneg _)

#print axioms strip_error
#print axioms strip_pair
#print axioms strip_optimal
end ObliqueWilson.Wave.Orbit
