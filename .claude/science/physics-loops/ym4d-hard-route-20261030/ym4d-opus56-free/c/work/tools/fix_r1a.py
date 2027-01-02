import io
p='anchor3/r1.md'
s=io.open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    assert c==n,(c,a[:90])
    s=s.replace(a,b)
# torus T -> 𝖳
rep("**B.2 Two consequences of positivity.** Let T = Z_{n_0}×Z_{n_1}","**B.2 Two consequences of positivity.** Let 𝖳 = Z_{n_0}×Z_{n_1}")
rep("the probability in the model of Theorem B on T.","the probability in the model of Theorem B on 𝖳.")
rep("For k ∈ Λ let r_k: Q → T be the map","For k ∈ Λ let r_k: Q → 𝖳 be the map")
rep("If a point of T is r_k(z) and r_{k'}(z'), then z = z'. So every function c on Q defines a function c* on T by c*(r_k(z)) = c(z).","If a point of 𝖳 is r_k(z) and also r_{k'}(z'), then z = z'. So every function c on Q defines a function c* on 𝖳 by c*(r_k(z)) = c(z).")
rep("So c* is defined on T, and","So c* is defined on 𝖳, and")
rep("Let V = sZ_{N_0}×sZ_{N_1} ⊂ T be","Let V = sZ_{N_0}×sZ_{N_1} ⊂ 𝖳 be")
# Q of Lemma A.4 -> 𝖰
rep("We construct a finite family (f_i) of functions vanishing on ∂Q with Q := Σ_iS(f_i,f̄_i) = -iλh on E_Q, and apply Lemma A.4.","We construct a finite family (f_i) of functions vanishing on ∂Q for which 𝖰 := Σ_iS(f_i,f̄_i) (the function called Q in Lemma A.4) equals -iλh on E_Q, and apply Lemma A.4.")
rep("For the whole family Q = -iλh.","For the whole family 𝖰 = -iλh.")
rep("Lemma A.4 now gives λ²R(h,h) = R(Q,Q̄) <= C(1+b)²λ. ∎","Lemma A.4, with its last sum estimated in this way, gives λ²R(h,h) = R(𝖰,𝖰̄) <= C(1+b)²λ. ∎")
rep("*‖T‖² <= Cλ.* Let T_q be the part of T from the functions f_{q,·}, T_c the part from the f_e.","*‖T‖² <= Cλ for the T of Lemma A.4.* Let T_q be the part of T from the functions f_{q,·}, T_c the part from the f_e.")
# line product P(x) -> 𝖫(x)
rep("let P(x) be the ordered product of the R link variables on the straight line from (x,y) to (x,y+Re_i). Then |<½tr P(x)P(x+Te_0)^{-1}>| <= C·4^{-T/s}.","let 𝖫(x) be the ordered product of the R link variables on the straight line from (x,y) to (x,y+Re_i). Then |<½tr 𝖫(x)𝖫(x+Te_0)^{-1}>| <= C·4^{-T/s}.")
rep("½tr PP'^{-1} = ½Σ_{a,b}P_{ab}P̄'_{ab}, and P_{ab}(x) is multiplied by e^{∓iκ/2} when g = e^{κJ_3} acts at y. In the expansion of B.5 the function O = P_{ab}(x) depends only on α_{X_0} and O' = P̄_{ab}(x+Te_0) only on α_{X_j}, α_{X_{j+1}}. So |E OO'| is at most the probability that X_0 is equivalent to X_j or X_{j+1},",
    "½tr 𝖫(x)𝖫(x')^{-1} = ½Σ_{a,b}𝖫_{ab}(x)𝖫̄_{ab}(x'), and 𝖫_{ab}(x) is multiplied by e^{∓iκ/2} when g = e^{κJ_3} acts at y (R < M_i, so only the first link of the line contains y). In the expansion of B.5 the function O = 𝖫_{ab}(x) depends on α only through α_{X_0}, and O' = 𝖫̄_{ab}(x+Te_0) only through α_{X_j}, α_{X_{j+1}}. As before |E OO'| is at most the 𝐏-probability that X_0 is equivalent to X_j or X_{j+1},")
# subset of cells
rep("all even N_0, N_1 and all 𝒦' ⊂ Λ: P(C_k is bad for all k ∈ 𝒦') <= ζ^{|𝒦'|}.","all even N_0, N_1 and all Λ' ⊂ Λ: P(C_k is bad for all k ∈ Λ') <= ζ^{|Λ'|}.")
rep('with F_k the indicator of "bad" for k ∈ 𝒦\' and 1 otherwise, the probability in the proposition is at most P(all cells are bad)^{|𝒦\'|/N}.','with F_k the indicator of "bad" for k ∈ Λ\' and 1 otherwise, the probability in the proposition is at most P(all cells are bad)^{|Λ\'|/N}.')
rep("<= Σ_{𝒦'}ε^{l-|𝒦'|}ζ^{|𝒦'|} = (ε+ζ)^l = 32^{-l}.","<= Σ_{Λ'⊂{k_1,...,k_l}}ε^{l-|Λ'|}ζ^{|Λ'|} = (ε+ζ)^l = 32^{-l}.")
# ring edge sum
rep("exp(-K𝖡'+O(bK²N/s)), 𝖡' = Σ_{e⊂Γ}(dF*)_eX_e(J).","exp(-K𝖦+O(bK²N/s)), 𝖦 = Σ_{e⊂Γ}(dF*)_eX_e(J).")
rep("ρ(e^{-KF*J}σ)/ρ(σ) >= (½aK)^Ne^{-K𝖡'-CN}. The expectation of the left side is 1, as ν is invariant. Hence P(𝒟 and K𝖡' <= N) <= (C/(aK))^N. By Lemma B.1, P(K𝖡' > N)","ρ(e^{-KF*J}σ)/ρ(σ) >= (½aK)^Ne^{-K𝖦-CN}. The expectation of the left side is 1, as ν is invariant. Hence P(𝒟 and K𝖦 <= N) <= (C/(aK))^N. By Lemma B.1, P(K𝖦 > N)")
# elementary events: every alternative counts
rep("Let a, ε_1 > 0. The elementary events for ω are\n(E1) |Σ_{e⊂ι'}(dη)_eX_e(J_3)| >= ε_1 for one of the four sides ι' of Q, where","Let a, ε_1 > 0. The elementary events for ω are the following; every choice of a side, a sign, ι, w, β, i and one of the two alternatives in (E2) counts as one event.\n(E1) ±Σ_{e⊂ι'}(dη)_eX_e(J_3) >= ε_1 for a side ι' of Q, where")
rep("(E2) v(F_i,J^{(i)};c^{i-1}ω) <= -a or v(-F_i,J^{(i)};c^iω) <= -a for one of the choices of ι, w, β and i ∈ {1,...,4}.","(E2) v(F_i,J^{(i)};c^{i-1}ω) <= -a, or v(-F_i,J^{(i)};c^iω) <= -a, with i ∈ {1,...,4}.")
rep("So the event with the sum >= ε_1 (or <= -ε_1) in all cells implies X(A) >= ε_1N","So the event (E1) with a fixed side and sign in all cells implies X(A) >= ε_1N")
rep("With κ = cε_1s/b this gives P_i^{1/N} <= 2exp(-cε_1²s/b).","With κ = cε_1s/b this gives P_i^{1/N} <= exp(-cε_1²s/b).")
# direction of the substitution
rep("By the substitution σ_x → c*_xσ_x in the interiors of the cells, 𝓡 = E[e^{H(A)} | σ|_Γ] with","By the substitution σ_x → c*_x^{-1}σ_x in the interiors of the cells, 𝓡 = E[e^{H(A)} | σ|_Γ] with")
# reflection invariance of Z_Q
rep("Let 𝒵(ω) = Z_Q(ω)Π_{e⊂∂Q}w(ω_x,ω_y)^{1/2}." if s.count("Let 𝒵(ω) = Z_Q(ω)Π_{e⊂∂Q}w(ω_x,ω_y)^{1/2}.") else "For ω ∈ 𝒮^{∂Q} let 𝒵(ω) = Z_Q(ω)Π_{e⊂∂Q}w(ω_x,ω_y)^{1/2}.","For ω ∈ 𝒮^{∂Q} let 𝒵(ω) = Z_Q(ω)Π_{e⊂∂Q}w(ω_x,ω_y)^{1/2}; by (W1) it is invariant under the reflections of Q.")
# order of O and its conjugate
rep("Let O be bounded with charge M ≠ 0. Take O' = Ō (complex conjugate) in (B.4), keep j and let N_0 → ∞:","Let O be bounded with charge M ≠ 0. Then Ō has charge -M. Use (B.4) with Ō in place of O and with O' = O, keep j and let N_0 → ∞:")
# countable set
rep("the infimum can be taken over a countable dense set, since ℓ is continuous from the right).","the infimum over the α with rational α_X/π is the same, because ℓ is continuous from the right and the four differences that enter can be approached from the right at the same time; so m_k is measurable).")
# simple groups
rep("and to principal chiral models of any compact simple group (use several SU(2) subgroups).","and to principal chiral models of any compact simple group (restrict the action to one SU(2) subgroup; it acts non-trivially in every non-trivial irreducible representation).")
# van Enter - Shlosman wording
rep("p large. These satisfy (W1) - (W3). So Theorem B holds there at every β, while at the transition the invariant sector has no volume-uniform gap. For the Wilson weight one needs more information; at β_T = 0 this is Lemma A.2, which has no analogue for β_T > 0 here.",
    "p large. These satisfy (W1) - (W3), so Theorem B holds there at every β, although at the transition an invariant observable, the energy density, takes two different values in two coexisting phases. For the Wilson weight one needs more information. At β_T = 0 this is Lemma A.2; I know of no substitute for β_T > 0.")
io.open(p,'w',encoding='utf-8').write(s)
print("ok",len(s))
