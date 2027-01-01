import PrepareEnergy
import PrepareCube

/-! A spatial edge may use several future or past segments. At a fixed
segment position only distinct starting sites have to commute. -/

noncomputable section
open Filter Topology
open scoped InnerProductSpace
namespace StressCharge.Preparation

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
open Finset

def Segment (v : H) (K : ℝ) (p q : Site → ℝ) : Prop :=
  ∃ (U : ℝ → Op H) (A B : Site → Op H),
    Positive U ∧ (∀ᶠ t in 𝓝[>] (0:ℝ), rate U v t ≤ K) ∧
    (∀ i, Change U (A i) (B i)) ∧
    (∀ i j, i ≠ j → ∀ x, B j (A i x) = A i (B j x)) ∧
    ∀ i, (p i - q i)^2 = reading (B i) v ^ 2

variable {v : H} {K : ℝ} {p q : Site → ℝ} {L : ℕ}

def Path (v : H) (K : ℝ) (L : ℕ) (p q : Site → ℝ) : Prop :=
  ∃ r : ℕ → Site → ℝ, r 0 = p ∧ r L = q ∧ ∀ j < L, Segment v K (r j) (r (j+1))

theorem Segment.cost (f : Segment v K p q) (hv : ‖v‖ = 1) (s : Finset Site) :
    ∑ i ∈ s, (p i - q i)^2 ≤ 8*K := by
  obtain ⟨U,A,B,pos,lim,chg,comm,e⟩ := f
  simp_rw [e]
  exact budget A B chg comm pos s v hv lim

theorem Path.cost (f : Path v K L p q) (hv : ‖v‖ = 1) (s : Finset Site) :
    ∑ i ∈ s, (p i - q i)^2 ≤ 8*(L:ℝ)^2*K := by
  obtain ⟨r,rfl,rfl,h⟩ := f
  let g := fun i j => r j i - r (j+1) i
  have step (i : Site) (_ : i ∈ s) :
      (r 0 i - r L i)^2 ≤ L * ∑ j ∈ range L, (g i j)^2 := by
    have u : ∑ j ∈ range L, g i j = r 0 i - r L i :=
      sum_range_sub' (fun j => r j i) L
    rw [← u]
    simpa only [card_range] using
      (sq_sum_le_card_mul_sum_sq (s := range L) (f := g i))
  refine (sum_le_sum step).trans ?_
  rw [← mul_sum,sum_comm]
  have u := sum_le_sum (s := range L) fun j m => (h j (mem_range.mp m)).cost hv s
  refine (mul_le_mul_of_nonneg_left u (Nat.cast_nonneg (α:=ℝ) L)).trans_eq ?_
  rw [sum_const,card_range,nsmul_eq_mul]
  ring

def Network (v : H) (K : ℝ) (L : ℕ) (p : Site → ℝ) : Prop :=
  ∀ a, AxisStep a → Path v K L p (fun i => p (i+a))

theorem Network.grid (f : Network v K L p) (hv : ‖v‖ = 1) :
    Grid p (8*(L:ℝ)^2*K) := by
  intro a ha n x y z
  let e : Site ↪ Site := ⟨fun i => (x+i.1,y+i.2.1,z+i.2.2),by
    rintro ⟨u,b,c⟩ ⟨u',b',c'⟩
    simp⟩
  have t := (f a ha).cost hv ((cube n).map e)
  rw [sum_map] at t
  exact t

theorem Network.limit (f : Network v K L p) (hv : ‖v‖ = 1)
    {n : ℕ} (hn : 0 < n) (h : 32768 * (L:ℝ)^2*K ≤ n)
    (close : ∀ a ∈ cube n, 3/4 ≤ p (patch n a)) :
    ∃ᶠ k in atTop, ∃ a ∈ cube k, 1/2 < p (patch k a) := by
  by_contra! far
  linarith only [capacity (f.grid hv) hn close far,h]

#print axioms Segment.cost
#print axioms Path.cost
#print axioms Network.grid
#print axioms Network.limit
end StressCharge.Preparation
