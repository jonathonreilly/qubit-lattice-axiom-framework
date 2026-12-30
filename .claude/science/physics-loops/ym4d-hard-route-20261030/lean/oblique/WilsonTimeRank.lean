import WilsonTimeCover
import WilsonTimeMatrix

/-!
Grid bound for the Haar cost at every rank. Two matrices
with the same indices yield a link in the chosen open set
after one is translated to the identity.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Real
namespace ObliqueWilson.Time.Pressure.Grid

variable {m r : ℕ} (hr : 2 ≤ r) (hm : 0 < m)

abbrev Cells (r m : ℕ) := Fin r → Fin r → Fin (2*m+1) × Fin (2*m+1)

def code (m : ℕ) (x : SU r) : Cells r m := fun i j => tag m (x.val i j)

def delta (r m : ℕ) := 3*(r:ℝ)/m

theorem second (hr : 2 ≤ r) : SecondCountableTopology (specialUnitary r hr).Carrier :=
  TopologicalSpace.secondCountableTopology_induced (SU r) (Fin r → Fin r → ℂ) (fun g => g.val)

include hr hm

theorem delta_pos : 0 < delta r m := by
  have : 0 < r := by omega
  unfold delta
  positivity

theorem close_entry {x y : SU r} (e : code m x = code m y) (i j : Fin r) :
    ‖(x⁻¹*y).val i j - (1 : SU r).val i j‖ < delta r m := by
  have a (u v : Fin r) : ‖y.val u v - x.val u v‖ ≤ 2/(m:ℝ) :=
    (le_div_iff₀ (by positivity)).mpr (near m (entry y u v) (entry x u v)
      (congrFun (congrFun e.symm u) v))
  have b := shift x⁻¹ y x a i j
  rw [inv_mul_cancel] at b
  have rp : 0 < (r:ℝ) := by exact_mod_cast (show 0 < r by omega)
  apply b.trans_lt
  rw [delta,← mul_div_assoc]
  exact div_lt_div_of_pos_right (by linarith only [rp]) (by positivity)

theorem close_code (x y : SU r) (e : code m x = code m y) :
    x⁻¹*y ∈ region r (delta r m) := by
  intro i j
  refine ⟨close_entry hr hm e i j,?_⟩
  rw [mul_inv_rev,inv_inv]
  exact close_entry hr hm e.symm i j

theorem price :
    -(2*(r:ℝ)^2 * log (2*m+1)) ≤
      log ((haar (specialUnitary r hr)).real (region r (delta r m))) := by
  let G := specialUnitary r hr
  let O := region r (delta r m)
  have : SecondCountableTopology G.Carrier := second hr
  have h := cover (G := G) (code m) O (close_code hr hm)
  have e : Fintype.card (Cells r m) = (2*m+1)^(2*r^2) := by
    simp only [Cells,Fintype.card_fun,Fintype.card_prod,Fintype.card_fin,← sq,← pow_mul]
    congr 1
    ring
  rw [e] at h
  push_cast at h
  have p : 0 < (haar G).real O :=
    volume_pos G O (opened _ _) (contains (delta_pos hr hm))
  have u := log_nonneg h
  rw [log_mul (by positivity) p.ne',log_pow] at u
  push_cast at u
  change -(2*(r:ℝ)^2 * log (2*m+1)) ≤ log ((haar G).real O)
  linarith only [u]

#print axioms close_entry
#print axioms close_code
#print axioms price
end ObliqueWilson.Time.Pressure.Grid
