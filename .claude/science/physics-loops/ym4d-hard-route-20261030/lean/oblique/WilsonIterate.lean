import WilsonCurrent

/-!
Support and parity of the evolving source. Each sweep uses two
wall spacings, independently of the total number of walls.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Wave
open Fold
variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (d : Depth N) (ct : Continuous G.normalizedRealTrace) (β : ℝ)

def evolve (b j : ℕ) := ((sweep d ct β b)^j) (source d ct β b)

theorem project_odd (symm : SymmTrace G) (K : ℕ → Bool)
    {f : Obs G N} (odd : ∀ U, f (turn U) = -f U) (U : Field G N) :
    project d K ct β f (turn U) = -project d K ct β f U := by
  let i := univ.sup d.r
  have full : flip (G := G) d i = turn := by
    funext V x
    exact if_pos (le_sup (f := d.r) (mem_univ x))
  have hp := flip_pres (G := G) d i
  rw [full] at hp
  let e : Field G N ≃ᵐ Field G N :=
    ⟨⟨turn,turn,turn_turn,turn_turn⟩,hp.measurable,hp.measurable⟩
  have he : MeasurePreserving e (base G N) (base G N) := hp
  have se (V : Field G N) : sew d K (turn U) (e V) = turn (sew d K U V) := by
    change sew d K (turn U) (turn V) = _
    funext x a
    cases h : K (d.r x) <;> simp [sew,turn,d.stable,h]
  have w (V : Field G N) : weight β (turn V) = weight β V := by
    have a := action_block symm (turn V)
    have p (q : Face N) : block (turn V) q = block V q := by
      rw [block,turn_turn,block,add_comm]
    simp_rw [p] at a
    have l : action G (turn V) = action G V := by linarith only [a,action_block symm V]
    rw [weight,weight,l]
  change marginal d K (fun X => weight β X * f X) (turn U) / marginal d K (weight β) (turn U) =
    -(marginal d K (fun X => weight β X * f X) U / marginal d K (weight β) U)
  unfold marginal
  rw [← he.integral_comp' (fun V => weight β (sew d K (turn U) V) * f (sew d K (turn U) V)),
      ← he.integral_comp' (fun V => weight β (sew d K (turn U) V))]
  simp only [se,w,odd,mul_neg,integral_neg,neg_div]

theorem evolve_odd (symm : SymmTrace G) (b j : ℕ) (U : Field G N) :
    evolve d ct β b j (turn U) = -evolve d ct β b j U := by
  induction j generalizing U with
  | zero =>
    simp only [evolve,pow_zero,Module.End.one_apply]
    exact predict_turn d symm β (4*b) U
  | succ j ih =>
    simp only [evolve,pow_succ',Module.End.mul_apply]
    exact project_odd d ct β symm _ (project_odd d ct β symm _ ih) U

variable {b : ℕ}

theorem evolve_even (bp : 0 < b) (j : ℕ) : Kept d (walls b 0) (evolve d ct β b j) := by
  cases j with
  | zero => simpa [evolve] using source_even d ct β bp
  | succ j =>
    rw [evolve,pow_succ',Module.End.mul_apply]
    exact project_kept d _ ct β _

theorem project_inside {r s : ℕ} {K : ℕ → Bool} {f : Obs G N}
    (hf : inside d r f) (le : r ≤ s) (wall : K s) :
    inside d s (project d K ct β f) := by
  have a : inside d s f := fun U V h => hf U V (fun x hx => h x (hx.trans le))
  rw [trim d K ct β a wall]
  intro U V eq
  exact near d K ct β a (fun x hx _ => eq x hx) wall

theorem evolve_inside (bp : 0 < b) (j : ℕ) :
    inside d ((4+2*j)*b) (evolve d ct β b j) := by
  classical
  induction j with
  | zero =>
    simp only [evolve,pow_zero,Module.End.one_apply,mul_zero,add_zero]
    exact fun _ _ h => predict_layer d ct β (by omega : 2 < 4*b) (fun x hx => h x hx.le)
  | succ j ih =>
    have a : walls b 1 ((5+2*j)*b) :=
      decide_eq_true (show ∃ l, (5+2*j)*b = (1+2*l)*b from ⟨j+2,by ring⟩)
    have c : walls b 0 ((4+2*(j+1))*b) :=
      decide_eq_true (show ∃ l, (4+2*(j+1))*b = (0+2*l)*b from ⟨j+3,by ring⟩)
    rw [evolve,pow_succ',Module.End.mul_apply]
    exact project_inside d ct β (project_inside d ct β ih (Nat.mul_le_mul_right b (by omega)) a)
      (Nat.mul_le_mul_right b (by omega)) c

theorem next_inside (bp : 0 < b) (j : ℕ) :
    inside d ((2*(j+2)+1)*b) (project d (walls b 1) ct β (evolve d ct β b j)) := by
  classical
  apply project_inside d ct β (evolve_inside d ct β bp j) (Nat.mul_le_mul_right b (by omega))
  exact decide_eq_true (show ∃ l, (2*(j+2)+1)*b = (1+2*l)*b from ⟨j+2,by ring⟩)

#print axioms evolve_odd
#print axioms evolve_even
#print axioms next_inside
end ObliqueWilson.Wave
