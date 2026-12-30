import WilsonStarLimit

/-!
A turn-odd difference of closed Wilson loops. Each is a square
of side two based at −2e₂, with exactly one link out of 0.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Local.Star.Closed
open Fold

variable {G : GaugeModel} {N : ℕ}

def foot (N : ℕ) : Site N := 0 - tip N 2 - tip N 2

def corner (N : ℕ) (a : Fin 4) := foot N + tip N a + tip N a

def path (U : Field G N) (x : Site N) (a : Fin 4) := U x a * U (x + tip N a) a

def loop (a : Fin 4) (U : Field G N) :=
  G.normalizedRealTrace (path U (foot N) 2 * path U 0 a *
    (path U (corner N a) 2)⁻¹ * (path U (foot N) a)⁻¹)

def input (U : Field G N) := (loop 1 U - loop 0 U)/2

theorem cont (ct : Continuous G.normalizedRealTrace) : Continuous (input (G := G) (N := N)) := by
  have h (a : Fin 4) : Continuous (loop (G := G) (N := N) a) := by
    unfold loop path
    fun_prop
  exact ((h 1).sub (h 0)).div_const _

theorem exchange (U : Field G N) : input (turn U) = -input U := by
  have h (a : Fin 4) : loop a (turn U) = loop (axis a) U := by
    simp only [loop,path,foot,corner,tip,turn,mirror_zero,mirror_add,mirror_sub,mirror_step,
      show axis 2 = 2 by decide]
  rw [input,input,h,h,show axis 0 = 1 by decide,show axis 1 = 0 by decide]
  ring

theorem path_change (h : Site N → G.Carrier) (U : Field G N) (x : Site N) (a : Fin 4) :
    path (gauge h U) x a = h x * path U x a * (h (x + tip N a + tip N a))⁻¹ := by
  unfold path Fold.gauge tip
  group

theorem loop_fixed (cy : Cyclic G) (h : Site N → G.Carrier) (U : Field G N) (a : Fin 4) :
    loop a (gauge h U) = loop a U := by
  let A := path U (foot N) 2 * path U 0 a *
    (path U (corner N a) 2)⁻¹ * (path U (foot N) a)⁻¹
  have e : path (gauge h U) (foot N) 2 * path (gauge h U) 0 a *
      (path (gauge h U) (corner N a) 2)⁻¹ * (path (gauge h U) (foot N) a)⁻¹ =
      h (foot N) * (A * (h (foot N))⁻¹) := by
    simp only [path_change,show foot N + tip N 2 + tip N 2 = 0 by unfold foot; abel,
      show corner N a + tip N 2 + tip N 2 = 0 + tip N a + tip N a by unfold corner foot; abel,
      ← show corner N a = foot N + tip N a + tip N a from rfl]
    unfold A
    group
  rw [loop,e,cy,mul_assoc,inv_mul_cancel,mul_one]
  rfl

theorem fixed (cy : Cyclic G) (h : Site N → G.Carrier) (U : Field G N) :
    input (gauge h U) = input U := by rw [input,loop_fixed cy,loop_fixed cy,input]

theorem bound (tr : ∀ g, |G.normalizedRealTrace g| ≤ 1) (U : Field G N) : |input U| ≤ 1 := by
  have b (a : Fin 4) : |loop a U| ≤ 1 := tr _
  rw [input,abs_le]
  constructor <;> linarith only [abs_le.mp (b 1),abs_le.mp (b 0)]

#print axioms exchange
#print axioms fixed
#print axioms bound
end ObliqueWilson.Local.Star.Closed
