import Thermal.GramBudget

namespace GapChain.Thermal
open Wilson Kernel
noncomputable section
variable {R : Box} {e a b : Edge R} {s : Finset (Edge R)}

def localDot (s : Finset (Edge R)) : PairFn (Slice R) :=
  ∑ k ∈ s, ∑ i : Fin 2, ∑ j : Fin 2,
    (gram (entryRe k i j) + gram (entryIm k i j))

theorem local_gram (s : Finset (Edge R)) : FiniteGram (localDot s) :=
  FiniteGram.sum _ _ fun _ _ => FiniteGram.sum _ _ fun _ _ =>
    FiniteGram.sum _ _ fun _ _ => (FiniteGram.atom _).add (FiniteGram.atom _)

theorem entry_control (he : e ∈ s) (i j : Fin 2) :
    Controls (localDot s) 1 (entryRe e i j) ∧ Controls (localDot s) 1 (entryIm e i j) := by
  constructor <;>
    refine gram_summand _ _ (fun _ _ => FiniteGram.sum _ _ fun _ _ =>
      FiniteGram.sum _ _ fun _ _ => (FiniteGram.atom _).add (FiniteGram.atom _)) he ?_ <;>
    refine gram_summand _ _ (fun _ _ => FiniteGram.sum _ _ fun _ _ =>
      (FiniteGram.atom _).add (FiniteGram.atom _)) (Finset.mem_univ i) ?_ <;>
    refine gram_summand _ _ (fun _ _ => (FiniteGram.atom _).add (FiniteGram.atom _))
      (Finset.mem_univ j) ?_ <;> simp [Controls,FiniteGram.atom]

def twoRe (a b : Edge R) (i j : Fin 2) : C(Slice R, ℝ) :=
  ∑ k : Fin 2, (entryRe a i k * entryRe b k j - entryIm a i k * entryIm b k j)

def twoIm (a b : Edge R) (i j : Fin 2) : C(Slice R, ℝ) :=
  ∑ k : Fin 2, (entryRe a i k * entryIm b k j + entryIm a i k * entryRe b k j)

theorem two_control (ha : a ∈ s) (hb : b ∈ s) (i j : Fin 2) :
    Controls (localDot s * localDot s) 16 (twoRe a b i j) ∧
    Controls (localDot s * localDot s) 16 (twoIm a b i j) := by
  rw [show (16:ℝ) = 4*(2*(1*1+1*1)) by norm_num]
  constructor
  · exact control_two fun k => controls_sub
      (controls_mul (entry_control ha i k).1 (entry_control hb k j).1)
      (controls_mul (entry_control ha i k).2 (entry_control hb k j).2)
  · exact control_two fun k => controls_add
      (controls_mul (entry_control ha i k).1 (entry_control hb k j).2)
      (controls_mul (entry_control ha i k).2 (entry_control hb k j).1)

def fourTrace (a b c d : Edge R) : C(Slice R, ℝ) :=
  (1/2:ℝ) • ∑ i : Fin 2, ∑ j : Fin 2,
    (twoRe a b i j * twoRe c d i j + twoIm a b i j * twoIm c d i j)

theorem fourTrace_apply (a b c d : Edge R) (x : Slice R) :
    fourTrace a b c d x = halfTrace (x a * x b * (x c * x d)⁻¹) := by
  rw [← halfTrace_inv,mul_inv_rev,inv_inv,halfTrace_mul_inv_entries]
  change _ = (∑ i, ∑ j, ((((x a).val * (x b).val) i j).re * (((x c).val * (x d).val) i j).re +
    (((x a).val * (x b).val) i j).im * (((x c).val * (x d).val) i j).im)) / 2
  rw [fourTrace,ContinuousMap.smul_apply,smul_eq_mul,one_div,mul_comm,← div_eq_mul_inv]
  congr 1

theorem four_control {c d : Edge R} (ha : a ∈ s) (hb : b ∈ s) (hc : c ∈ s) (hd : d ∈ s) :
    Controls (localDot s ^ 4) 4096 (fourTrace a b c d) := by
  rw [show (4096:ℝ) = (1/2)^2*(4*(4*(2*(16*16+16*16)))) by norm_num,
    show localDot s ^ 4 = (localDot s * localDot s)*(localDot s * localDot s) by ring]
  exact controls_scale (control_two fun i => control_two fun j => controls_add
    (controls_mul (two_control ha hb i j).1 (two_control hc hd i j).1)
    (controls_mul (two_control ha hb i j).2 (two_control hc hd i j).2)) _

#print axioms local_gram
#print axioms entry_control
#print axioms two_control
#print axioms fourTrace_apply
#print axioms four_control
end
end GapChain.Thermal
