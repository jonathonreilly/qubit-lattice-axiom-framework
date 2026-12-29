import WilsonScale

/-!
A bound for one source in the range of a fourth difference.
Five averages give a telescoping estimate at the eighth power.
Only the parallelogram identity and finite sums are needed.
-/
noncomputable section
open StressCharge
namespace ObliqueWilson.Wave
variable {V : Type*} [AddCommGroup V] [Module ℝ V] (T : Module.End ℝ V)

def avg : ℕ → Module.End ℝ V
  | 0 => 1
  | k+1 => (1/2:ℝ) • ((1 + T^(2^k)) * avg k)

theorem commute (k : ℕ) : Commute (avg T k) T := by
  induction k with
  | zero => exact Commute.one_left _
  | succ k ih =>
    have h := ((Commute.one_left T).add_left ((Commute.refl T).pow_left (2^k))).mul_left ih
    unfold Commute SemiconjBy
    rw [avg,smul_mul_assoc,mul_smul_comm,h.eq]

theorem cancel (k : ℕ) :
    avg T k * (1-T) = (R k)⁻¹ • (1 - T^(2^k)) := by
  induction k with
  | zero => simp [avg,R]
  | succ k ih =>
    rw [avg,smul_mul_assoc,mul_assoc,ih,mul_smul_comm,smul_smul,R_succ,mul_inv,
      pow_succ 2 k,show 2^k * 2 = 2^k + 2^k by omega,pow_add,one_div]
    congr 1
    noncomm_ring

theorem five (k : ℕ) (x : V) :
    (avg T k ^ 5) (((1-T : Module.End ℝ V)^4) x) =
      ((R k)⁻¹)^4 • ((1 - T^(2^k) : Module.End ℝ V)^4) (avg T k x) := by
  have h : Commute (avg T k) (1 - T) :=
    (Commute.one_right _).sub_right (commute T k)
  have e : avg T k ^ 5 * (1-T)^4 =
      ((R k)⁻¹)^4 • ((1 - T^(2^k))^4 * avg T k) := by
    rw [show 5 = 4+1 by decide,pow_succ (avg T k),mul_assoc,(h.pow_right 4).eq,
      ← mul_assoc,← h.mul_pow,cancel,smul_pow,smul_mul_assoc]
  exact DFunLike.congr_fun e x

theorem read_avg (k j : ℕ) (f : V) (L : V →ₗ[ℝ] ℝ) (p : ℝ)
    (h : ∀ i < 2^k, L ((T^(j+i)) f) = p) :
    L ((T^j) (avg T k f)) = p := by
  induction k generalizing j with
  | zero => simpa [avg] using h 0 (by simp)
  | succ k ih =>
    rw [pow_succ] at h
    have a := ih j (fun i hi => h i (by omega))
    have b := ih (j+2^k) (fun i hi => by rw [add_assoc]; exact h _ (by omega))
    simp only [avg,LinearMap.smul_apply,Module.End.mul_apply,LinearMap.add_apply,
      Module.End.one_apply,map_smul,map_add,smul_eq_mul]
    rw [pow_add,Module.End.mul_apply] at b
    rw [a,b]
    ring

theorem read_pow (k m j : ℕ) (f : V) (L : V →ₗ[ℝ] ℝ) (p : ℝ)
    (h : ∀ i ≤ m * 2^k, L ((T^(j+i)) f) = p) :
    L ((T^j) ((avg T k ^ m) f)) = p := by
  induction m generalizing j with
  | zero => simpa using h 0 (by simp)
  | succ m ih =>
    rw [pow_succ',Module.End.mul_apply]
    apply read_avg
    intro i hi
    apply ih
    intro a ha
    rw [add_assoc]
    exact h _ (by rw [Nat.succ_mul]; omega)

structure Form (V : Type*) [AddCommGroup V] [Module ℝ V] where
  q : V → ℝ
  pos : ∀ v, 0 ≤ q v
  scale : ∀ a : ℝ, ∀ v, q (a • v) = a^2 * q v
  para : ∀ u v, q (u-v) + q (u+v) = 2*q u + 2*q v

variable (E : Form V) (iso : ∀ v, E.q (T v) = E.q v)
include iso

theorem shift (n : ℕ) (v : V) : E.q ((T^n) v) = E.q v := by
  induction n with
  | zero => simp
  | succ n ih => rw [pow_succ',Module.End.mul_apply,iso,ih]

theorem diff_bound (n : ℕ) (v : V) :
    E.q ((1 - T^n : Module.End ℝ V) v) ≤ 4 * E.q v := by
  change E.q (v - (T^n) v) ≤ _
  linarith only [E.para v ((T^n) v),E.pos (v + (T^n) v),shift T E iso n v]

theorem critical (k : ℕ) (u : V) :
    R k ^ 8 * E.q ((avg T k ^ 5) (((1-T : Module.End ℝ V)^4) u)) ≤
      256 * (E.q (avg T k u) - E.q (avg T (k+1) u)) := by
  let v := avg T k u
  let D := 1 - T^(2^k)
  have tel : E.q (D v) = 4 * (E.q v - E.q (avg T (k+1) u)) := by
    rw [avg,LinearMap.smul_apply,E.scale]
    change E.q (v - (T^(2^k)) v) = 4 * (E.q v - _ * E.q (v + (T^(2^k)) v))
    linarith only [E.para v ((T^(2^k)) v),shift T E iso (2^k) v]
  rw [five,E.scale,← mul_assoc,show R k ^ 8 * ((R k)⁻¹ ^ 4)^2 = 1 by
    have := (R_pos k).ne'
    field_simp,one_mul]
  change E.q ((D^4) v) ≤ 256 * (E.q v - E.q (avg T (k+1) u))
  rw [show D^4 = D * (D * (D * D)) by noncomm_ring]
  simp only [Module.End.mul_apply]
  have e (x : V) : E.q (D x) ≤ 4*E.q x := diff_bound T E iso _ _
  linarith only [e (D (D (D v))),e (D (D v)),e (D v),tel]

#print axioms five
#print axioms read_pow
#print axioms critical
end ObliqueWilson.Wave
