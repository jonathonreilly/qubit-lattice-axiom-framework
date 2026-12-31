import WilsonSliceComplement

/-! Pull a pairing of upper kernels back to a pairing of profiles. -/
noncomputable section
open YangMills.Wilson MeasureTheory
namespace ObliqueWilson.Time.Transfer
open Fold Wave Split

variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]

theorem refresh (y a : ℕ) (f : Obs G N) :
    (∫ U, f U ∂base G N) =
      ∫ U, ∫ V, f (Complement.replace y a U V) ∂base G N ∂base G N := by
  let ν := base G N
  let g (p : Field G N × Field G N) := f p.1
  have e : (∫ p, g p ∂ν.prod ν) = ∫ U, f U ∂ν := by
    simpa [g] using integral_fun_fst (μ:=ν) (ν:=ν) f
  rw [← e,← exchange_int (off a N).d (off a N).k g]
  change (∫ p, f (changeAt a p.1 p.2) ∂ν.prod ν) = _
  rw [integral_prod (fun p => f (changeAt a p.1 p.2)) (Information.integrable (ν.prod ν)
    (f.continuous.comp (sew_cont (off a N).d (off a N).k)))]
  apply integral_congr_ae
  filter_upwards with U
  exact (translate_base (point y - point a) (fun V => f (changeAt a U V))).symm

variable (ct : Continuous G.normalizedRealTrace) (s : SymmTrace G) (cy : Cyclic G)
  (β : ℝ) {I J M : Slab N} {i u : ℕ}
include s cy

theorem pull {fi : space I i} {fu : space I u}
    (l : Complement (extend I i fi) J) (r : Complement (extend I u fu) M) :
    dot β (raw ct β I false i) (raw ct β I false u) =
      (Z G N β)⁻¹ * bracket (kernel ct β I.b J) (kernel ct β I.b M) := by
  let f := raw ct β I false i
  let g := raw ct β I false u
  have a : I.a < I.b := by have := I.span; omega
  have b : I.b < N := by have := I.right; omega
  change _ * (∫ U, (g*f) U ∂base G N) = _ * ∫ p, kernel ct β I.b M p *
    kernel ct β I.b J p ∂(base G N).prod (base G N)
  rw [refresh I.b I.a,integral_prod_symm _ (bil_int _ _)]
  simp only [f,g,ContinuousMap.mul_apply,raw_eq ct β I _ fi,raw_eq ct β I _ fu]
  congr 1
  apply integral_congr_ae
  filter_upwards with U
  apply integral_congr_ae
  filter_upwards with V
  exact congrArg₂ (· * ·) (r.identify ct s cy β a b U V) (l.identify ct s cy β a b U V)

omit s cy [SecondCountableTopology G.Carrier] in
theorem renorm {ρ : ℝ} {H j k : ℕ} (p : 0 < ρ) (z : ρ^H = (Z G N β)⁻¹)
    (width : H+2*j = 2*k+i+u) :
    (ρ^j / ρ^i) * (ρ^j / ρ^u) * (Z G N β)⁻¹ = ρ^k * ρ^k := by
  rw [← z,div_mul_div_comm,div_mul_eq_mul_div,div_eq_iff (by positivity)]
  simp only [← pow_add]
  congr 1
  omega

theorem pull_scaled {fi : space I i} {fu : space I u}
    (l : Complement (extend I i fi) J) (r : Complement (extend I u fu) M)
    {ρ : ℝ} {H j k : ℕ} (p : 0 < ρ) (z : ρ^H = (Z G N β)⁻¹)
    (width : H+2*j = 2*k+i+u) :
    dot β (profile ct β I ρ j false i) (profile ct β I ρ j false u) =
      ρ^k * ρ^k * bracket (kernel ct β I.b J) (kernel ct β I.b M) := by
  rw [profile,profile,map_smul,sym β (_ • _),map_smul,sym β (raw _ _ _ _ u),
    pull ct s cy β l r,← renorm β p z width]
  simp only [smul_eq_mul]
  ring

#print axioms refresh
#print axioms pull_scaled
end ObliqueWilson.Time.Transfer
