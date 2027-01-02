import Std
namespace Joint

def sign (x : Bool) : Int := if x then 1 else -1
def mark (x z : Bool) := sign x * sign z
def sum2 (f : Bool → Int) := f false + f true
def retained (x _r : Bool) := sum2 (mark x)

theorem separate :
    (∀ x, sum2 (mark x) = 0) ∧
    (∀ z, sum2 (fun x => mark x z) = 0) := by decide
#print axioms separate

theorem erased :
    (∀ x r, retained x r = 0) ∧
    (∀ r, sum2 (fun x => retained x r) = 0) := by decide
#print axioms erased

theorem jointSquare : sum2 (fun x => sum2 (fun z => mark x z ^ 2)) = 4 := by decide
#print axioms jointSquare

end Joint
