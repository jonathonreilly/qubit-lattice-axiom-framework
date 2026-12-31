import WilsonSliceFlowRoot

/-! From a quadratic estimate to an operator bound on positive input. -/
noncomputable section
open YangMills.Wilson MeasureTheory
namespace ObliqueWilson.Time.Flow
open Fold Wave Transfer

variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]

variable {f g : Obs G N} {U : PairKernel G N} {C : ℝ}

theorem n2_pos (a : Pos f) : 0 < n2 f := by
  apply (integral_pos_iff_support_of_nonneg (fun x => mul_self_nonneg (f x))
    (mul_int (base G N) f f)).mpr
  rw [show Function.support (fun x => f x * f x) = Set.univ from
    Set.eq_univ_of_forall (fun x => (mul_pos (a x) (a x)).ne'),measure_univ]
  exact zero_lt_one

theorem homogeneous (a : Pos f)
    (quad : ∀ u, Pos u → n2 u = 1 → ip u (act U u) ≤ C) :
    ip f (act U f) ≤ C * n2 f := by
  let r := (Real.sqrt (n2 f))⁻¹
  have p := n2_pos a
  have rpos : 0 < r := by unfold r; positivity
  have e : r^2*n2 f = 1 := by
    unfold r
    rw [inv_pow,Real.sq_sqrt p.le,inv_mul_cancel₀ p.ne']
  have h := quad (r • f) (fun x => mul_pos rpos (a x)) (((square _).scale r f).trans e)
  have t : tensor (r • f) (r • f) = r^2 • tensor f f := by
    ext x
    change r * f x.1 * (r * f x.2) = r^2 * (f x.1 * f x.2)
    ring
  rw [← tensor_pair,t,map_smul,smul_eq_mul,tensor_pair] at h
  apply le_of_mul_le_mul_left _ (by positivity : 0 < r^2)
  rwa [mul_left_comm (r^2) C,e,mul_one]

theorem mixed (p : Strict U) (a : Pos f) (b : Pos g) (pc : 0 < C)
    (quad : ∀ u, Pos u → n2 u = 1 → ip u (act U u) ≤ C) :
    ip g (act U f) ≤ 2*C*(n2 g + n2 f) := by
  have h : tensor g f ≤ tensor (g+f) (g+f) := fun x =>
    mul_le_mul (le_add_of_nonneg_right (a x.1).le)
      (le_add_of_nonneg_left (b x.2).le) (a x.2).le (add_pos (b x.1) (a x.1)).le
  have t := mono U (fun x => (p x).le) h
  rw [tensor_pair,tensor_pair] at t
  have q : n2 (g+f) + n2 (g-f) = 2*(n2 g + n2 f) := by
    change ip (g+f) (g+f) + ip (g-f) (g-f) = 2*(ip g g + ip f f)
    rw [map_add,ip_sym (_+_) g,ip_sym (_+_) f,map_add,map_add,ip_sym f g,
      map_sub,ip_sym (_-_) g,ip_sym (_-_) f,map_sub,map_sub,ip_sym f g]
    ring
  refine (t.trans (homogeneous (fun x => add_pos (b x) (a x) : Pos (g+f)) quad)).trans ?_
  rw [mul_comm (2:ℝ) C,mul_assoc,← q]
  exact mul_le_mul_of_nonneg_left (le_add_of_nonneg_right (n2_nn _)) pc.le

theorem norm_bound (p : Strict U) (a : Pos f) (pc : 0 < C)
    (quad : ∀ u, Pos u → n2 u = 1 → ip u (act U u) ≤ C) :
    n2 (act U f) ≤ (4*C)^2*n2 f := by
  let r := (4*C)⁻¹
  have pr : 0 < r := by unfold r; positivity
  have h := mixed p a (g:=r • act U f) (fun x => mul_pos pr (act_pos U p a x)) pc quad
  rw [ip_sym,map_smul,smul_eq_mul,show n2 (r • act U f) = r^2*n2 (act U f)
      from (square _).scale _ _] at h
  change r*n2 (act U f) ≤ _ at h
  unfold r at h
  field_simp at h
  linarith only [h]

#print axioms homogeneous
#print axioms mixed
#print axioms norm_bound
end ObliqueWilson.Time.Flow
