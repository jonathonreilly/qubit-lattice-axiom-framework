namespace R2456

theorem tilePowers (a b m n : Int) :
   (m*n^3) * a^4 = m*n*n*n*(a*a*a*a) ∧
   ((a^3)*m*b)*a = a^4*(m*b) := by grind
#print axioms tilePowers

theorem tileOffset (q x : Int) (h : -q ≤ x) (k : x ≤ q) (r : 3 ≤ q) :
    2*q+x ≥ 3 ∧ 2*q-x ≥ 3 ∧ 4*q=2*(2*q) := by omega
#print axioms tileOffset

theorem tilePressure (D B m l v : Int) :
    D^4 * B * l = D * D^3 * l * B ∧
    m * (v*B)^4 = m * v^4 * B^4 := by grind
#print axioms tilePressure

theorem tileArity :
    2^4=16 ∧ 4*2=8 ∧ 4 > 1 ∧ 3+1=4 ∧
    (4:Int)-2=2 ∧ 4*2=8 ∧ 4*3=12 := by decide
#print axioms tileArity

theorem tileRepeats (n r c : Int) :
    (2*n+c)-(2*n+2*r)=c-2*r := by omega
#print axioms tileRepeats

end R2456
