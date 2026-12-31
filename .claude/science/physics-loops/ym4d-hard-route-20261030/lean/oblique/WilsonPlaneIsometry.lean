import WilsonPlaneShort

/-!
A change on either wall acts isometrically on functions of the
two walls after multiplication by the ratio of paths. This
statement concerns the Wilson inner product at finite volume.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Information.Junction
open Fold Wave Split Strip

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)
variable (L : Slab N) (r : Fin 4 → G.Carrier) (x : Site N)
  (hx : (both L).has x) (op : L.opposed) (s : SymmTrace G) (cy : Cyclic G)

def moved (f : Obs G N) : Obs G N :=
  ⟨fun U => f (changeLinks r x U),f.continuous.comp (change_cont r x)⟩

def act (f : Obs G N) := wallRatio ct β r x L * moved r x f

omit [NeZero N] [SecondCountableTopology G.Carrier] in
theorem keep_move (R : Region N) {f : Obs G N} (k : R.reads f) :
    R.reads (moved r x f) := by
  intro U V
  change f (changeLinks r x (R.join U V)) = _
  apply Band.same_kept R.d k
  intro y hy
  funext i
  simp only [changeLinks,Region.join,sew,if_pos hy]

theorem keep_wall : (both L).reads (wallRatio ct β r x L) := by
  have a : (both L).reads (path L.depth β ct true) := marginal_kept _ _ _
  have b := keep_move r x (both L) a
  exact fun U V => congrArg₂ (· / ·) (b U V) (a U V)

theorem keep_act {f : Obs G N} (k : (both L).reads f) :
    (both L).reads (act ct β L r x f) :=
  product (keep_wall ct β L r x) (keep_move r x _ k)

include hx op s cy in
theorem isometry (f : Obs G N) (hf : (both L).reads f) :
    energyOf β (act ct β L r x f) = energyOf β f := by
  let := probability (N:=N) G ct β
  let g := moved r x f
  let w := wallRatio ct β r x L
  let μ := law G N β
  have kg := keep_move r x _ hf
  have a : (both L).given ct β (relative ct β r x) = w*w := by
    rw [relative_product ct β r x L]
    exact joint_ratio ct β r x L hx op s cy r
  have b : energyOf β (act ct β L r x f) = test μ (g*g) (w*w) := by
    change (∫ U, (w U*g U)*(w U*g U) ∂μ) = ∫ U, (w U*w U)*(g U*g U) ∂μ
    apply integral_congr_ae
    filter_upwards with U
    ring
  rw [b,← a,← pair_project ct β _ _ (product kg kg)]
  change (∫ U, relative ct β r x U * (g U * g U) ∂law G N β) =
    ∫ U, f U * f U ∂law G N β
  rw [law_int ct,law_int ct]
  congr 1
  rw [← change_int r x (fun U => weight β U * (f U * f U))]
  apply integral_congr_ae
  filter_upwards with U
  rw [← mul_assoc,show weight β U * relative ct β r x U = weight β (changeLinks r x U)
    from mul_div_cancel₀ _ (Real.exp_pos _).ne']
  rfl

#print axioms keep_act
#print axioms isometry
end ObliqueWilson.Time.Information.Junction
