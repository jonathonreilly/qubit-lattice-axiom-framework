import WilsonPlaneVolume

/-! Pass a uniform approximation estimate through the two predictions.
A coefficient on the near plane passes through both projections. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Information.Junction
open Fold Wave Split Strip

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)

def remainder (L : Slab N) : Module.End ℝ (Obs G N) :=
  (both L).given ct β - (one N 5).given ct β

theorem residual_le (L : Slab N) (f : Obs G N) {ε : ℝ} (h : ∀ U, |f U| ≤ ε) :
    energyOf β (remainder ct β L f) ≤ (2*ε)^2 := by
  let := probability (N:=N) G ct β
  let g := remainder ct β L f
  have e (U) : |g U| ≤ 2*ε := by
    rw [two_mul]
    exact (abs_sub _ _).trans (add_le_add (given_abs ct β (both L) f h U)
      (given_abs ct β (one N 5) f h U))
  have b := integral_mono (mul_int (law G N β) g g) (integrable_const ((2*ε)^2))
    (fun U => by
      have r := pow_le_pow_left₀ (abs_nonneg _) (e U) 2
      rw [sq_abs,sq (g U)] at r
      exact r)
  simp only [integral_const,probReal_univ,one_smul] at b
  exact b

theorem pull (R : Region N) (f g : Obs G N) (hg : R.reads g) :
    R.given ct β (f*g) = R.given ct β f * g := by
  ext U
  let w : Obs G N := ⟨weight β,weight_cont ct β⟩
  change R.avg (w*(f*g)) U / R.density ct β U =
    R.avg (w*f) U / R.density ct β U * g U
  rw [← mul_assoc,R.extract _ _ hg,ContinuousMap.mul_apply,div_mul_eq_mul_div]

omit [SecondCountableTopology G.Carrier] in
theorem one_in (L : Slab N) (l : L.a = 5) : (one N 5).sub (both L) :=
  fun _ hy => (at_both _ _).mpr (Or.inl (((has _ _).mp hy).trans l.symm))

variable (L : Slab N) (l : L.a = 5) (s : SymmTrace G) (cy : Cyclic G)
  (op : L.opposed) (r : Fin 4 → G.Carrier) (x : Site N) (h : (x 2).val = 5)

include l s cy op h in
theorem compensated (f : Obs G N) (hf : (one N 5).reads f) {M : ℝ} (b : ∀ U, |f U| ≤ M) :
    energyOf β (remainder ct β L (halfRatio ct β r x L true * f)) ≤
      M^2 * errorAt ct β r N 2 := by
  have k := (one N 5).reads_mono _ (one_in L l) hf
  have z : (both L).has x := one_in L l x ((has _ _).mpr h)
  let a := halfRatio ct β r x L true
  let w := wallRatio ct β r x L
  let p := (one N 5).given ct β w
  let q := (one N 5).given ct β a
  let := probability (N:=N) G ct β
  have t : energyOf β (w-q) = energyOf β (w-p) := by
    have u := project_kept (one N 5).d (one N 5).k ct β a
    have v := project_kept (one N 5).d (one N 5).k ct β w
    have e (g : Obs G N) (m : (one N 5).reads g) :
        test (law G N β) g q = test (law G N β) g w := by
      rw [show q = (one N 5).given ct β a from rfl,← pair_project ct β _ _ m,
        pair_project ct β (both L) g ((one N 5).reads_mono _ (one_in L l) m),
        show (both L).given ct β a = w from predict_half ct β r x L z op s cy true]
    have eq : energyOf β q = energyOf β p := by
      change test (law G N β) q q = test (law G N β) p p
      rw [e q u,pair_project ct β (one N 5) q u w]
      change test (law G N β) q p = _
      rw [symmetry,e p v,pair_project ct β (one N 5) p v w]
    rw [split_norm β w q (e q u).symm,split_norm β w p (pair_project ct β _ p v w),eq]
  change energyOf β ((both L).given ct β (a*f) - (one N 5).given ct β (a*f)) ≤ _
  rw [pull ct β _ a f k,pull ct β _ a f hf,← sub_mul,
    show (both L).given ct β a = w from predict_half ct β r x L z op s cy true]
  refine (multiply ct β (w-q) f b).trans ?_
  rw [t,← identify ct β r x s cy L l op h]
  exact le_rfl

#print axioms residual_le
#print axioms pull
#print axioms compensated
end ObliqueWilson.Time.Information.Junction
