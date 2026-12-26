import Std

-- Four axes 0 to 3. Face entries are ordered increasingly.
namespace Probe
def axes : List Nat := [0,1,2,3]
def faces : List (Nat × Nat) := [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]
def delta (a b : Nat) : Int := if a = b then 1 else 0
-- Four times pi^2 times the Hessian of the Green function at e_mu.
def hess (mu i j : Nat) : Int := -2 * delta i j + 8 * delta mu i * delta mu j
def curl (mu : Nat) (p q : Nat × Nat) : Int :=
  delta q.1 p.2 * hess mu p.1 q.2 - delta q.2 p.2 * hess mu p.1 q.1 -
  delta q.1 p.1 * hess mu p.2 q.2 + delta q.2 p.1 * hess mu p.2 q.1
def incident (mu : Nat) (p : Nat × Nat) : Int := delta mu p.1 + delta mu p.2
def signAt (mu : Nat) (p : Nat × Nat) := 1 - 2 * incident mu p

theorem face_table :
    (axes.all fun mu => faces.all fun p => faces.all fun q =>
      curl mu p q == (if p = q then 4 * signAt mu p else 0)) = true := by
  decide +kernel
#print axioms face_table

theorem two_contractions :
    (axes.all fun mu => (faces.map fun p => 2 * (signAt mu p)^2).sum == (12 : Int)) = true := by
  decide +kernel
#print axioms two_contractions

theorem one_contraction :
    (axes.all fun mu => faces.all fun p =>
      2 * (4 * signAt mu p) == 8 * (1 - 2 * incident mu p)) = true := by
  decide +kernel
#print axioms one_contraction

theorem normalization : (12 : Nat) = 4 * 3 ∧ (2 : Nat) * 4 = 8 := by
  decide +kernel
#print axioms normalization

theorem rest_identity (a b : Int) :
    3 * (2 * (a-b)) = 2 * (3*a + 6*b) - 18*b := by
  omega
#print axioms rest_identity

-- Coefficient of the traceless projection, multiplied by 3.
theorem rest_projector :
    (3 * (1+1) - (1-1)^2 : Int) = 6 ∧
    (3 * (1+1+1) - (1+1+1)^2 : Int) = 0 ∧
    (3 * 0 - 1 * 1 : Int) = -1 := by
  decide +kernel
#print axioms rest_projector

theorem stress_difference :
    (axes.all fun i => axes.all fun j => faces.all fun p =>
       4 * (signAt i p - signAt j p) ==
         8 * (incident j p - incident i p)) = true := by
  decide +kernel
#print axioms stress_difference

theorem profile_weights :
    (2 : Int) * 9 = 18 ∧ (6 : Int) * (-1) = -6 ∧
    (2 : Int) - 3 * 2 < 0 ∧ (2 : Int) - 3 * 2 + 18 > 0 := by
  decide +kernel
#print axioms profile_weights

-- Integer coefficients of the loss estimates after clearing denominators.
theorem lower_comparison (b n z : Int)
    (lo : b - 4*n ≤ 2*z) (hi : 2*z ≤ 4*b - n) :
    2*z ≥ 4*(b-n) - 3*b ∧ b-n ≥ 2*z - 3*b := by
  omega
#print axioms lower_comparison

theorem window_exponents :
    (4 : Int) - 2*3 < -1 ∧
    (4 : Int) + 3*3 - 16 < -1 ∧
    (4 : Int) + 3*3 - 8*32 < -1 ∧
    (32 : Nat) = 2*16 ∧
    (5 : Int) - 2*3 < 0 := by
  decide +kernel
#print axioms window_exponents

theorem shell_exponents :
    (4 : Int) - 1 + 3 = 6 ∧
    (6 : Int) + 4 = 2*5 ∧
    (2 : Int) * 5 = 10 ∧
    (20 : Int) = 2*10 ∧
    (3 : Int) + 3 = 6 ∧
    (7 : Int) - 8 = -1 := by
  decide +kernel
#print axioms shell_exponents

theorem projection_constants :
    (1/16 : Rat) + 1/16 = 1/8 ∧
    1 - ((1/8 : Rat) / (1/2))^2 ≥ 3/4 ∧
    (3/4 : Rat) - 1/4 = 1/2 ∧
    (2 : Rat) * (2 * (1/2)^2) = 1 ∧
    ((1/2 : Rat)^2) = 1/4 := by
  decide +kernel
#print axioms projection_constants

-- A = diag(-1,1,0,0). The sum over faces incident to a coordinate
-- of its two A-entries equals twice that coordinate's A-entry.
def shear (i : Nat) : Int := delta i 1 - delta i 0
theorem induced_trace :
    (axes.all fun i => (faces.map fun p =>
       incident i p * (shear p.1 + shear p.2)).sum == 2 * shear i) = true := by
  decide +kernel
#print axioms induced_trace

def angular : Rat := 2 - 4*(1/8 + 1/8) + 4*(3/80 + 3/80 - 2*(1/80))
theorem radial_coefficients :
    (1/8 : Rat)/10 = 1/80 ∧ (3 : Rat)*(1/8)/10 = 3/80 ∧
    angular = 6/5 ∧ 4*angular/3 = 8/5 ∧
    -(4*angular/3)/6 = -4/15 ∧ (4*angular:Rat) > 0 := by
  decide +kernel
#print axioms radial_coefficients

theorem logarithmic_tail :
    (5 : Int) - 6 = -1 ∧
    (2 : Int)*5 - 2*6 < 0 ∧
    (2 : Int)*3 < 8 ∧
    (4 : Int) + 3 = 7 ∧
    (1 : Rat)/(1/2)^2 = 4 := by
  decide +kernel
#print axioms logarithmic_tail
end Probe
