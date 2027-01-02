import os,sys
d=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','new')
def rep(f,old,new):
    p=os.path.join(d,f); t=open(p).read(); assert t.count(old)==1,(f,t.count(old),old[:80]); open(p,'w').write(t.replace(old,new))
def cut(f,start,end,new):
    p=os.path.join(d,f); t=open(p).read(); assert t.count(start)==1,(f,'start',t.count(start)); a=t.index(start); assert t.count(end)==1,(f,'end',t.count(end)); b=t.index(end)+len(end); assert b>a; open(p,'w').write(t[:a]+new+t[b:])

# ---- Proposition 7.2: new statement and proof ----
new=r'''**Proposition 7.2.** Let w >= 2, t > 2w and k >= 2 be integers, M = Z_t and ze = min(1, Z_{2kt}^sig). If P_{2t}(|S_{2t}| > del) <= eps, then P_{2kt}^sig(|S_{2kt}| > 9 k del) <= 30 k M^{3/2} ze^{-1} eps^{1/28}.

*Proof.* (i) *Normalisation.* Let K_n be the kernel of T^n, rho(x) = K_t(x,x)^{1/2}, dmu = rho^2 dx and k_n(x,y) = K_n(x,y)/(rho(x) rho(y)). Then mu(Om) = M, and k_m and k_n compose to k_{m+n} by integration with respect to mu. For n >= t we have 0 < k_n <= 1, because K_n(x,y)^2 <= K_n(x,x) K_n(y,y) and T^n <= T^t.
If a loop is cut at some states, its weight is the product of the k's of the arcs with respect to mu. For every n >= 1, int int k_n dmu dmu = <rho, T^n rho> <= |rho|^2 = M.
A *fragment* p at x is a path of length w that starts at x; l(p) is its end. Let m_x(dp) be the measure on fragments for which the paths of length n > w from x to y have the marginal m_x(dp) k_{n-w}(l(p), y). Its mass is g(x) = (T^w rho)(x)/rho(x), so int int g(x) k_n(x,y) dmu dmu = <T^w rho, T^n rho> <= M.

(ii) *Junctions.* Cut a loop into arcs of length t. The terms o_j with j at distance <= w/2 from a cut depend only on the two fragments p, q that leave the cut; call their sum J(p,q). By reversal J(p,q) = J(q,p), and J is the same function at every cut. The other terms of an arc A have a sum in(A), which does not change when A is reversed. For fragments at the same x put mix(p,p';q,q') = J(p,q) - J(p,q') - J(p',q) + J(p',q').

(iii) *Four bridges of equal length.* For n >= t take x, y with the measure dmu dmu and between them four independent paths A_1, ..., A_4 of length n with their unnormalised weights. Call this measure I_n. Its mass is int int k_n^4 <= int int k_n^2 = Z_{2n} <= M.
For bounded functions G, G' of four fragments, int G(first fragments) G'(last fragments, reversed) dI_n = <Psi_G, R_n Psi_{G'}> with R_n = T^{n-2w} (x) T^{n-2w} (x) T^{n-2w} (x) T^{n-2w} on L^2(Om^4), where Psi_G is the integral of G over x and over the fragments with given ends. Since 0 <= T <= 1, *<Psi_G, R_n Psi_G> does not increase with n.*
Now let n = t. For i = 1,2 and j = 3,4 the loop formed by A_i and A_j has a marginal <= Z_{2t} P_{2t}, because the k's of the other two paths are <= 1. In the mixed difference of the four loop sums all in(A_i) cancel and mix_x + mix_y remains: mix_x = mix(p_1,p_2;p_3,p_4) with the first fragments, mix_y the same function of the last fragments, reversed.
If the four loop sums are <= del in absolute value, then |mix_x + mix_y| <= 4 del. So I_t(mix_x > 2 del and mix_y > 2 del) <= 4 M eps. By the monotonicity this holds for I_n with every n >= t as well. By the Cauchy-Schwarz inequality I_n(mix_x > 2 del)^2 <= I_n(mix_x > 2 del and mix_y > 2 del) I_n(1) <= 4 M^2 eps. Exchanging p_1 and p_2 changes the sign of mix_x, so

  I_n(|mix_x| > 2 del) <= 4 M eps^{1/2} for all n >= t.     (5.2)

(iv) *The loop of length 4t.* Let x, y, v, z be its states at the times 0, t, 2t, 3t. Given them, a fragment at x towards y has the law nu_{xy}(dp) = m_x(dp) k_{t-w}(l(p),y)/k_t(x,y), and one towards z the law nu_{xz}. Take four independent fragments p_1, ..., p_4 at x, two towards y and two towards z, and let mix be their mixed difference in any order. Then for 0 < la <= 1

  P_{4t}(|mix| > 2 del) <= 6 la M + 4 la^{-6} M eps^{1/2}.     (5.3)

First discard the six events {k_t(x,y) < la}, {k_t(x,z) < la}, {k_{2t-w}(l(p_j),v) < la}, j = 1..4. Each has probability <= la M. For the first, bound the factor k_t(x,y) in the density k_t(x,y) k_t(y,v) k_t(v,z) k_t(z,x)/Z_{4t} by la; the rest integrates to <rho, T^{3t} rho>. For the others, integrate over y and z: the triple (x, p_j, v) has the density m_x(dp_j) k_{2t-w}(l(p_j),v) k_{2t}(v,x)/Z_{4t}, and int int g k_{2t} dmu dmu <= M by (i).
On the rest the two denominators k_t(x,y), k_t(x,z), which are left over from the density and the four laws nu, are >= la; k_t(y,v) and k_t(v,z) are <= 1; the integral over y of the two factors k_{t-w}(l(p_j),y) is k_{2t-2w} <= 1, because 2t - 2w >= t, and in the same way for z; and we may insert la^{-4} prod_j k_{2t-w}(l(p_j),v) >= 1.
What is left is at most la^{-6} int 1{|mix| > 2 del} prod_j m_x(dp_j) k_{2t-w}(l(p_j),v) dmu(x) dmu(v) = la^{-6} I_{2t}(|mix_x| > 2 del), since I_{2t} is symmetric in the four paths. Now use (5.2) with n = 2t.

(v) *The long loop.* Cut the loop with closing sig at the times 0, t, ..., (2k-1)t. To each arc A_i add two paths B_i, C_i of length t with the same ends; given the cut states all these paths are independent. Let S(A,B) be the loop sum of the loop A, B of length 2t, and H_i = (1/2)[S(A_i,B_i) + S(A_i,C_i) - S(B_i,C_i)]. Here in(B_i), in(C_i) cancel, and at each end of A_i remains h(p;p',p'') = (1/2)[J(p,p') + J(p,p'') - J(p',p'')], p, p', p'' the fragments of A_i, B_i, C_i.
So S_{2kt} - sum_i H_i is the sum over the 2k cuts of J(p,q) - h(p;p',p'') - h(q;q',q''), where q, q', q'' belong to the arcs on the other side. (sig preserves o, so the cut at time 0 is like the others.) By the symmetry of J

  2[J(p,q) - h(p;p',p'') - h(q;q',q'')] = mix(p,q'';q,p') + mix(p,q';q,p'') + mix(p',q';p'',q'').     (5.4)

If all the sums S(A_i,B_i), S(A_i,C_i), S(B_i,C_i) are <= del and all these mixed differences are <= 2 del in absolute value, then |S_{2kt}| <= 2k (3/2 + 3) del = 9 k del.

*Bad arcs.* Under P_{2kt}^sig the ends (x,y) of an arc have the density k_t(x,y) k_{(2k-1)t}(y, sig x)/Z_{2kt}^sig, under P_{2t} the density k_t(x,y) k_t(y,x)/Z_{2t}. The second moment of the quotient under P_{2t} is Z_{2t} Z_{(4k-2)t}/(Z_{2kt}^sig)^2 <= M^2/ze^2. Under P_{2t} two independent bridges form exactly the loop. So by Cauchy-Schwarz each sum S(.,.) exceeds del in absolute value with probability at most (M/ze) eps^{1/2}.

*Bad junctions.* Under P_{2kt}^sig the three states (z,x,y) around a cut have the density k_t(z,x) k_t(x,y) k_{(2k-2)t}(y, sig z)/Z_{2kt}^sig; the second moment of its quotient with the density on the loop of length 4t is Z_{4t} Z_{(4k-4)t}/(Z_{2kt}^sig)^2 <= M^2/ze^2. In each of the mixed differences in (5.4) the four fragments are independent given these states, two towards y and two towards z.
So by (5.3) with la = eps^{1/14} each of them exceeds 2 del in absolute value with probability at most (M/ze) (10 M eps^{1/14})^{1/2}. There are 6k sums S(.,.) and 6k mixed differences, and 6 (1 + 10^{1/2}) < 30. []

(The draft uses bridges of the lengths u and 2t - u and reaches n = 2t by analytic continuation in u. With equal lengths the monotonicity in n does this step in one line. This is why the trace M is needed at the time t only. The factor 1/ze cannot be left out: if flips are rare and sig is a flip, the loop with closing sig is an atypical one.)'''
cut('sec5.md','**Proposition 7.2.** There are absolute constants C, th > 0:','So each |mix| exceeds 4 del with probability <= (M/ze) (C M^4 xi^{c/32})^{1/2}. Sum over 2k arcs and 2k cuts. []',new)
print('ok')
