import RadiusOriginAverage

/-! Any family of group variables that is triangular along open time chains integrates exactly. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Line
open Overlap.Two Tube

def level (e : Edge N) := (e.1 3).val

def triangular (s : Finset (Edge N)) (Y : Edge N → Field G N → G.Carrier) :=
  ∀ e ∈ s, ∀ k ∈ s, level e ≤ level k → ∀ t U,
    Y k (actAt e t U) = if k = e then t * Y k U else Y k U

def productW (β : ℝ) (s : Finset (Edge N)) (Y : Edge N → Field G N → G.Carrier) (U : Field G N) :=
  ∏ k ∈ s, oneWeight β (Y k U)

variable {s : Finset (Edge N)} {Y : Edge N → Field G N → G.Carrier}

omit [NeZero N] in
theorem product_cont (c : ∀ k ∈ s, Continuous (Y k)) : Continuous (productW β s Y) :=
  continuous_finsetProd _ (fun k h => (oneWeight_cont β).comp (c k h))

theorem triangular_int (c : ∀ k ∈ s, Continuous (Y k)) (w : triangular s Y) :
    (∫ U, productW β s Y U ∂base G N) = I β ^ s.card := by
  induction s using Finset.strongInductionOn with
  | _ s ih =>
    rcases s.eq_empty_or_nonempty with h|h
    · subst s
      simp [productW]
    obtain ⟨e,m,r⟩ := exists_min_image s level h
    have o := Finset.erase_ssubset m
    have l := erase_subset e s
    have z := ih _ o (fun k a => c k (l a))
      (fun k a j b => w k (l a) j (l b))
    have a (U : Field G N) (t : G.Carrier) :
        productW β s Y (actAt e t U) =
          oneWeight β (t*Y e U) * productW β (s.erase e) Y U := by
      unfold productW
      rw [← mul_prod_erase s (fun k => oneWeight β (Y k (actAt e t U))) m,
        w e m e m le_rfl t U,if_pos rfl]
      congr 1
      apply prod_congr rfl
      intro k hk
      rw [w e m k (l hk) (r k (l hk)) t U,if_neg (mem_erase.mp hk).1]
    rw [average_step β (product_cont β c) e (Y e) a,z,
      ← card_erase_add_one m,pow_succ']

def bare (e : Edge N) (U : Field G N) := U e.1 e.2

theorem bare_int (s : Finset (Edge N)) :
    (∫ U, productW β s bare U ∂base G N) = I β ^ s.card := by
  apply triangular_int
  · intro k _
    unfold bare
    fun_prop
  intro e _ k _ _ t U
  rfl


#print axioms product_cont
#print axioms triangular_int
#print axioms bare_int
end Line
end ObliqueWilson.Time.Staple.Radius
