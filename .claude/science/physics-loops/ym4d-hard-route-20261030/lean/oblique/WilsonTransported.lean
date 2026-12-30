import WilsonExposure
import WilsonGauge

/-!
Transport the density f² by the unmodified updates. Its support,
axis symmetry and exterior gauge symmetry allow weighted tests
at the outermost layer reached by the updates.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Wave.Orbit
open Fold
variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (d : Depth N) (ct : Continuous G.normalizedRealTrace) (β : ℝ)
  {b : ℕ} (bp : 0 < b)

def transported (b j : ℕ) :=
  let f := source d ct β b
  compress d ct β b j (f*f)

theorem transported_nn (b j : ℕ) : 0 ≤ transported d ct β b j := by
  let f := source d ct β b
  have h := compress_mono d ct β b j (show 0 ≤ f*f from fun _ => mul_self_nonneg _)
  rwa [map_zero] at h

include bp in
theorem transported_inside (j : ℕ) :
    inside d ((4+2*j)*b) (transported d ct β b j) := by
  classical
  induction j with
  | zero =>
    let f := source d ct β b
    have k : Kept d (walls b 0) (f*f) := by
      intro U V
      simp only [f,ContinuousMap.mul_apply,source_even d ct β bp U V]
    change inside d _ (compress d ct β b 0 (f*f))
    rw [compress,pow_zero,one_mul,fixed d ct β k,mul_zero,add_zero]
    intro U V e
    have a : f U = f V := predict_layer d ct β (by omega : 2 < 4*b) (fun x hx => e x hx.le)
    simp only [ContinuousMap.mul_apply,a]
  | succ j ih =>
    have a : walls b 1 ((5+2*j)*b) :=
      decide_eq_true (show ∃ l, (5+2*j)*b = (1+2*l)*b from ⟨j+2,by ring⟩)
    have c : walls b 0 ((4+2*(j+1))*b) :=
      decide_eq_true (show ∃ l, (4+2*(j+1))*b = (0+2*l)*b from ⟨j+3,by ring⟩)
    simp only [transported,compress,pow_succ',mul_assoc]
    exact project_inside d ct β (project_inside d ct β ih (Nat.mul_le_mul_right b (by omega)) a)
      (Nat.mul_le_mul_right b (by omega)) c

private theorem transported_fixed (b j : ℕ) (T : Field G N → Field G N)
    (pres : ∀ g : Field G N → ℝ, (∫ V, g (T V) ∂base G N) = ∫ V, g V ∂base G N)
    (w : ∀ V, weight β (T V) = weight β V)
    (s : ∀ K U V, sew d K (T U) (T V) = T (sew d K U V))
    (f : ∀ V, (source d ct β b (T V))^2 = (source d ct β b V)^2)
    (U : Field G N) : transported d ct β b j (T U) = transported d ct β b j U := by
  have a (K : ℕ → Bool) (x : Obs G N) (hx : ∀ V, x (T V) = x V) (V : Field G N) :
      project d K ct β x (T V) = project d K ct β x V := by
    change marginal d K (fun W => weight β W * x W) (T V) / marginal d K (weight β) (T V) =
      marginal d K (fun W => weight β W * x W) V / marginal d K (weight β) V
    unfold marginal
    rw [← pres (fun W => weight β (sew d K (T V) W) * x (sew d K (T V) W)),
      ← pres (fun W => weight β (sew d K (T V) W))]
    simp only [s,w,hx]
  induction j generalizing U with
  | zero =>
    simp only [transported,compress,pow_zero,one_mul]
    exact a _ _ (fun V => by simpa only [sq,ContinuousMap.mul_apply] using f V) U
  | succ j ih =>
    simp only [transported,compress,pow_succ',mul_assoc]
    exact a _ _ (a _ _ ih) U

include bp in
theorem transported_flip (symm : SymmTrace G) (j : ℕ) (U : Field G N) :
    transported d ct β b j (flip d ((4+2*j)*b) U) = transported d ct β b j U := by
  refine (transported_inside d ct β bp j _ (turn U) (fun _ hx => if_pos hx)).trans ?_
  apply transported_fixed d ct β b j turn
  · let i := univ.sup d.r
    have full : flip (G := G) d i = turn := by
      funext V x
      exact if_pos (le_sup (f := d.r) (mem_univ x))
    have hp := flip_pres (G := G) d i
    rw [full] at hp
    let e : Field G N ≃ᵐ Field G N :=
      ⟨⟨turn,turn,turn_turn,turn_turn⟩,hp.measurable,hp.measurable⟩
    have he : MeasurePreserving e (base G N) (base G N) := hp
    exact he.integral_comp'
  · intro V
    have a := action_block symm (turn V)
    have p (q : Face N) : block (turn V) q = block V q := by
      rw [block,turn_turn,block,add_comm]
    simp_rw [p] at a
    have l : action G (turn V) = action G V := by linarith only [a,action_block symm V]
    rw [weight,weight,l]
  · intro K V W
    funext x a
    cases h : K (d.r x) <;> simp [sew,turn,d.stable,h]
  · intro V
    change predict d β (4*b) (turn V) ^ 2 = predict d β (4*b) V ^ 2
    rw [predict_turn d symm,neg_sq]

include bp in
theorem transported_vary (cy : Cyclic G) (j : ℕ) (R : Field G N) (h : Site N → G.Carrier)
    (off : ∀ x, d.r x ≤ (4+2*j)*b → h x = 1 ∧ ∀ a, R x a = 1) (U : Field G N) :
    transported d ct β b j (vary R h U) = transported d ct β b j U := by
  have eq : transported d ct β b j (vary R h U) = transported d ct β b j (vary 1 h U) := by
    apply transported_inside d ct β bp j
    intro x hx
    funext a
    simp only [vary,Fold.gauge,(off x hx).2 a,Pi.one_apply]
  rw [eq]
  apply transported_fixed d ct β b j (vary 1 h) (vary_int _ _)
  · intro V
    have e : vary 1 h V = Fold.gauge h V := by simp [vary]
    simp only [e,weight,action,gauge_face cy]
  · intro K V W
    funext x a
    cases e : K (d.r x) <;> simp [sew,vary,Fold.gauge,e]
  · intro V
    exact congrArg (fun a : ℝ => a^2) (vary_fixed 1 h d (by omega : 2 < 4*b) ct cy β
      (fun x hx => (off x (hx.trans (Nat.mul_le_mul_right b (by omega)))).1)
      (fun _ _ _ => rfl) V)

#print axioms transported_inside
#print axioms transported_flip
#print axioms transported_vary
end ObliqueWilson.Wave.Orbit
