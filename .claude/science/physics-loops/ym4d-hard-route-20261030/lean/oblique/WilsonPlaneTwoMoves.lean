import WilsonPlaneJointCost

/-! Bound either loss by the size of the sum of two perturbations. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Information.Patch
open Fold Wave Split Strip Junction

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)
variable (r : Fin 4 → G.Carrier) (L : Slab N)
  (l : L.a = 5) (op : L.opposed) (sy : SymmTrace G) (cy : Cyclic G)
variable (tr : ∀ g, |G.normalizedRealTrace g| ≤ 1) (u : Fin 4 → G.Carrier)
include l op sy cy tr

theorem pair_radius {q : ℕ} (large : 3 ≤ q) (fit : 2*q+3 < N)
    {B : ℝ} (bp : 0 < B) (bd : ∀ x : Site N, ∀ U, |diff ct β r u x U| ≤ B) :
    q * (loss ct β r L (2*q+3))^2 ≤ 110592 * |β| * B^2 := by
  let := probability (N:=N) G ct β
  let d := loss ct β r L (2*q+3)
  have hd : 0 ≤ d := integral_nonneg (fun _ => mul_self_nonneg _)
  obtain ⟨P,sw⟩ := sweep (N:=N) ct β (2*q+3) q
  obtain ⟨D,sep,size,whereAt⟩ := grid fit
  have hit (p : Face N) (hp : p ∈ D) : d ≤ P.val (diff ct β r u p.val.1) := by
    obtain ⟨c,j,hj,b,t⟩ := whereAt p hp
    have a := sw.hit j hj b
    rw [diff,map_add,map_sub,map_sub,P.mass]
    exact le_add_of_le_of_nonneg (deficit P r L l op sy cy fit c hj t a)
      ((show 0 ≤ loss ct β u L (2*q+3) from integral_nonneg (fun _ => mul_self_nonneg _)).trans
        (deficit P u L l op sy cy fit c hj t a))
  have ne : D.Nonempty := card_pos.mp (by rw [size]; exact pow_pos (by omega) _)
  have a := (wagers P r u bp D sep ne (fun p _ => bd p.val.1) hd hit).trans
    (surface P tr (n:=2*q+2) (by omega) sw)
  rw [size,Nat.cast_pow,Nat.cast_add,Nat.cast_mul,Nat.cast_ofNat,
    ← mul_div_assoc,div_le_iff₀ (by positivity)] at a
  have v : (3:ℝ) ≤ q := by exact_mod_cast large
  have p : 0 < (q:ℝ) := by linarith
  have h := pow_le_pow_left₀ (by positivity)
    (show (2:ℝ)*q+2+1 ≤ 3*q by linarith) 3
  apply le_of_mul_le_mul_left _ (by positivity : 0 < (q:ℝ)^3)
  change (q:ℝ)^3 * ((q:ℝ)*d^2) ≤ _
  linarith only [a,mul_le_mul_of_nonneg_left h
    (by positivity : 0 ≤ 4096 * |β| * B ^ 2)]

#print axioms pair_radius
end ObliqueWilson.Time.Information.Patch
