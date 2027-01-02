# applies the points of referee 8 to r2.md and r3.md (run once)
import sys
base=sys.argv[1]
def rd(p): return open(base+'/'+p,encoding='utf-8').read()
def wr(p,s): open(base+'/'+p,'w',encoding='utf-8').write(s)
def rep(s,a,b,n=1):
    assert s.count(a)==n, (s.count(a),a[:80])
    return s.replace(a,b)

s=rd('r2.md')
# notation: background eta -> 𝐮, time T in (b) -> t_0
s=s.replace('η','𝐮')
s=rep(s,'(b) Let n_0, n_1 ∈ 2sN, 0 <= T <= n_0/2, 1 <= R < M_i, and let y and y+Re_i be in Y_0. Then the Wilson loop with the corners x, x+Te_0 over y and over y+Re_i satisfies |<½tr 𝖫(x)𝖫(x+Te_0)^{-1}>| <= 8·4^{-T/s}, with 𝖫 as in Theorem 4.',
 '(b) Let n_0, n_1 ∈ 2sN, 0 <= t_0 <= n_0/2, 1 <= R < M_i, and let y and y+Re_i be in Y_0. Then the Wilson loop with the corners x, x+t_0e_0 over y and over y+Re_i satisfies |<½tr 𝖫(x)𝖫(x+t_0e_0)^{-1}>| <= 8·4^{-t_0/s}, with 𝖫 as in Theorem 4.')
s=rep(s,"For (b) use (ii) with O = 𝖫_{mm'}(x), O' = 𝖫̄_{mm'}(x+Te_0) as in B.6.","For (b) use (ii) with O = 𝖫_{mm'}(x), O' = 𝖫̄_{mm'}(x+t_0e_0) as in B.6.")
s=rep(s,'for T <= min(n_0,n_1)/3 it gives','for t_0 <= min(n_0,n_1)/3 it gives')
# point 2
s=rep(s,'The proof of Theorem B allows any further variables on which the rotations do not act. This gives',
 'The proof of Theorem B allows further variables on which the rotations do not act, if the joint law is symmetric under the reflections in both directions and the operator between two slices is still >= 0. (For a fixed background Lemma B.1 is false.) This gives')
# point 1
s=rep(s,'For fixed 𝐮 this is a model as in Theorem B, with weights that depend on the edge. E and P now refer to the joint law of (σ,𝐮). We go through the proof.',
 'For fixed 𝐮 this is a model as in Theorem B, with weights that depend on the edge. But (W1) and (W2) do not hold for fixed 𝐮. In place of (W1) there is a rule for the reflections θ of 𝖳: if θ also acts on the background, by U_ℓ(x) → U_ℓ(θx) and, for the links in the longitudinal directions, by moving them and inverting those whose orientation is reversed, then\n'
 '(B.7) w_e(σ,σ\';𝐮) = w_{θe}(σ\',σ;θ𝐮) if θ reverses e, w_e(σ,σ\';𝐮) = w_{θe}(σ,σ\';θ𝐮) if not, and W_0(θ𝐮) = W_0(𝐮), ν_{θx}^{θ𝐮} = ν_x^𝐮,\n'
 'because the w_β are class functions with w_β(U) = w_β(U^{-1}). (B.7) replaces (W1) at three places: in Lemma B.2 (the kernel of the reflected strip is the adjoint one), for the invariance of the cell function 𝒵 under reflections, and in step (4) of B.4 (X_e(J) changes its sign). (W2) is replaced by 𝒦\' >= 0 in item 1.\n'
 'E and P now refer to the joint law of (σ,𝐮). We go through the proof.')
s=rep(s,'A reflection maps an edge to an edge with the opposite orientation, and U_μ to its inverse; the total weight is invariant, because the w_β are class functions with w_β(U) = w_β(U^{-1}). In the proof',
 'The total weight is invariant under the reflections by (B.7). In the proof')
# points 5,6,7,8
s=rep(s,'For d = 3 the frozen links lie in a plane, a wall with Dirichlet conditions; SU(2) acts there as a global symmetry.',
 'For d = 3 the frozen links lie in a plane, a wall with Dirichlet conditions; SU(2) acts there as a global symmetry. (There are even two such symmetries, because without transverse plaquettes U_2(x,y) → gU_2(x,y) and U_2(x,y-e_2) → U_2(x,y-e_2)g^{-1} are separate symmetries of the weight. The same proof with one link as the spin applies to each of them.)')
s=rep(s,'charge on the wall or on the wire costs an energy that does not go to zero as the volume grows.',
 'charge on the wall or on the wire costs an energy that stays above (log 4)/s as the volume grows (through sides n_1 ∈ 2sN).')
s=rep(s,'(For U(1) and a single frozen site (a) is empty: a constant rotation at y is undone by gauge rotations at the other sites. For two neighbouring frozen sites I expect it to be false at weak coupling.)',
 '(For U(1) and a single frozen site (a) is empty: a constant rotation at y is undone by gauge rotations at the other sites. For the same reason, applied to the rotation by -1, (a) with a single frozen site is a statement on integer spins only. For U(1) and two neighbouring frozen sites y, y+e_i it is false at large β_M: by Ginibre\'s inequality the correlation <cos(θ_x-θ_{x\'})> of the link U_{(y,i)} = e^{iθ} is at least that of the XY model with coupling β_M, which has a lower bound by a power of the distance (Fröhlich-Spencer).)')
# point 9
s=rep(s,'**Corollary (d = 3: the vacuum functional near zero field).**','**Corollary (d = 3: the vacuum functional at zero field).**')
# point 3
s=rep(s,'and the same for 2 log Ω. Here |e-e\'| is the distance of the starting points of the edges.',
 'and the same for 2 log Ω. Here |e-e\'| is the distance of the starting points of the edges. For three different edges, not all in one plaquette, the mixed third derivative at A = 0 is at most C(1+β_M)³4^{-D/s}|B||B\'||B\'\'|, where D is the largest distance of one of them from the two others; if two of the three edges coincide, it is 0.')
s=rep(s,"By (B.4), |c| <= ½(2b)²·2·4^{4-|e-e'|/s}. ∎",
 "By (B.4), |c| <= ½(2b)²·2·4^{4-|e-e'|/s}.\n"
 "*Third order.* For different edges the derivative is E X_e(B)X_{e'}(B')X_{e''}(B''), as E X = 0. By the invariance E X_e(J_a)X_{e'}(J_b)X_{e''}(J_c) = tε_{abc}, and |t| = ½|E X_e(J_+)X_{e'}(J_-)X_{e''}(J_3)|. Let e be the edge at distance D from the others and use the last argument with O = X_e(J_+) and O' = X_{e'}(J_-)X_{e''}(J_3), a function of the spins and of 𝐮 over two closed cells. If two edges coincide, the derivative is a trilinear form in (B,B',B'') that is invariant and symmetric in two arguments; a multiple of ε_{abc} with this symmetry is 0.\n"
 "*The limit.* Let k_a = T_2(·,a). Then Z(a) = <k_a,T_2^{M_2-2}k_a>, a ↦ k_a ∈ L² is infinitely differentiable, λΩ(a) = <k_a,Ω> with λ the top eigenvalue of T_2, and (T_2/λ)^{M_2-2} → |Ω><Ω| in norm. So λ^{-M_2}Z(a) and its derivatives converge to Ω(a)² and its derivatives, and the bounds pass to 2 log Ω. ∎")
s=rep(s,'(B.5) says that to second order at zero field its logarithm is exponentially local,','The Corollary says that to third order at zero field its logarithm is exponentially local,')
s=rep(s,'But the argument needs it for typical fields, and at the physical scale. (B.5) gives neither, and the higher derivatives at zero field contain neutral quantities and are not controlled.',
 'But the argument needs it for typical fields, and at the physical scale. The Corollary gives neither. From the fourth order on the derivatives at zero field contain correlations of neutral pairs, for example of X_e(B)² and X_{e\'}(B)², and are not controlled.')
wr('r2.md',s)

r=rd('r3.md')
r=r.replace('η','𝐮')
wr('r3.md',r)
print('ok')
