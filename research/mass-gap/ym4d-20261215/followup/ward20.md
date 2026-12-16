# Dense packet information and unseeded neutral heat by one Ward test

16 December 2026 UTC, R20 OpenAI Codex working argument, same lineage. This is a new **unseeded** estimate on the actual ordinary Perron-normalized four-dimensional isotropic Wilson SU(2) transfer. It uses the thin-slice mark F18.3 of [flow18](flow18.md), the summed and shifted-frame Ward estimates W19.1, W19.7--9 and their arbitrary fixed cutoff slack extension in [ward19](ward19.md), and the elementary/rectangular moments and Haar identities cited there. It does not import passing parameters, or the higher-order signed expansions of [entropy16](entropy16.md). The latter has an extensive heat estimate in a different (seed-conditional, much stronger coupling-power) regime. None of the same-lineage premises or the new argument is independently checked or formally certified.

## Statement

Write \(\beta=\lambda^2\). Fix \(0<\alpha<1/3\), \(0<b\le1\), an integer \(k\ge3\) with \(bk>2\), and the fixed smooth packet profile of F18.3. Take dyadic \(m\to\infty\), \(m\le\lambda^\alpha\), \(R\) the first dyadic length at least \(m^{1+b}\), and all even spatial sides equal to \(L>C\max(R,\sqrt\lambda,\log(2\beta))\) with the geometric and elementary-moment margins of W19.11. At each fixed \(\lambda,m,L\), take the infinite-time Perron limit of even temporal periods \(T\ge L\). Let \(\mathscr R\) be the true one-step normalized transfer in the stationary slice measure \(\pi=\Omega^2 dU\), with \(\Omega\) its unit positive Perron vector in spatial Haar space. Let \(\Pi\) be the gauge-invariant flat-sign-neutral projection (with gauge invariance already imposed if working in the physical gauge-invariant slice representation).

There exist constants \(c,C_1,\kappa>0\) independent of \(\lambda,m,L\) (dependent on fixed profile, \(k,b,\alpha\)) such that for sufficiently large \(m\), for every integer \(u\ge4\),

\[
 \log\operatorname{Tr}(\Pi\mathscr R^u)\ge c(L/m)^3\quad(4\le u\le 2\lfloor\kappa m\rfloor), \tag{W20.1}
\]
\[
 \operatorname{rank}\big[\Pi(1-P_{\Omega})1_{[e^{-C_1/m},1]}(\mathscr R)\big]\ge c(L/m)^3,
 \qquad \operatorname{Tr}(\Pi\mathscr R^u)\ge1+c(L/m)^3e^{-C_1u/m}. \tag{W20.2}
\]

Here \(P_\Omega\) means the vacuum projector, onto constants in the stationary slice representation. In particular the density of slow states in W19.11 can be made the full dense packet count \((L/m)^3\), with **no spatial-power loss**, and the heat is exponentially large in this count at short time. Neither estimate gives an upper heat bound, a positive physical spectral edge, an identification of the physical matching scale, or a nontrivial matched interacting continuum; the polynomial upper bound on \(m\) is essential to the proof. No general compact simple-group result is claimed.

## 1. One field, dense marks, and a single differentiated noisy reading

Take a fixed integer \(D\ge100\) a multiple of four, chosen large below, and pack \(s\ge c_0(L/(Dm))^3\) packet centers on a lattice of step \(Dm\) inside a spatial cube of side \(L/10\). For each center \(i\), let \(g_i(t)=\operatorname{sinc}(|Y_i(t)|)\) be the corresponding F18.3 mark. Its spatial-only support cell has side \(4m\), lower time face \(t\), and it is gauge invariant and flat-sign neutral. Use the same time-zero cell placement modulo \(4m\) for all centers. At large \(m\), in the actual finite periodic law and uniformly over these translates, section 7 of W19 gives
\[
 |g_i|\le1,\quad\operatorname{Var}(g_i(0))\ge v_0>0,
 \quad \mathbb E|g_i(\tau)-g_i(0)|^2\le C_2\tau/m\quad(1\le\tau\le m).\tag{W20.3}
\]
All these comparisons pass to the stationary finite-spatial Perron cylinder exactly as in W19 section 6.

Given the field, create auxiliary bits \(X_i\) with independent conditional law of probabilities \(p_i=1/2+g_i(0)/4\). Their randomness is separate from the Wilson field. The marks and readout probabilities on a different time slice are identically defined, with fresh independent readout randomness. This does not mean spatial labels of the Wilson field are independent. For arbitrary ordering of the centers, arbitrary index \(i\) and real \(|a|\le1\) on the preceding bits \((X_j)_{j<i}\), put
\[
 A(U)=\mathbb E[a(X_{<i})\mid U]
\]
at time zero. It is a multi-affine function of the probabilities \(p_j\) with \(|A|\le1\) and all single partial derivatives \(|\partial_{p_j}A|\le2\), because a partial derivative is an average of a difference of two bounded values. Consequently a single Ward differentiation hits at most one label inside each summand. The needed improvement is a uniform bound on the **whole dense reading**:
\[
 |\operatorname{Cov}(X_i,a(X_{<i}))|\le C\big[D^{-k-4}+\delta_m+(m^2/\lambda)D^{-k-3}\big]=:\epsilon_m,qquad
 \delta_m=m^3\lambda^{-1}\log^C(2\lambda)+m^{2-bk}. \tag{W20.4}
\]
Constants multiplying the powers of \(D\) are independent of \(D,s,L\). In contrast with W19.2, the exterior here need not exclude all other packets in the Ward cutoff.

### Actual charges for every touched packet

Center deterministic magnetic Hodge potentials \(h_0=d^*\Delta^{-1}f_i\), \(l_0=d\Delta^{-1}f_i\) on packet \(i\). For a unit color \(\xi\) the same formulas are applied componentwise. Multiply by the cutoff \(\chi_R\) from W19, supported in radius \(2R\). Green kernel first and second difference bounds of W10.5 and the \(k\) spatial differences in \(f_i=m^{k-1}\nabla_3^k\varphi\) give, for \(r\ge20m\),
\[
 |h(x)|\le C m^{k+2}r^{-k-3},\quad
 |dh(x)|\le C m^{k+2}r^{-k-4},\qquad r=|x-i|.\tag{W20.5}
\]
For the second estimate use a second difference of the Green function and move the \(k\) packet differences onto it; where the cutoff varies, \(r\asymp R\) absorbs the additional factor \(1/R\). On the cutoff support these inequalities are deterministic. We use the smooth cutoff (bounded first lattice differences) and its fixed geometric margin, not a discontinuous truncation of \(dh\).

Use a W19 shifted dyadic grid of side \(16R\) preserving the exposed packet cell. Because all cell lower corners are aligned modulo \(4m\), any other cell meeting the support of a varied link is a full \(4m\) dyadic cell in the grid. Cells not touching varied links require no charge. The needed grid exists on the torus since the whole patch lies within the fixed period margin; the packed cube and the centered grid permit the nearest consistent lifts of all touched centers. All constructions retain the probability-Haar Wilson normalization.

For a touched packet \(j\ne i\) with center distance \(r_j\), use the **same global frame** as packet \(i\) to differentiate its scalar radial mark. Radiality removes the entire outer path prefix: if that prefix is \(P_j\), the packet vector is the conjugate of the cell-root packet by \(P_j\); differentiating \(P_j\) introduces a common commutator \([\dot P_jP_j^{-1},Y_j]\). The derivative of \(\operatorname{sinc}(|Y_j|)\) in this commutator direction is zero, including the value at \(Y_j=0\) by smoothness. Thus only internal monotone suffixes of length at most \(C m\) enter the commutator-error bound. An outer grid seam cannot therefore enhance the cost of a far packet. This cancellation does not remove the local face insertions. The differentiating vector field acts by the prescribed infinitesimal generators in the common frame, as in W11.2; derivatives of its coefficients are not taken in applying the vector field to the mark.

The exact local insertion bound used in W19.8 and N17.6 gives, for its weighted packet, after scaling by \(\lambda^{-1}\),
\[
 \mathbb E|\lambda^{-1}D_h g_j|
 \le C\|f_j\|_1\sup_{\mathcal N_j}|dh|
     +C\|f_j\|_1(m/\lambda)\sup_{\mathcal N_j}|h|.\tag{W20.6}
\]
Here \(\mathcal N_j\) is the cell plus a fixed local enlargement, at distance comparable to \(r_j\). For explicit verification: the leading local insertion is \((dh)_p\) at each weighted face. Its discrepancy in first mean norm is bounded by the generator supremum times the sum of the mean deviations of at most a bounded number of actual face links in the cell and the face itself. Their common-cell sides are at most \(4m\); W10.6--7 gives \(Cm/\lambda\) and the elementary first moment gives \(C/\lambda\) for the plaquette. The internal frame derivative contributes a sum of at most \(Cm\) generator magnitudes multiplied by the unscaled deviation \(|1-Q_p|\), whose first norm is \(C/\lambda\). The remaining radial gradient has norm at most one by the sphere representation of sinc. These bounds are uniform on **each** grid and do not require cancellation of stochastic errors or replacing any distribution by independent links.

Since \(\|f_j\|_1\le C m^2\), (W20.5) and (W20.6) bound the price of packet \(j\) by
\[
 C\left[(m/r_j)^{k+4}+(m^2/\lambda)(m/r_j)^{k+3}\right].
\]
At max-norm grid distance \(a\) from packet \(i\), \(r_j\ge Dm a\), and there are at most \((2a+1)^3-(2a-1)^3=24a^2+2\) centers. Both tails are summable. We may sum over all centers, whether or not a particular grid touches them. Using the single-hit bound for \(A\),
\[
 \mathbb E|\lambda^{-1}D_h A|
 \le C[D^{-k-4}+(m^2/\lambda)D^{-k-3}].\tag{W20.7}
\]
There is no factor \((R/m)^3\) on the undifferentiated errors or on this derivative sum, and no pair-count multiplier on the final error per exposed reading. \(D\) is fixed before taking \(m\to\infty\).

### Characteristic equation with all labels retained

Fix a unit color \(\xi\) and let \(Z=\langle \xi,Y_i'(0)\rangle\) in the grid root frame. Use the W19 Haar Ward identity with test \(A e^{itZ}\), \(0\le t\le1\), not a separate conditional field law. The magnetic residual's first mean norm is bounded by its second norm of W19.7 and the cutoff error \(Cm^{2-bk}\) of W19 section 7. The differentiated-phase error W19.8 is \(O(m^2\lambda^{-1}\log(2m))\). Multiplying either by \(|A|\le1\) is harmless; in the derivative of the multiplier retain exactly W20.7. With \(v_m\) of F18.5 one obtains for \(\psi(t)=\mathbb E[Ae^{itZ}]\)
\[
 |\psi'(t)+t v_m\psi(t)|
 \le \|A_{f_i}\|_1+\|B_{f_i}\|_1+\mathbb E|\lambda^{-1}D_h A|.
\]
The forward integrating factor has norm at most one. Average over the shifted grid, then over unit color \(\xi\). The left side at \(t=1\), after integrating colors, is the genuine gauge-invariant radial mark for each configuration and is independent of the exposed frame prefix. The resulting bound on \(|\mathbb E[A(g_i-e^{-v_m/2})]|\) has right side \(C[\delta_m+D^{-k-4}+(m^2/\lambda)D^{-k-3}]\). Subtract the comparison with \(A=1\) times \(\mathbb E A\). Finally \(\mathbb E[X_i a(X_{<i})]=\mathbb E[p_i A]\) by independent *readout noise* conditional on this field, and \(p_i=1/2+g_i/4\). This proves (W20.4).

In the stationary limit, pass this bound at fixed finite \(m,\lambda,L,s\). The bit probabilities and products after averaging the bit kernels are bounded continuous functions of finitely many spatial link matrices, so each finite joint probability converges under the same Perron passage as W19. All constants were uniform in \(s\); no infinite-array law or uniform convergence in \(s\) is assumed. Thus (W20.4) holds also in the stationary law.

## 2. Entropy lower bound on the actual short-time heat

Let \(X=(X_i)\) denote the noisy array on time zero and \(Y=(Y_i)\) the array on time \(\tau\), \(1\le\tau\le\lfloor\kappa m\rfloor\), with independent readout noises given the field at the two slices. In the stationary law, (W20.3) gives
\[
 \operatorname{Cov}(X_i,Y_i)=\tfrac1{16}\operatorname{Cov}(g_i(0),g_i(\tau))
 =\tfrac1{16}(\operatorname{Var}(g_i(0))-\tfrac12\mathbb E|g_i(\tau)-g_i(0)|^2)
 \ge \gamma:=v_0/32>0
\]
on choosing \(\kappa\) small. All stationarity here follows at fixed \(L\) by the true normalized Perron limit, not a separate slice law.

Use natural logarithms. Testing (W20.4) by the sign of the conditional probability difference proves
\[
 \mathbb E|\Pr(X_i=1\mid X_{<i})-\Pr(X_i=1)|\le\epsilon_m.
\]
All probabilities in this expression are in \([1/4,3/4]\). The binary entropy is \(\log3\)-Lipschitz on this interval. The entropy chain rule and the conditional entropy upper bound \(H(X\mid Y)\le\sum_i H(X_i\mid Y_i)\) therefore imply
\[
 I(X;Y)\ge \sum_i I(X_i;Y_i)-s\epsilon_m\log3\ge s(2\gamma^2-\epsilon_m\log3).\tag{W20.8}
\]
For the one-label last inequality write the conditional Bernoulli probability of \(X_i\) given \(Y_i\). Relative entropy to the marginal Bernoulli law is at least twice the squared probability difference (second derivative at least four, also by continuity at endpoints). Covariance is the expectation of this probability difference times the centered bit \(Y_i\), so Cauchy--Schwarz bounds its square by the mean squared probability difference. This gives the stated conservative coefficient. First choose \(D\) large and then the parameters large enough for \(\epsilon_m\log3\le\gamma^2\), since \(m^3\lambda^{-1}\log^C(2\lambda)\to0\), \(m^{2-bk}\to0\). Thus \(I(X;Y)\ge\gamma^2 s\).

For the **actual** stationary slice let \(C_X:L^2(X)\to L^2(\pi)\) be conditional expectation given the time-zero slice (similarly \(C_Y\) at time \(\tau\)). These are contractions, and their images are neutral gauge-invariant by the probability functions of the contractible observations. The exact conditional prediction map between the arrays is
\[
 K=C_X^*\mathscr R^\tau C_Y .
\]
It follows from the genuine stationary Markov chain with kernel \(\Omega^{-1}R(\Omega\,\cdot)\) and the independent bit noise conditional on the two slice values. Both marginal bit laws are the same by stationarity. In normalized point indicators the matrix entries are \(p_{xy}/\sqrt{p_xp_y}\), so Jensen and the Hilbert--Schmidt contraction give
\[
 I(X;Y)\le\log\sum_{xy}p_{xy}^2/(p_xp_y)
    =\log\|K\|_{HS}^2\le\log\operatorname{Tr}(\Pi\mathscr R^{2\tau}).
\]
The kernel density is never replaced by a density at inverse temperature changed to \(2\beta\). We use the trace of the actual normalized one-step transfer. Monotonicity of its normalized nonnegative eigenvalues gives (W20.1) from the largest allowed \(\tau\), including odd \(u\).

## 3. A dense orthonormal comparison on the slow spectrum

The entropy result alone does not imply a count of eigenvalues at energy \(C/m\) because many much smaller eigenvalues can contribute to heat. Instead, on the law of the **one** noisy array \(X\), put
\[
 v_i=X_i-\mathbb E[X_i\mid X_{<i}],\quad
 \sigma_i^2=\|v_i\|_2^2\in[3/16,1/4],\quad w_i=v_i/\sigma_i.
\]
These are mutually orthonormal centered functions. Set \(a_i=\mathbb E(X_i\mid X_{<i})-\mathbb E X_i\). The conditional probabilities remain in \([1/4,3/4]\) and (W20.4) bounds \(\mathbb E|a_i|\le\epsilon_m\), hence \(\|a_i\|_2^2\le\epsilon_m\). Let \(f_i=C_X w_i\) in the neutral stationary slice. It is **not** asserted that these \(f_i\) are orthonormal; rather
\[
 f_i=\sigma_i^{-1}\big[(g_i(0)-\mathbb Eg_i(0))/4-C_X a_i\big],\qquad
 \sum_i |\langle h,f_i\rangle|^2\le\|h\|^2
\]
by Bessel on the bit law and contraction of \(C_X^*\). Their mean is zero. The reverse triangle inequality, \(\|C_Xa_i\|_2\le\sqrt{\epsilon_m}\), and (W20.3) give \(\|f_i\|_2^2\ge d_0>0\) for \(\epsilon_m\) sufficiently small, independent of \(s\).

In the actual time-stationary chain, \(I-\mathscr R^\tau\) is a positive contraction, and for the centered magnetic reading \(h_i=(g_i-\mathbb Eg_i)/4\) its quadratic form is half the two-time squared difference. Thus (W20.3) and the squared triangle inequality in its form seminorm give
\[
 \langle f_i,(I-\mathscr R^\tau)f_i\rangle\le C(\tau/m+\epsilon_m).
\]
Increase the fixed spacing \(D\) and decrease the fixed \(\kappa\) if necessary. At \(\tau=\lfloor\kappa m\rfloor\) this is at most \(d_0/4\). (Here \(d_0\) can be chosen once from \(v_0\) by requiring \(\sqrt{\epsilon_m}\le\sqrt{v_0}/8\).) Let \(P\) be the neutral nonvacuum spectral projection of \(\mathscr R^\tau\) for \([1/2,1]\). Each \(f_i\) contributes at least \(d_0/2\) to \(\|P f_i\|^2\). Summing the Bessel bound above over an orthonormal basis of \(P\), the sum of these projected squared norms is bounded by \(\operatorname{rank}P\). The stationary finite-volume operator is unitarily equivalent to the compact Wilson transfer on spatial Haar, so this yields the rank constraint in (W20.2) since \(2^{-1/\tau}\ge e^{-C_1/m}\) for sufficiently large \(m\). The trace bound then follows. The vacuum term is exactly one at finite spatial volume; this does not prove uniqueness in a continuum limit.

This also estimates an actual prediction map on a common dense family at short time. It is **not** an all-vector Poincare estimate on the auxiliary update or an assertion about the particular response row at a physical lag much larger than \(m\). Returning to that row requires comparing its weight on these low modes at the desired aspect, and bounding the remaining continuous adjoint dynamics.

## 4. Limits, source separation and controls

Both *actual normalized* spectral estimates require the polynomial weak-field condition \(m^3\log^C(2\lambda)/\lambda\to0\). At exponential conjectural matching lengths they apply only to much smaller packets; they do not exclude passing at \(u\gg m\log(L/m)\). With a small fixed time aspect and \(m\) below that polynomial scale they obstruct both a tiny heat and a volume-uniform low-rank explanation of the heat. Nothing here changes the previously stronger conditional coupling-power obstruction from I16.1. The advantage is the lack of **any seed assumption**, exact full \((L/m)^3\) packing, no high-order Ward expansion, and the direct stationary spectral result.

Massless control: the exact three-color Gaussian closed-form covariance \(P\) has the same positive variance F18.5--6 and lag bound of W19 (one-step form F18.15). In the leading characteristic equation, Gaussian integration by parts has no frame/cube residual. The exposed-packet covariance against another packet is bounded by \(C(m/r_j)^{k+4}\) from moving the \(k\) differences to the two-difference Green kernel and using \(\|f_j\|_1\le Cm^2\). Thus the same summed noisy-bit comparison and positive short-lag signal work for this gapless field. Independently, a massless oscillator spectrum with energies \(\omega(p)\asymp|p|\) at nonzero spatial momenta has order \((L/m)^3\) distinct modes with \(\omega(p)\asymp1/m\); even occupation of each oscillator already yields a product lower bound exponential in this mode count at time \(u\asymp m\). In particular the estimates cannot detect a positive physical edge by themselves. Replacing the two actual time slices by independently sampled fields gives zero mutual information, destroying the key bound; independent *bit* readout noise is a different operation. Repeating independent copies of the whole genuine two-time experiment adds entropy/collision logarithms and multiplies their finite label spaces; on one field the sum of the derivative costs above is the only amplification used, not a product of probabilities.

Reused the separate source records [reading-openai](reading-openai.md) (Euclidean/Hilbert--Schmidt and shared-alphabet price, arithmetic/adelic weighted simultaneous compatibility and Dedekind digit/activation cost) and [reading-alpoge](reading-alpoge.md) (November original p.4 items 8--10,12,14--16 on iterated theta lifts and common-period weighted averaging, and December unofficial-mirror pins, hypotheses and limitations). Their relevant principles are tested here through the contraction of the exact common reading, weight of its martingale directions, and entropy budget on the same field; no arithmetic height, prime set comparison, automorphic lift or number-field divisibility input applies to this Wilson argument. No new primary-source fetch or archive replay in this lane. Repo cross-check: the current handoff and R19 PR-search record list no matching unseeded full-dense-packing bound; the source of the earlier entropy argument is entropy16 and its seed-conditioned local comparison, which is deliberately not used here. The attached [finite diagnostic](ward20.py) checks the summed derivative powers, radial cancellation, exact finite conditional law/martingale compression and information, and an explicit gapless oscillator control. These are not proof verification.

Next: exploit actual row-specific spectral weights with these dense slow modes and/or establish an upper heat bound at the matched physical aspect. A new proof would need a genuinely new scale iteration of the radial packet/interaction estimates or separate matching and continuum construction; the present argument by itself is an additional quantitative lower-heat restriction, not a completed mass-gap proof.
