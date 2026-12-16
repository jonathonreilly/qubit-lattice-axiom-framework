# Full-coupling mixed-orientation folding and sign entropy on the actual slice law

Same-lineage Codex audit worker, 15 December 2026. Working proof, conditional on [heat17](heat17.md)'s (H17.1), for the ordinary or time-neutral four-dimensional isotropic Wilson SU(2) model, all periods at least four, coupling \(\beta\ge2\). Improves the sparse-face estimates of [heat18](heat18.md), conditional sign pressure of [polymer18](polymer18.md) and [pair18](pair18.md), and the antipodal binary entropy cost of [audit18](audit18.md). In particular the slice entropy improvement below concerns the actual antipodal marginal, not a fictitious Gibbs law on the slice. It does not prove a neutral heat seed or matched continuum construction.

## 1. Mixed marks, full erasure, and the exact replication cost

Let \(V=\prod_{i=0}^3 n_i\), each \(n_i\ge4\). Give each face a nonnegative coupling \(\kappa_f\in\{0,\beta\}\), with \(S\) the deterministic set of erased faces, and keep the action constants: the weight is \(\exp[-\sum_f\kappa_f h_f^\tau]\). Here \(h_f^\tau=1-(-1)^{t_f(\tau)}\operatorname{Re}U_f\), with the electric seam in direction 0 from heat18/joint9. Untwisted \(\tau=0\) is allowed. Denote the unnormalized integrals by \(Z_\tau(S)\) and the homogeneous untwisted integral by \(Z(\beta)\). Then
\[
\boxed{\mathbb E_0\exp\bigl(\beta\sum_{f\in S} h_f^\tau\bigr)\le 8D_\beta^{|S|},\qquad D_\beta=Z(\beta)^{-1/V}\le C\beta^{9/2}.} \tag{A19.1}
\]
The subscript 0 means the time-neutral probability from heat18 including the actual weighted twist; for ordinary law the prefactor 8 is absent. The bound also holds for the signed actions in audit18's two-arc probability with independently projected arc twists and the same periodic volume, with prefactor 8. At half tilt \(\beta/2\) the same proof with couplings in \(\{\beta/2,\beta\}\) gives an absolute constant to the power \(|S|\), still simultaneous over all six orientations, without the earlier six-factor Hölder loss. More generally for a fixed weakening \(0\le b\le\beta\), the per-mark price may be taken as \([Z(b)/Z(\beta)]^{1/V}\).

**One-axis inequality.** Work first in the electric transfer direction of period \(P\), then in any axis without a remaining twist. Let \(M_j\) be the multiplication by the entire tangential Boltzmann factor at layer \(j\), and \(K_j\) the crossing operator containing exactly the mixed plaquette couplings at slab \(j\). These operators are not in general identical across layers. The gauge-averaged crossing kernel is positive semidefinite as an operator, even at zero couplings: before gauge averaging, the product of \(\exp[-\kappa(1-\operatorname{Re}(x_e y_e^{-1}))]\) is positive by the nonnegative inner-product power expansion on unit quaternions, including the constant kernel at \(\kappa=0\). It is invariant under simultaneous left/right vertex gauge transformations, and hence commutes with the orthogonal gauge average, preserving positivity. It has bounded continuous kernel on compact Haar space and is Hilbert--Schmidt; its nonnegative square root lies in Schatten class 4. Positive bounded \(M_j\), flat signs and the gauge projector commute because plaquette holonomies in a spatial slice are respectively conjugated or unchanged by a flat sign. Every \(K_j\) commutes with each spatial flat sign, because both endpoint links are transformed by the same central sign. Thus the unitary \(S_\tau\) produces the actual twist at the closing slab even if the coupling there has been erased at some faces. No reflection-fundamental domain or even period is needed. With cyclic indices define
\[
 T_j=M_j^{1/2}K_j M_{j+1}^{1/2},\qquad B_{j,l}=M_l^{1/2}K_jM_l^{1/2}\quad(l=j,j+1).
\]
In general \(T_j\) need not be self-adjoint. The cyclic trace \(\operatorname{Tr}(S_\tau T_0\cdots T_{P-1})\) equals the actual inhomogeneous partition, splitting each spatial action into two half weights. The boundary unitary is omitted in the untwisted case. The Schatten norms of the boundary unitary and all factors admit the following two uses of Hölder:
\[
\begin{split}
 |\operatorname{Tr}(S_\tau T_0\cdots T_{P-1})|&\le\prod_j\|T_j\|_P,\\
 \|T_j\|_P&\le\|M_j^{1/2}K_j^{1/2}\|_{2P}\|K_j^{1/2}M_{j+1}^{1/2}\|_{2P}
 = [\operatorname{Tr}(B_{j,j}^P)\operatorname{Tr}(B_{j,j+1}^P)]^{1/(2P)}. \tag{A19.2}
\end{split}
\]
The Hilbert--Schmidt and Schatten-4 bounds justify these products and traces for \(P\ge4\); the finite coupling integrals are strictly positive, also with zero marks. Each trace on the right is **untwisted**, repeating in the chosen direction the crossing pattern from slab \(j\) and tangential pattern from layer \(j\) or \(j+1\). This is not the trace of a single step after arbitrarily replacing another layer's marks. In particular one must keep both half-weight choices when marks include both crossing and tangential faces.

**Four folds.** Represent the geometric weighted product in (A19.2) by a random deterministic couplings array on the right: choose \(j\) uniformly from the actual period and a fair bit \(\epsilon\); copy the crossing array at \(j\) and tangential array at \(j+\epsilon\) throughout the chosen direction. The sole role of this randomization is to encode geometric-root weights. For each face orientation separately the expected number of marked faces is exactly conserved, since both \(j\) and \(j+\epsilon\bmod P\) are uniform and each such marked face is copied \(P\) times. Iterate the inequality in each remaining direction (without a twist) on every branch. Already folded directions stay uniform, because existing repeated coordinate dependence is not changed by selecting another coordinate layer. Each terminal array is therefore homogeneous within each orientation, with a subset \(O\) of orientations erased. The mean of \(|O|\) is \(|S|/V\); in particular \(\Pr(O\neq\varnothing)\le |S|/V\). No independence of the terminal orientation choices is asserted. With \(Z_O\) the terminal untwisted partition,
\[
 \log [Z_\tau(S)/Z(\beta)]\le \mathbb E_{\rm folds}\log[Z_O/Z(\beta)]
 \le (|S|/V)\log[1/Z(\beta)].
\]
The second inequality uses \(Z_O\le1\) since probability Haar and all unsigned actions are nonnegative; \(O=\varnothing\) gives zero log ratio. For partial weakening use \(Z_O\le Z(b)\) instead. The lower bound of H17.1 gives \(D_\beta\le C\beta^{9/2}\). For the neutral average, \(W_0=\sum_\tau Z_\tau(\varnothing)/8\ge Z(\beta)/8\). Each erased integral is bounded by the same expression; averaging once and dividing by this actual \(W_0\) gives (A19.1). In the two-arc law the 64 twist choices are averaged in the unnormalized integrals; move both seams to one by the exact layer-sign substitution from (I18.2) in audit18. This preserves each marked signed action under the corresponding seam gauge, including marks on the seams. There are eight pairs for each resulting total twist. The normalization is exactly \(W_0\). This is not an equality of the endpoint pair laws under arbitrary tests.

## 2. Absolute fractional-moment sign pressure without pairing or exceptional-set price

Write \(d_\beta=D_\beta e^{-\beta}\) and \(\rho_4=D_0^2d_\beta\), with dual face adjacency degree bound \(D_0=24\). For a connected deterministic face set \(\gamma\) of size \(s\ge1\), the relative activity at the actual sampled word \((A,c)\) in the conditional sign gas is
\[w_\gamma=\exp[-2\beta s+2\beta\sum_{f\in\gamma}h_f^\tau].\]
The following estimate does not require \(\gamma\) to be an individually admissible cochain, nor require an actual single-component flip in the probability space:
\[
 \mathbb E\log(1+w_\gamma)\le\mathbb E\sqrt{w_\gamma}\le 8 d_\beta^s. \tag{A19.3}
\]
Indeed for \(w>0\), \(\sqrt w-\log(1+w)\) has derivative \((\sqrt w-1)^2/(2\sqrt w(1+w))\ge0\) and value 0 at 0; (A19.1) at full tilt gives the second bound. For ordinary law one may drop the prefactor 8.

Use the exact polymer decomposition and the all-large-deletion inequality (Y18.3) of polymer18. For integer \(1\le k\le M=\min_{i<j}n_i n_j\), any individually closed component of size \(<k\) is exact. A full admissible gas family can delete all components of size \(\ge k\) at once and stay admissible. Its positive reinsertion bound by product of \(1+w_\gamma\) is thus valid even if some deleted components are not individually admissible. Rooting at one of the \(6V\) faces, counting connected sets of size \(s\) by \(D_0^{2(s-1)}\le D_0^{2s}\), and summing gives for \(\rho_4<1\)
\[
 0\le\mathbb E\log Z_{\rm full}-\mathbb E\log Z_{\rm small}
 \le48V\frac{\rho_4^k}{1-\rho_4}. \tag{A19.4}
\]
There is no exceptional-event multiplication by a second factor \(V\). Since log \(\rho_4\le-\beta+(9/2)\log\beta+C\), along any \(V\le e^{K\beta}\) with all periods diverging, fixed integer \(k>K\) suffices for a vanishing absolute expected error. This improves the sufficient \(k>48K\) in Y18.6, not a uniform-in-\((A,c)\) assertion.

For the block boundary \(B\) of polymer18, each deleted small component has at least six faces by pair18's argument (four distinct other dual faces required around the four edges of one dual face; even total weight of an exact cochain since an elementary edge coboundary has weight six). Thus
\[
 0\le\mathbb E\log Z_{\rm small}-\mathbb E\log Z_{\rm block}
 \le 8|B|\frac{\rho_4^6}{1-\rho_4}\le C|B|\beta^{27}e^{-6\beta}\quad(\rho_4\le1/2). \tag{A19.5}
\]
This supersedes the weaker sufficient boundary price (P18.2), not its weighted-pair proof. For the full sign entropy any nonexact component has size at least \(M\ge16\), and all exact nonempty components at least six. Upper bounding \(Z_{\rm full}\) directly by the product over all closed connected components, which relaxes compatibility and cohomology, gives \(H(c\mid A)=\mathbb E\log Z_{\rm full}\le 48V\rho_4^6/(1-\rho_4)\). The price is in expectation of the log partition at the actual reference sample, i.e. relative pressure. It gives neither a common adjoint measure across temporal periods nor independence of continuous block variables.

## 3. Transport and twist decoder at full exponent

Let \(c,c'\) be conditional twins on the same full adjoint sample \(A\), and \(D=c+c'\) the closed difference. Conditional on sampled \((A,c)\), the family of components of \(D\) has precisely the relative polymer distribution (Y18.2). For a fixed exact connected component \(\gamma\), remove \(\gamma\) from all admissible families which contain it. Removal is injective and preserves cohomology membership. The remaining weights differ by the common factor \(w_\gamma\). Hence its conditional probability of being a component is at most \(\min(1,w_\gamma)\) and its averaged probability at most \(8 d_\beta^{|\gamma|}\), by (A19.1) and \(\min(1,w)\le\sqrt w\). Nonexact components cannot necessarily be removed singly. The event of any nonexact component is a subset of the event of some component of size \(\ge M\). Conditional probability of the latter is \(1-Z_{\rm small}(M)/Z_{\rm full}\le\log(Z_{\rm full}/Z_{\rm small}(M))\). Thus its true probability is at most \(48V\rho_4^M/(1-\rho_4)\). For deterministic disjoint face sets \(S,T\) at dual distance \(d\ge1\), the bad event in the conditional twin swap (H18.5) is consequently at most
\[
 p_{\rm bad}\le\min\left(1,\frac{8|T|\rho_4^{d+1}+48V\rho_4^M}{1-\rho_4}\right). \tag{A19.6}
\]
The first term is a root-count for exact components connecting both records (size \(\ge d+1\)); the second may be unnecessarily global but treats the nonexact topology correctly. The exact involution of heat18 gives signed variation at most \(2p_{\rm bad}\), and the MAP decoder for the neutral electric twist given the full adjoint record has average error at most \(\min(1,48V\rho_4^M/(1-\rho_4))\). Compared to H18.3--6 these bounds trade the global very-high-area term for a sharper exponent \(-\beta\) per component face. For short separations where the global term dominates, keep the earlier bound if better. They are weighted same-environment comparisons, not independent Gibbs samples or Wilson heat bounds.

## 4. Conditional slice entropy bound by a test law, not the true Gibbs marginal

Keep audit18's actual neutral antipodal probability with endpoint raw slice \(X\), adjoint links \(B\), and exact spatial face parity word \(C_X\). Let \(N=n^3\) be the number of vertices of the spatial slice and \(b_e(B)\) any measurable choice of lifts. Set \(J_f(B)=\beta\operatorname{Re}(b_{\partial f})\) for the \(3N\) spatial faces. Define a strictly positive **test** probability on exact spatial words
\[
 r_B(c)=\frac{1_{c\in B^2}\exp(\sum_f J_f(B)(-1)^{c_f})}{\sum_{d\in B^2}\exp(\sum_f J_f(B)(-1)^{d_f})}.
\]
We make no claim that the actual conditional marginal \(p_q(C_X\mid B)\) equals \(r_B\); temporal and exterior fields need not factor. By nonnegative relative entropy for each \(B\),
\[
 H_q(C_X\mid B)\le\mathbb E_q[-\log r_B(C_X)]=\mathbb E_q\log Z_{\rm rel,sp}(B,C_X). \tag{A19.7}
\]
The equality here just divides the test partition by its summand at the *actual* sampled spatial word. This relative sign partition can again be decomposed into connected components of a closed difference \(D\) of exact spatial 2-cochains. In the 3D dual lattice, each face is a dual edge, closure requires even incidence at every dual vertex, and adjacency by a shared vertex has degree at most 10. Each nonempty connected closed component contains a cycle of length at least four: the graph is simple, no triangles when all periods are at least four. In particular this statement includes nonexact components that may wind around a length-four circle. The log of the relative partition is bounded by the sum of \(\log(1+w_\gamma)\) over all connected closed components, by relaxing the exact cohomology and mutual adjacency restrictions. The very same quantitative estimate (A19.3) holds for any such set of marked *spatial* faces in the actual two-arc neutral probability, not in samples from \(r_B\). This follows from the seam handling in section 1, with \(h_f\) unsigned on a slice. Define \(\rho_3=10^2 d_\beta\). Root counting over the \(3N\) faces gives
\[
 \boxed{H_q(C_X\mid B_X),\ H_q(C_Y\mid B_Y)\le \frac{24N\rho_3^4}{1-\rho_3}\le C N\beta^{18}e^{-4\beta}\quad(\rho_3\le1/2).} \tag{A19.8}
\]
This improves I18.3's \(3Nh(p_*)\) full binary entropy cost per slice, and raw endpoint information by the same argument there satisfies
\[
 \log\operatorname{Tr}(\Pi R^{2m})\le I_q(B_X;B_Y)+\frac{48N\rho_3^4}{1-\rho_3}. \tag{A19.9}
\]
No term of order log 8 is added to (A19.9), since the actual endpoints of \(q\) are both separately flat-invariant as in audit18. With \(N\le e^{K\beta}\), \(K<4\), the sign term vanishes absolutely (whereas the prior one-face bound required \(K<1/2\)). The Haar score and Casimir estimates of audit18 are unchanged, so the remaining continuous adjoint record or its appropriately fine quantization still needs a short-aspect estimate. (A19.7) must not be used backwards to infer that the actual marginal is the test Gibbs law.

## 5. Audit, replication, falsification, next obligation

Read the actual derivations (H17.1--3), (H18.1--7), (I18.1--4c), (Y18.2--7), and (P18.1--2) in the named notes. In the prior mixed-orientation proof H18.1's six-factor penalty was unnecessary, not a logical error: direct Schatten splitting (A19.2) avoids it. The score I18.2 differentiates the properly normalized two-arc law, and its conditional score is a mixture, not a pointwise bound. The simultaneous two-endpoint compression I18.4b uses the form energy in both endpoints, and its tree-gauged rank bound I18.4c drops nonnegative tree derivatives; it is not an estimate of the projected transfer normalized at a different top. The exact sign-pair formula P18.1 required individual admissibility, whereas A19.3 follows from full-tilt erasure and needs no such assumption. On this same-lineage read, no blocking error in those claims was identified; the full H17.1 proof dependencies and independent verification remain outside this audit's standing.

The [finite checks](audit19.py) test mixed noncommuting crossing and tangential matrices with a closing unitary, exact total marked-face weights over unequal odd/even periods, zero coupling and the use of both adjacent spatial half weights, fractional moment inequalities, and the cross-entropy bound with a nonslice-model actual marginal. These are diagnostics, not proof or independent audit. For independent replicas of the complete normalized experiment, each relative pressure or conditional entropy adds exactly once per replica; root-fold powers are geometric comparison weights, not replicas drawn from the Gibbs law. Drawing independent adjoint backgrounds for conditional twins would destroy the common-environment involution. This is the limited weighted comparison idea from the saved [OpenAI](reading-openai.md) and, separately, the common-period multiplicity accounting from [Alpöge](reading-alpoge.md); no tensor arithmetic or theta-lift assertion is applied as a Wilson estimate.

A massless Gaussian oscillator in the neutral-even sector with trivial sign record still has nonzero short-aspect neutral heat excess, even though all relative sign entropy and block costs here vanish identically. The rare-state transfer in heat18/audit18 also continues to preclude replacing actual antipodal information by stationary bounded-test dependence. The new quantitative estimates remove a much larger sign-sector price, but neither normalize away the continuous adjoint modes nor construct a nontrivial matched state. At physical boundaries of order \(n^3\) the sign costs may still diverge on exponential trajectories; the exponent is not a proved scaling law. The next concrete obligation is an estimate for the remaining normalized adjoint antipodal information/heat at a short aspect, using (A19.8) where its total cost is small, or another estimate on the actual matched dynamics. No unique physical vacuum, strictly positive lower physical spectral edge, or general compact-simple-group result follows.
