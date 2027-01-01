import Thermal.ReflectIndex

/-! The zeroth vertex belongs to both paths, with only one vertex weight.
Rotate the ring until a marked bond is opposite this vertex. -/

namespace GapChain.Thermal
noncomputable section
variable {I : Type*} {m : ℕ}

abbrev OddIndex (m : ℕ) := Fin (m+1+(m+1)+1)

def oddWord (A B : Fin (m+1) → I) (a : I) : OddIndex m → I :=
  Fin.cons (A 0) (joinWord (fun i => A i.succ) (fun i => B i.succ) a (B 0))

theorem odd_split (w : OddIndex m → I) : ∃ (A B : Fin (m+1) → I) (a : I), w = oddWord A B a := by
  obtain ⟨A,B,a,b,h⟩ := split_word (m := m) (fun i => w i.succ)
  refine ⟨Fin.cons (w 0) A,Fin.cons b B,a,?_⟩
  funext i
  cases i using Fin.cases with
  | zero => simp [oddWord]
  | succ i =>
    simp only [oddWord,Fin.cons_succ,Fin.cons_zero]
    exact congrFun h i

theorem odd_size (d : I → ℕ) (A B : Fin (m+1) → I) (a : I) :
    ∑ i, d (oddWord A B a i) = (∑ i, d (A i)) + (∑ i, d (B i)) + d a := by
  rw [Fin.sum_univ_succ,Fin.sum_univ_succ (fun i => d (A i)),Fin.sum_univ_succ (fun i => d (B i))]
  simp only [oddWord,Fin.cons_zero,Fin.cons_succ,word_size]
  omega

theorem odd_maximum [Fintype I] (o : I) (d : I → ℕ) (hd : ∀ i, d i = 0 ↔ i = o)
    (F : (OddIndex m → I) → ℝ)
    (hs : ∀ (w : OddIndex m → I) (r : OddIndex m), F (fun j => w (r+j)) = F w)
    (hr : ∀ (A B : Fin (m+1) → I) a, 2 * F (oddWord A B a) ≤
      F (oddWord A A o) + F (oddWord B B o)) (v : OddIndex m → I) :
    F v ≤ F (fun _ => o) := by
  classical
  let D (w : OddIndex m → I) := ∑ i, d (w i)
  obtain ⟨q,_,hq⟩ := Finset.univ.exists_max_image F ⟨v,Finset.mem_univ _⟩
  let S := Finset.univ.filter fun w => F w = F q
  have hqS : q ∈ S := Finset.mem_filter.mpr ⟨Finset.mem_univ _,rfl⟩
  obtain ⟨w,hw,hm⟩ := S.exists_min_image D ⟨q,hqS⟩
  have hw' : F w = F q := (Finset.mem_filter.mp hw).2
  have hmin (z) (hz : F z = F q) : D w ≤ D z :=
    hm z (Finset.mem_filter.mpr ⟨Finset.mem_univ _,hz⟩)
  let l : OddIndex m := (Fin.castAdd (m+1) (Fin.last m)).succ
  have hzero (r : OddIndex m) : w (r+l) = o := by
    obtain ⟨A,B,a,h⟩ := odd_split (m := m) (fun i => w (r+i))
    have hs' : F (oddWord A B a) = F q := by rw [← h,hs,hw']
    have hD : D (oddWord A B a) = D w := by
      rw [← h]
      exact Equiv.sum_comp (Equiv.addLeft r) (fun i => d (w i))
    have ha := hq (oddWord A A o) (Finset.mem_univ _)
    have hb := hq (oddWord B B o) (Finset.mem_univ _)
    have hh := hr A B a
    have hA := hmin (oddWord A A o) (by linarith only [hh,ha,hb,hs'])
    have hB := hmin (oddWord B B o) (by linarith only [hh,ha,hb,hs'])
    rw [← hD] at hA hB
    simp only [D,odd_size,(hd o).mpr rfl] at hA hB
    have ha0 : a = o := (hd a).mp (by omega)
    simpa only [l,oddWord,Fin.cons_succ,joinWord,Fin.addCases_left,Fin.snoc_last,ha0]
      using congrFun h l
  have he : w = (fun _ => o) := by
    funext i
    simpa using hzero (i-l)
  rw [← he,hw']
  exact hq v (Finset.mem_univ _)

#print axioms odd_split
#print axioms odd_size
#print axioms odd_maximum
end
end GapChain.Thermal
