import WilsonTimeDouble
import WilsonTimeDyadic

/-!
On a dyadic shell of radius t the squared fourth difference
of the predictor, scaled by t^8, is paid by the preceding
drop in the undifferentiated correlation.
-/
noncomputable section
open YangMills.Wilson Finset
namespace ObliqueWilson.Time.Regular
open Fold ObliqueWilson.Time.Dyadic

theorem coarse_drop {f : ℕ → ℝ} {a b n : ℕ} (S : Shape f a b n)
    {x h p : ℕ} (pn : p+1 < n) (lo : a ≤ x) (hi : x+(p+1)*h ≤ b) :
    block f h (p+1) x ≤ f x - f (x+h) := by
  induction p with
  | zero => rfl
  | succ p ih =>
    rw [Nat.succ_mul] at hi
    have t := S.coarse (h:=h) (p:=p+1) (by omega) (show a ≤ x+h by omega) (by omega)
    exact (sub_le_self _ t.1).trans (ih (by omega) (by omega))

def localCost (f : ℕ → ℝ) (t : ℕ) := (t:ℝ)^8 * diff f 8 t

theorem drop {f : ℕ → ℝ} {t h : ℕ} (S : Shape f t (16*t) 9) (e : t = 8*h) :
    localCost f (2*t) ≤ 16^8 * (f t - f (2*t)) := by
  have a := S.bound (p:=8) (h:=h) (by decide) le_rfl (by omega)
  have b := coarse_drop S (p:=7) (h:=h) (by decide) le_rfl (by omega)
  have c : f (2*t) ≤ f (t+h) := S.desc (p:=0) (by decide) (by omega) (by omega) (by omega)
  rw [show t+8*h=2*t by omega] at a
  have v := a.1.trans (b.trans (sub_le_sub_left c _))
  rw [localCost,show (↑(2*t):ℝ) = 16*(h:ℝ) by exact_mod_cast (show 2*t=16*h by omega),
    mul_pow,mul_assoc]
  exact mul_le_mul_of_nonneg_left v (by positivity)

variable (c : Cutoff) {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (s : SymmTrace G) (cy : Cyclic G)

def seq (c : Cutoff) (G : GaugeModel) := values G (periodN c) c.beta
def cost (G : GaugeModel) (k : ℕ) := localCost (seq c G) (shell c k)
def corrected (G : GaugeModel) (k : ℕ) := Q (seq c G) 8 (shell c k)

theorem at_shell (G : GaugeModel) (k : ℕ) : seq c G (shell c k) = entry c G k k := by
  rw [seq,values,entry,two_mul]

include ct s cy

theorem good {k : ℕ} (ok : room c (k+5)) :
    Shape (seq c G) (shell c k) (16*shell c k) 9 := by
  have lo := (start c).trans_le ((growing c).monotone (Nat.zero_le k))
  have hi := fit c ok
  simp only [show k+5=k+1+1+1+1+1 by omega,double] at hi
  exact shape (period_eq c) ct c.beta s cy lo (by omega)

theorem cost_bound {k : ℕ} (ok : room c (k+5)) :
    cost c G (k+1) ≤ 16^8 * (entry c G k k - entry c G (k+1) (k+1)) := by
  rw [cost,← at_shell,← at_shell,double]
  apply drop (good c ct s cy ok) (h:=c.L^c.K * 2^(k+4))
  rw [shell,index,show k+7=k+4+3 by omega,pow_add]
  ring

theorem sum_bound {m : ℕ} (ok : ∀ k ≤ m, room c (k+5)) :
    ∑ k ∈ range m, cost c G (k+1) ≤ 16^8 * entry c G 0 0 := by
  have pos : 0 ≤ entry c G m m := by
    rw [← at_shell]
    exact good c ct s cy (ok m le_rfl) 0 (by decide) _ le_rfl (by omega)
  apply (sum_le_sum fun k hk => cost_bound c ct s cy (ok k (mem_range.mp hk).le)).trans
  rw [← mul_sum,sum_range_sub' (fun k => entry c G k k)]
  exact mul_le_mul_of_nonneg_left (sub_le_self _ pos) (by positivity)

#print axioms coarse_drop
#print axioms drop
#print axioms good
#print axioms cost_bound
#print axioms sum_bound
end ObliqueWilson.Time.Regular
