# applies the six minor points of referee 13 to anchor3/r3.md (run once)
import io
p='anchor3/r3.md'
s=open(p,encoding='utf-8').read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:80])
    s=s.replace(a,b)
# 6 notation
rep("(In this section θ_0, θ_1 are angles, not reflections.)",
    "(In this section θ_0, θ_1 are angles, not reflections; 𝒟 is a set of directions, not the event in step (5) of B.4; N = N_0N_1 is the number of cells, while 2sN is the set of the multiples of 2s.)")
# 1 constant, 3 n_mu >= 2
rep("**Proposition B.5.** Let the assumptions of Theorem 5 hold and y ∈ Y_0.",
    "**Proposition B.5.** Let the assumptions of Theorem 5 hold, where C is so large that s >= exp(C(1+β_M)²) is allowed in Proposition B.4 for ε = ζ = 1/64 and b = max(1,𝖽β_M) (this is the constant which the proofs of Theorems B, 4 and 5 use). Let y ∈ Y_0.")
rep("Then Z_y(a) <= Z_y(1) for every a (and all n_0, n_1).",
    "Then Z_y(a) <= Z_y(1) for every a (and all n_0, n_1 >= 2).")
# 5 prolonged
rep("so a chain in K̂ from k̂ to k̂', prolonged by this translate, shows that p_μ = 0 for μ ∈ 𝒟.",
    "so a chain in K̂ from k̂ to k̂', prolonged by this translate if it is not k̂' itself, shows that p_μ = 0 for μ ∈ 𝒟.")
# 4 positivity
rep("and T^{n_0} >= 0 by 1.1.",
    "and T^{n_0} >= 0, because T = 𝒱^{1/2}𝒦'𝒱^{1/2} with 𝒦' >= 0 (item 1 of B.8).")
# 2 box test
rep("The same proof applies to the model of Theorem 4 with every ν, with Y in place of Y_0. So on the face β_L = ∞, for every β_T, all states with static charges together contribute at most the fraction |Y|(N/6)4^{-n_0/s} to the partition function. In boxes in which this is small, for both longitudinal directions, the box test of Theorem 1 is on the face a test on the gauge invariant states alone.",
    "The same proof applies to the model of Theorem 4 with every ν, with t >= 0 in place of T and Y in place of Y_0. So on the face β_L = ∞, for every β_T, all states with static charges together contribute at most the fraction |Y|(N/6)4^{-n_0/s} to the partition function Tr t^{n_0}, and the same holds in direction 1.\n"
    "In the directions i >= 2 there is nothing to show: T_i contains the integral over the links U_i(x,y) between two slices, and the substitution U_i(x,y) → U_i(x,y)h_y^{-1}, with h_y independent of x, does not change their weights w_{β_M}(U_i(x+e_μ,y)U_i(x,y)^{-1}). So T_i is 0 on the functions orthogonal to those invariant under the rotations h.\n"
    "Now let δ < 1 be a bound for the above fractions in the boxes (n_i;2n_j) and (2n_i;2n_j), i = 0, 1, of the test in Theorem 1 (each with its own |Y| and N, and with longitudinal sides in 2sN). If the states with static charges are left out, the brackets 2 log Z(n_i;2n_j) - log Z(2n_i;2n_j) change by at most 2δ/(1-δ) for i = 0, 1 and not at all for i >= 2. So in boxes in which δ is much smaller than 1/100 the box test is on the face a test on the gauge invariant states alone.")
open(p,'w',encoding='utf-8').write(s)
print('ok')
