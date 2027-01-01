import RadiusTriangular

/-! One oriented link per spatial direction, omitting the last time layer. Count the missing links explicitly. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Line
open Overlap.Two Tube

def baseSites (N : ℕ) [NeZero N] :=
  univ.filter (fun x : Site N => (x 3).val + 1 < N)

def temporal (N : ℕ) [NeZero N] := baseSites N ×ˢ ({3} : Finset (Fin 4))
def spatial (N : ℕ) [NeZero N] := baseSites N ×ˢ Iio (3 : Fin 4)

def F (N : ℕ) := N^4 - N^3

theorem time_step {x : Site N} (h : x ∈ baseSites N) :
    ((x + axisAt N 3 : Site N) 3).val = (x 3).val + 1 := by
  simpa [axisAt] using ZMod.val_natCast_of_lt (mem_filter.mp h).2

theorem time_off {x y : Site N} (h : x ∈ baseSites N) (e : (y 3).val ≤ (x 3).val) :
    x + axisAt N 3 ≠ y := by
  intro d
  have v := time_step h
  rw [d] at v
  omega

theorem card_sites (N : ℕ) [NeZero N] :
    (univ : Finset (Site N)).card = N^4 := by
  simp [Site,ZMod.card]

theorem card_open (N : ℕ) [NeZero N] : (baseSites N).card = F N := by
  let s := (baseSites N)ᶜ
  let pi := fun x : Site N => ![x 0,x 1,x 2]
  let f := fun a : Fin 3 → ZMod N => ![a 0,a 1,a 2,((N-1:ℕ) : ZMod N)]
  have np := NeZero.pos N
  have w : s.card = (univ : Finset (Fin 3 → ZMod N)).card := by
    apply card_bij' (fun x _ => pi x) (fun a _ => f a)
    · exact fun _ _ => mem_univ _
    · intro a _
      have v : (f a 3).val = N-1 := ZMod.val_natCast_of_lt (by omega)
      exact mem_compl.mpr fun t => by have := (mem_filter.mp t).2; omega
    · intro x hx
      have b : ¬(x 3).val + 1 < N :=
        fun h => mem_compl.mp hx (mem_filter.mpr ⟨mem_univ _,h⟩)
      have k := (x 3).val_lt
      have g : (x 3).val = N-1 := by omega
      funext j
      fin_cases j
      · rfl
      · rfl
      · rfl
      · change ((N-1:ℕ) : ZMod N) = x 3
        rw [← g,ZMod.natCast_zmod_val]
    intro a _
    funext i
    fin_cases i <;> rfl
  have v := card_add_card_compl (baseSites N)
  have u : s.card = N^3 := by simpa [ZMod.card] using w
  rw [← card_univ,card_sites,u] at v
  unfold F
  omega

theorem card_temporal (N : ℕ) [NeZero N] : (temporal N).card = F N := by
  rw [temporal,card_product,card_open,card_singleton,mul_one]

theorem card_spatial (N : ℕ) [NeZero N] : (spatial N).card = 3*F N := by
  rw [spatial,card_product,card_open,show (Iio (3 : Fin 4)).card = 3 by decide,mul_comm]


#print axioms time_step
#print axioms time_off
#print axioms card_open
#print axioms card_temporal
#print axioms card_spatial
end Line
end ObliqueWilson.Time.Staple.Radius
