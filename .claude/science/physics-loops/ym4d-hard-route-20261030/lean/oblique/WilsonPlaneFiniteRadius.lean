import WilsonPlaneEveryOther

/-! A patch of the near plane with size independent of the
outer period detects the local change to prescribed accuracy.
The bound still grows exponentially in the inverse temperature. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Information.Patch
open Fold Wave Split Strip Junction

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)
variable (r : Fin 4 → G.Carrier) (L : Slab N)
  (l : L.a = 5) (op : L.opposed) (sy : SymmTrace G) (cy : Cyclic G)
variable (tr : ∀ g, |G.normalizedRealTrace g| ≤ 1)
include l op sy cy tr

theorem finite_radius {q : ℕ} (large : 3 ≤ q) (fit : 2*q+3 < N) :
    q * (loss ct β r L (2*q+3))^2 ≤ 110592 * |β| * cap β^2 := by
  let := probability (N:=N) G ct β
  let d := loss ct β r L (2*q+3)
  have hd : 0 ≤ d := integral_nonneg (fun _ => mul_self_nonneg _)
  have small : d ≤ 1 := by
    unfold d
    rw [recover_cost r L l op sy cy]
    exact sub_le_self _ (integral_nonneg fun _ => mul_self_nonneg _)
  obtain ⟨P,sw⟩ := sweep (N:=N) ct β (2*q+3) q
  obtain ⟨D,sep,size,whereAt⟩ := grid fit
  have hit (p : Face N) (hp : p ∈ D) : d ≤ 1 - P.val (relative ct β r p.val.1) := by
    obtain ⟨c,j,hj,b,t⟩ := whereAt p hp
    exact deficit P r L l op sy cy fit c hj t (sw.hit j hj b)
  have a := budget P tr r (n:=2*q+2) (by omega) sw D sep hd small hit
  rw [size,Nat.cast_pow,Nat.cast_add,Nat.cast_mul,Nat.cast_ofNat] at a
  have v : (3:ℝ) ≤ q := by exact_mod_cast large
  have p : 0 < (q:ℝ) := by linarith
  have h := pow_le_pow_left₀ (by positivity)
    (show (2:ℝ)*q+2+1 ≤ 3*q by linarith) 3
  apply le_of_mul_le_mul_left _ (by positivity : 0 < (q:ℝ)^3)
  change (q:ℝ)^3 * ((q:ℝ)*d^2) ≤ _
  linarith only [a,mul_le_mul_of_nonneg_left h
    (by positivity : 0 ≤ 4096 * |β| * cap β ^ 2)]

#print axioms finite_radius
end ObliqueWilson.Time.Information.Patch
