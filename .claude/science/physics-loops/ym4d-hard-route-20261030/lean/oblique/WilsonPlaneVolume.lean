import WilsonPlaneWord

/-!
Uniform limit over locations and group elements for any fixed
number of sites. The period can be taken large after fixing β
and the requested accuracy.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Information.Junction
open Fold Wave Split Strip

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)
variable (s : SymmTrace G) (cy : Cyclic G) (tr : ∀ a, |G.normalizedRealTrace a| ≤ 1)
  (bp : 0 < β)
open Filter

def volumeCharge (β : ℝ) (n : ℕ) :=
  ((4*cost β^2)^n)^2 * (12800 * β * cap β ^ 2)

include s cy tr bp

theorem fixed_volume (L : Slab N) (l : L.a = 5) (op : L.opposed) {q : ℕ}
    (h : 2 ≤ q) (per : N = 8*q) {n : ℕ} (w : List (Letter G N)) (hn : w.length ≤ n) :
    q * err ct β L w ^ 2 ≤ volumeCharge β n := by
  let := probability (N:=N) G ct β
  let z := 12800 * β * cap β ^ 2
  let d := Real.sqrt (z / q)
  have pos : 0 < (q:ℝ) := by positivity
  have zp : 0 ≤ z := by unfold z; positivity
  have bd (r : Fin 4 → G.Carrier) : errorAt ct β r N 2 ≤ d := by
    have a := local_bound ct β tr r s cy bp (t:=2) (q:=q) (by decide)
      (by omega) (N:=N) (by omega) (by omega)
    exact (Real.le_sqrt_of_sq_le ((le_div_iff₀' pos).mpr a))
  have j := word ct β L l op s cy tr w (show 0 ≤ d from Real.sqrt_nonneg _) bd
  have k : err ct β L w ≤ (4*cost β ^ 2)^n * d := by
    apply j.trans
    have a : 1 ≤ cost β ^ 2 := one_le_pow₀ (cost_ge β)
    exact mul_le_mul_of_nonneg_right (pow_le_pow_right₀ (by linarith) hn) (Real.sqrt_nonneg _)
  have e : 0 ≤ err ct β L w := (Wave.square (law G N β)).pos _
  have t := mul_le_mul_of_nonneg_left (pow_le_pow_left₀ e k 2) pos.le
  rw [mul_pow ((4*cost β ^ 2)^n),show d^2 = z/q from Real.sq_sqrt (div_nonneg zp pos.le),
    mul_left_comm (q:ℝ),mul_div_cancel₀ _ pos.ne'] at t
  exact t

theorem uniform_limit (n : ℕ) {ε : ℝ} (ep : 0 < ε) :
    ∀ᶠ q : ℕ in atTop, ∀ {N : ℕ} [NeZero N], N = 8*q →
      ∀ L : Slab N, L.a = 5 → L.opposed →
      ∀ w : List (Letter G N), w.length ≤ n → err ct β L w < ε := by
  obtain ⟨m,large⟩ := exists_nat_gt (volumeCharge β n / ε^2)
  filter_upwards [eventually_ge_atTop m,eventually_ge_atTop 2] with q h hq
  intro N _ per L l op w hw
  have a := fixed_volume ct β s cy tr bp L l op hq per w hw
  have b := (div_lt_iff₀ (by positivity : 0 < ε^2)).mp
    (large.trans_le (show (m:ℝ) ≤ q by exact_mod_cast h))
  exact lt_of_not_ge (fun k => (not_lt_of_ge
    ((mul_le_mul_of_nonneg_left (pow_le_pow_left₀ ep.le k 2) (Nat.cast_nonneg q)).trans a)) b)

#print axioms fixed_volume
#print axioms uniform_limit
end ObliqueWilson.Time.Information.Junction
