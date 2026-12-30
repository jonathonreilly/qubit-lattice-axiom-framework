import WilsonTimeShape

/-!
Compare doubled steps by splitting each of the p increments
into two. The unshifted term cancels. In particular no bound
at coincidence enters the estimate starting at a = 0.
-/
noncomputable section
namespace ObliqueWilson.Time.Regular

variable (f : ℕ → ℝ) (h : ℕ)

theorem split (p a : ℕ) :
    block f (2*h) (p+1) a =
      block (fun x => f x - f (x+h)) (2*h) p a +
      block (fun x => f x - f (x+h)) (2*h) p (a+h) := by
  rw [swap,swap,show a+h+h = a+2*h by omega]
  change block f (2*h) p a - block f (2*h) p (a+2*h) = _
  ring

theorem doubling (p a : ℕ) {M : ℝ}
    (ok : ∀ x, a+h ≤ x → x ≤ a+p*h → block f h p x ≤ M) :
    block f (2*h) p a - block f h p a ≤ (2^p-1)*M := by
  induction p generalizing f a with
  | zero => simp [block]
  | succ p ih =>
    let g (x : ℕ) := f x - f (x+h)
    have e (x : ℕ) : block g h p x = block f h (p+1) x := swap f h p x h
    rw [Nat.succ_mul] at ok
    have u := ih g a (by intro x l r; rw [e]; exact ok _ l (by omega))
    have v := ih g (a+h) (by intro x l r; rw [e]; exact ok _ (by omega) (by omega))
    rw [e] at u v
    rw [split,pow_succ]
    change block g _ _ a + block g _ _ (a+h) - _ ≤ _
    linarith only [u,v,ok (a+h) le_rfl (by omega)]

def Q (p t : ℕ) := f 0 - block f t p 0

theorem compare {a b n p : ℕ} (S : Shape f a b n) (lo : a ≤ h) (hi : 2*p*h ≤ b)
    (pn : p < n) :
    Q f p h - Q f p (2*h) ≤ (2^p-1)*((h:ℝ)^p * diff f p h) := by
  rw [Q,Q,sub_sub_sub_cancel_left]
  apply doubling
  intro x l u
  have hi' : x+p*h ≤ b := by rw [mul_assoc] at hi; omega
  have low : h ≤ x := by omega
  exact (S.bound pn (lo.trans low) hi').2.trans
    (mul_le_mul_of_nonneg_left (S.desc pn lo low (by omega)) (by positivity))

theorem sandwich {a b n p : ℕ} (S : Shape f a b n) (lo : a ≤ h)
    (hi : (p+1)*h ≤ b) (pn : p < n) :
    f h ≤ Q f (p+1) h ∧ Q f (p+1) h ≤ (↑p+1:ℝ) * f h := by
  induction p with
  | zero => simp [Q,block]
  | succ p ih =>
    rw [Nat.succ_mul] at hi
    have w := S.coarse (h:=h) pn lo (by omega)
    obtain ⟨x,y⟩ := ih (by omega) (by omega)
    have eq : Q f (p+1+1) h = Q f (p+1) h + block f h (p+1) h := by
      change f 0 - (block f h (p+1) 0 - block f h (p+1) (0+h)) = f 0 - _ + _
      rw [zero_add]
      ring
    rw [eq,Nat.cast_succ]
    constructor <;> linarith only [x,y,w.1,w.2]

#print axioms split
#print axioms doubling
#print axioms compare
#print axioms sandwich
end ObliqueWilson.Time.Regular
