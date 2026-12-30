import Connected
import Parity

namespace GapChain.ShortSteps
open Wilson
noncomputable section

variable {n : Sides}

abbrev Spins (n : Sides) := Link n → Bool

def sign (b : Bool) : ℝ := if b then -1 else 1

/-- All incident link signs, each counted once per endpoint. A loop
edge occurs twice and makes a factor one. -/
def incident (u : Spins n) (x : Site n) : ℝ :=
  ∏ e : Link n, (if e.1 = x then sign (u e) else 1) *
    (if Wilson.step e.1 e.2 = x then sign (u e) else 1)

theorem sign_sq (b : Bool) : sign b ^ 2 = 1 := by cases b <;> norm_num [sign]

theorem incident_sq (u : Spins n) (x : Site n) : incident u x ^ 2 = 1 := by
  unfold incident
  rw [← Finset.prod_pow]
  refine Finset.prod_eq_one fun e _ => ?_
  rw [mul_pow]
  split_ifs <;> simp [sign_sq]

theorem local_weight (β : ℝ) (u : Spins n) (x : Site n) :
    Real.exp (-β*(6*(1-incident u x))) = oddBase β * incident u x + evenBase β := by
  have he := incident_sq u x
  have hs : incident u x = 1 ∨ incident u x = -1 := by
    exact mul_eq_zero.mp (show (incident u x - 1) * (incident u x - -1) = 0 by nlinarith)
      |>.imp sub_eq_zero.mp sub_eq_zero.mp
  unfold oddBase evenBase
  rcases hs with h | h
  · rw [h]
    simp
    ring
  · rw [h, show -β*(6*(1- -1)) = -12*β by ring]
    ring

def crossingFactor (s : Finset (Site n)) (e : Link n) (b : Bool) : ℝ :=
  (if e.1 ∈ s then sign b else 1) * (if Wilson.step e.1 e.2 ∈ s then sign b else 1)

theorem incident_product (s : Finset (Site n)) (u : Spins n) :
    ∏ x ∈ s, incident u x = ∏ e : Link n, crossingFactor s e (u e) := by
  unfold incident
  rw [Finset.prod_comm]
  refine Finset.prod_congr rfl fun e _ => ?_
  rw [Finset.prod_mul_distrib, Finset.prod_ite_eq, Finset.prod_ite_eq]
  rfl

def spinSum (s : Finset (Site n)) : ℝ := ∑ u : Spins n, ∏ x ∈ s, incident u x

theorem spinProduct (s : Finset (Site n)) :
    spinSum s = ∏ e : Link n, ∑ b : Bool, crossingFactor s e b := by
  unfold spinSum
  simp only [incident_product]
  exact (Fintype.prod_sum (crossingFactor s)).symm

theorem all_spins (n : Sides) :
    spinSum (Finset.univ : Finset (Site n)) = 2^(Fintype.card (Link n)) := by
  rw [spinProduct]
  norm_num [crossingFactor,sign]

theorem empty_spins (n : Sides) :
    spinSum (∅ : Finset (Site n)) = 2^(Fintype.card (Link n)) := by
  rw [spinProduct]
  simp [crossingFactor]

/-- A nonzero coefficient forces the set of sites to have no edge
to its complement. The only possibilities are empty and full. -/
theorem proper_zero {s : Finset (Site n)} (hne : s ≠ ∅) (hs : s ≠ Finset.univ) :
    spinSum s = 0 := by
  by_contra hnonzero
  have closed (x : Site n) (i : Dir) : x ∈ s ↔ Wilson.step x i ∈ s := by
    by_contra hh
    apply hnonzero
    rw [spinProduct]
    apply Finset.prod_eq_zero (Finset.mem_univ (x,i))
    rw [Fintype.sum_bool]
    by_cases hx : x ∈ s <;> by_cases hy : Wilson.step x i ∈ s <;>
      simp [hx,hy,sign,crossingFactor] at hh ⊢
  obtain ⟨x,hx⟩ := Finset.nonempty_iff_ne_empty.mpr hne
  exact hs (Finset.eq_univ_of_forall fun y =>
    (connected_sites (fun z => z ∈ s) closed x y).mp hx)

#print axioms sign_sq
#print axioms incident_sq
#print axioms local_weight
#print axioms incident_product
#print axioms spinProduct
#print axioms all_spins
#print axioms empty_spins
#print axioms proper_zero
end
end GapChain.ShortSteps
