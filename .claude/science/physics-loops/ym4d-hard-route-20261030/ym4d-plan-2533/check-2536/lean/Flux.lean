import Std

/- Check 2536. Exact free-field value of PLAN's F reading at order zero, WITHOUT the Ward law, and of the curl by the
   spectral side (4). <T_a0(y)P(0)P(e)> = 8 D_g/pi^6 tr[tau^{a0} R(n)R(e) R(e-y)]/(|y|^4|e-y|^4), y = r n, R = I^I.
   The flux through |y|=r equals (16/r) * avg_{S^3} n_a tr[tau^{a0} R(n) R(e) R(e-rn)]|e-rn|^{-4}  in units p = D_g/pi^4.
   n = N/2 with N in Z[sqrt3]; first order in r' = r/2; S^3 average by the 5-node rule for axial polynomials of degree <= 9. -/
namespace Flux2536

structure Z3 where
  a : Int
  b : Int
deriving DecidableEq
def zadd (x y : Z3) : Z3 := ⟨x.a+y.a, x.b+y.b⟩
def zmul (x y : Z3) : Z3 := ⟨x.a*y.a+3*(x.b*y.b), x.a*y.b+x.b*y.a⟩
def zsc (c : Int) (x : Z3) : Z3 := ⟨c*x.a, c*x.b⟩
/-- first-order jets in r' -/
structure D where
  v : Z3
  e : Z3
deriving DecidableEq
def add (x y : D) : D := ⟨zadd x.v y.v, zadd x.e y.e⟩
def mul (x y : D) : D := ⟨zmul x.v y.v, zadd (zmul x.v y.e) (zmul x.e y.v)⟩
def sc (c : Int) (x : D) : D := ⟨zsc c x.v, zsc c x.e⟩
def cst (z : Z3) : D := ⟨z, ⟨0,0⟩⟩
def z0 : D := ⟨⟨0,0⟩,⟨0,0⟩⟩
def kr (i j : Nat) : Int := if i = j then 1 else 0

def fa : Nat → Nat | 0 => 0 | 1 => 0 | 2 => 0 | 3 => 1 | 4 => 1 | _ => 2
def fb : Nat → Nat | 0 => 1 | 1 => 2 | 2 => 3 | 3 => 2 | 4 => 3 | _ => 3

/-- node N = 2n = (C,S,0,0) -/
def comp (C S : Z3) : Nat → Z3 | 0 => C | 1 => S | _ => ⟨0,0⟩
/-- 4 I(n) -/
def J (C S : Z3) (i j : Nat) : Z3 := zadd ⟨4*kr i j,0⟩ (zsc (-2) (zmul (comp C S i) (comp C S j)))
/-- 16 R(n) -/
def Rn (C S : Z3) (f g : Nat) : D :=
  cst (zadd (zmul (J C S (fa f) (fa g)) (J C S (fb f) (fb g)))
            (zsc (-1) (zmul (J C S (fa f) (fb g)) (J C S (fb f) (fa g)))))
/-- R(e), diagonal: -1 on faces containing e, +1 otherwise -/
def Re (f : Nat) : Int := if fa f = 0 then -1 else 1
/-- x = e - r' N -/
def X (C S : Z3) (i : Nat) : D := ⟨⟨kr i 0,0⟩, zsc (-1) (comp C S i)⟩
def sum4 (f : Nat → D) : D := add (add (f 0) (f 1)) (add (f 2) (f 3))
def sum6 (f : Nat → D) : D := add (add (add (f 0) (f 1)) (add (f 2) (f 3))) (add (f 4) (f 5))
def nsq (C S : Z3) : D := sum4 (fun i => mul (X C S i) (X C S i))
def JX (C S : Z3) (i j : Nat) : D := add (sc (kr i j) (nsq C S)) (sc (-2) (mul (X C S i) (X C S j)))
/-- |x|^{-8} to first order: check below that nsq^4 times it is 1 -/
def inv8 (C : Z3) : D := ⟨⟨1,0⟩, zsc 8 C⟩
def RX (C S : Z3) (f g : Nat) : D :=
  mul (inv8 C) (add (mul (JX C S (fa f) (fa g)) (JX C S (fb f) (fb g)))
            (sc (-1) (mul (JX C S (fa f) (fb g)) (JX C S (fb f) (fa g)))))
/-- 2 tau^{00} = diag(-1 on time faces,+1 on space faces); 2 tau^{10}: T_10 = -(F_12 F_02 + F_13 F_03) -/
def tau2 (a i j : Nat) : Int :=
  if a = 0 then (if i = j then (if fa i = 0 then -1 else 1) else 0)
  else if (i,j) = (1,3) ∨ (i,j) = (3,1) ∨ (i,j) = (2,4) ∨ (i,j) = (4,2) then -1 else 0
def entry (C S : Z3) (a : Nat) : D :=
  sum6 fun i => sum6 fun j => if tau2 a i j = 0 then z0 else
    sc (tau2 a i j) (sum6 fun k => sc (Re k) (mul (Rn C S j k) (RX C S k i)))
def node (C S : Z3) : D := add (mul (cst C) (entry C S 0)) (mul (cst S) (entry C S 1))
def rule (g : Z3 → Z3 → D) : D :=
  add (add (add (sc 1 (g ⟨0,1⟩ ⟨1,0⟩)) (sc 3 (g ⟨1,0⟩ ⟨0,1⟩)))
           (add (sc 4 (g ⟨0,0⟩ ⟨2,0⟩)) (sc 3 (g ⟨-1,0⟩ ⟨0,1⟩)))) (sc 1 (g ⟨0,-1⟩ ⟨1,0⟩))
def pw (z : Z3) : Nat → Z3 | 0 => ⟨1,0⟩ | n+1 => zmul z (pw z n)

/-- The rule has the exact S^3 moments <c^0>,...,<c^6> = 1,0,1/4,0,1/8,0,5/64 (scaled by 12*2^m), nodes on the circle. -/
theorem moments :
    (List.range 7).map (fun m => (rule (fun C _ => cst (pw C m))).v) =
      [⟨12,0⟩,⟨0,0⟩,⟨12,0⟩,⟨0,0⟩,⟨24,0⟩,⟨0,0⟩,⟨60,0⟩] ∧
    (rule (fun C S => cst (zadd (zmul C C) (zmul S S)))).v = ⟨48,0⟩ := by
  decide +kernel
#print axioms moments

/-- inv8 is the inverse of |x|^8 to first order at every node. -/
theorem inverse : ∀ p ∈ [((⟨0,1⟩ : Z3),(⟨1,0⟩ : Z3)),(⟨1,0⟩,⟨0,1⟩),(⟨0,0⟩,⟨2,0⟩),(⟨-1,0⟩,⟨0,1⟩),(⟨0,-1⟩,⟨1,0⟩)],
    mul (inv8 p.1) (mul (mul (nsq p.1 p.2) (nsq p.1 p.2)) (mul (nsq p.1 p.2) (nsq p.1 p.2))) = cst ⟨1,0⟩ := by
  decide +kernel
#print axioms inverse

set_option maxRecDepth 100000 in
/-- Zeroth order vanishes; first order is 9216. Scale: (1/2 for n)(1/2 for tau)(1/16 for R(n))(1/2 for r')(1/12 for the rule) = 1/1536. -/
theorem flux : rule node = ⟨⟨0,0⟩,⟨9216,0⟩⟩ := by
  decide +kernel
#print axioms flux

/-- F_0/p = 16 * 9216/1536 = 96 = V_0/p, V_0 = d/dx |_{0} 12 (1-x)^{-8} = 12*8. The sign is plus. -/
theorem wardMatches : (16 : Int)*9216 = 96*1536 ∧ (12 : Int)*8 = 96 := by decide +kernel
#print axioms wardMatches

/-- Curl constant from the spectral side. Integrals of z^(mu-1)K_nu are 2^(mu-2) G((mu-nu)/2) G((mu+nu)/2).
    <T12T12> = 2 pi c (I61 + 2 I52 + (4/3) I43) = 1280 pi c must be 2p; the curl is 60 pi c I(7,3) = 46080 pi c; so Y_0 = 72 p. -/
def fact : Nat → Nat | 0 => 1 | n+1 => (n+1)*fact n
theorem spectral :
    3*(2*(2^5*fact 2*fact 3) + 4*(2^4*fact 1*fact 3)) + 8*(2^3*fact 0*fact 3) = 3*1280 ∧
    60*(2^5*fact 1*fact 4) = 46080 ∧ 46080*2 = 72*1280 := by
  decide +kernel
#print axioms spectral

end Flux2536
