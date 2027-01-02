# S · Moving one end of a periodic preparation

**Jürg Fröhlich · my proposed prompt in his style, not a quotation**

> Start with the exact conditional law on the periodic cylinder. Find the optimal test of the mark that survives moving one cut, and price its norm in the original measure. A vacuum transfer calculation loses the second end, and a far-row estimate misses joint information. Try to break the inference first. Then prove a uniform comparison or locate the precise loss and test it against the required order of limits.

**Owner action required · none.**

**Answer · S remains OPEN.** The strongest tail bound I can certify as a number is zero. **PROVED under the stated imports**, the normalized far-row density with the stress mark approaches that with just the selecting train, in trace norm (S4). The two transfer energies can also be restricted by their difference (S8). The remaining obstacle is joint. I could not rule out a large increase in the empty arc's kernel on extending the arc at pairs occupied by the diameter prediction. Equations (S10)–(S14) price this effect, (S17) states a sufficient unpaid bound and (S18) gives the consumer. A periodic product model loses the whole fraction despite the far-row and energy controls. It is outside the Wilson class.

**ARGUED · audit before the attack.** Keep the Clay goal, with identification of the pure gauge theory and a positive lower edge above its vacuum on the full physical space, for each group. Existence of some gapped fields would leave the identification open. An estimate on a single matched defining SU(2) witness is a useful first case. I would ask whether a test built from the two available rows can recover the shifted diameter signal, including the part with zero conditional mean at either end. For the gap consumer, paying the loss under the hypothesis of a zero edge would already matter. Full (7) S also asks about a positive edge. Neither a gap in a fixed finite box nor a high quality estimate for just one end answers this question.

**CITED · setup.** Paths in the library below are relative to `.claude/science/physics-loops/ym4d-hard-route-20261030/library`. P means next-plan-2545-astra63.md, revision 2545.1. Use P:20–47,74–115,196–206,229–239,434–453. The experiment, selection order and hypotheses stay fixed. No use of run K or new checker arguments. This is an author return.

## 1 · Preregistered falsifier

**ARGUED · before running.** At the near row take a fair sign X, at the shifted far row an independent fair sign Z and at the retained far row a fresh independent fair sign R. Mark XZ. Test the proposed inference that a small far-only term, even supplemented by small separate predictions of the mark, permits a positive lower comparison by projection and shielding alone. Reject that inference if each one-row sum vanishes, the two-row mark has positive square and averaging over the intermediate far row loses the entire square. Check the sums in the kernel. The test is against an inference only. It has no right to reject S on Wilson data. A candidate proof must exhibit exactly where it uses more.

**PROVED · inference fails.** X,Z,R are independent, so the shielding needed to project via (X,Z) holds. The X and Z row sums vanish and so does the sum for each (X,R). The sum of squares over (X,Z) is four, hence the diametric analogue has norm squared one and the retained norm is zero. Independently, multiplication by either fixed sign permutes the two equiprobable signs, while the two inputs determine their product. This does not implement a separated Wilson insertion.

**CHECKED · author, Lean 4.36.0,** `ym4d-S-2551/Joint.lean`, `lean-02.log`. Verbatim output

~~~text
'Joint.separate' does not depend on any axioms
'Joint.erased' does not depend on any axioms
'Joint.jointSquare' does not depend on any axioms
~~~


## 2 · The law and the two prices

**CITED · premises, all continuum uses conditional.** Lane GOAL.md:10–24 and cmtev-contract-r8.md:38–50,61–104 give the scope. Check 0 means next-plan-2545-astra63-check.md:40–80,92–95,212–241,463–479 (Opus 5.6). D means plan-2524-D-astra63.md:226–257. N means _releases/OpenAI-YM-20261104/lean/YangMills, extension .lean. Use N/PerturbativeMatching:17–53, WilsonLattice:11–57, CutoffTrajectory:30–39, LatticeFields:20–27,49–83, FiniteVolume:33–42, Existence:20–37, CorrelationHierarchy:11–22,117–143, Phases:13–48 and VacuumReconstruction:35–40,65–103,110–147 as in P and D. Fix one construction and MatchedRun, period sequence and returned refinement, hierarchy and selected character. Take the nonzero detector with the hypotheses in P:24–35. No replay, credit for the construction or claim about another phase.

**PROVED under those imports · normalization.** Work at fixed \(t,T>0\) on the defining SU(2) Wilson four-torus with weight P:39, \(2L\) time steps, \(n=\lfloor T/a\rfloor\). Use the vector Q of P:39–47 including the same train, taking real spatial central differences on the tokens for \(i\mathcal T.{\tt stress}_{0j}\). The component norm is the ordinary sum of modulus squares. Denote row \(-n\) by x, row \(L-n\) by z and row \(L\) by r. The prepared arc from x to z has length L. Cut at x,z and assign time bonds to their respective open sides. No plaquette sees two off-cut links on opposite sides. Conditional independence and the site mirror give
\[
 Y=Y_n=\|\mathbf E[Q\mid x,z]\|^2
       =\sum_\alpha \mathbf E[Q_\alpha\,\Theta_x Q_\alpha],
 \qquad S=S_n=\|\mathbf E[Q\mid x,r]\|^2\le Y .
\]
Here \(\Theta_x\) is conjugate reflection in the row at \(-n\). The inequality follows by conditioning the first predictor on x,r, since r is in the opposite arc. At finite cutoff all insertions are bounded on compact configuration space. There is no assertion of bounded raw norms in a limit.

Use star in exactly the order mesh at fixed period, refined periods, spacing between train stations, squared polynomial localization at the selected character, physical spatial difference limit. Each finite train and each extra fixed physical translate below fits on the requisite tails. The two mirror words above are separated. Mesh roundings are covered by fixedPeriod and the next limit by pointwise. At spacing limit the common shift by T on one side and its mirror on the other preserve the weight \(|P_{\rm tr}|^2\) of the normalized train polynomial by translation invariance of each phase reading (D:240–249). Localization and spatial differences therefore give \(Y\to_* C(t+2T)>0\) and \(S_0=Y_0\to_* C(t)>0\). No interchange of a macroscopic time with the star is made.

### 2.1 An exact compression

**PROVED.** Use product Haar probability on a row. Write U for the one-step integral operator with the temporal plaquettes and half the spatial action at each end, integrating the time bonds with Haar. Drop only configuration-independent factors, consistently on every step. U is real symmetric with strictly positive continuous kernel. It is nonnegative as an operator. Indeed in temporal gauge the temporal part is a product of \(\exp(\beta q\cdot q')\) on unit quaternions, with the dot product given by the normalized real trace of the relative element. Expand the exponential in tensor powers with nonnegative coefficients to get a positive kernel. Integrating the time bonds averages the second row over all vertex gauge transformations, a Haar orthogonal projection commuting with this kernel by simultaneous gauge invariance. The two spatial weights multiply on the two sides by the same positive function. This proves positivity for \(\beta\ge0\) as here. U is compact by square integrability. Use its nonnegative eigenvalues \(\lambda_i\), with multiplicities, and orthonormal real eigenvectors. All uses of a positive power include zero on the null space. Write
\[
 Z=\operatorname{Tr} U^{2L},\qquad k=U^n,\quad B_-=U^{L-n},\quad D_0=U^L,\quad B_+=U^{L+n}.
\]
These B's are kernels, distinct from P's response B. Z is the partition integral in this convention by composition (equivalently \(\|D_0\|_{\rm HS}^2\)). There is no change of ensemble.

Let M be the vector of kernels obtained by inserting Q on the arc from row 0 to z of length \(L-n\). It lies strictly inside. Put \(A=kM\), with multiplication denoting composition. The predictors on x,z and x,r are respectively \(A/D_0\) and \((Ak)/B_+\), with divisions **pointwise**. Indeed their pair densities are \(D_0^2/Z\) and \(B_+ B_-/Z\), using pointwise products. Thus
\[
 ZY=\|A\|_{\rm HS}^2,\qquad ZS=\|{\cal C}A\|_{\rm HS}^2,\qquad
 {\cal C}H=(Hk)\sqrt{B_-/B_+}.                                  \tag{S1}
\]
For any kernel H, the map \({\cal C}\) is a contraction. Apply conditional expectation from x,z to x,r to \(H/D_0\) under the density \(D_0(x,z)k(z,r) B_-(x,r)/Z\). This also works componentwise. In particular
\[
 {\cal D}=I-{\cal C}^*{\cal C}\ \in[0,I],\qquad
 Z(Y-S)=\|{\cal D}^{1/2}A\|_{\rm HS}^2 .                          \tag{S2}
\]
The sign test warns that the upper endpoint of such an interval must be taken seriously.

**PROVED · reflected test.** Write J for the same Q kernel from x to the row at \(L-2n\), removing n empty steps at the far end. Thus \(Jk=A=kM\). The distinction matters since M removes the steps at the near end. The opposite short arc traversed from x backwards to r is the mirror of the interval defining J.
Its reflected predictor, with conjugation accounted for by the Hilbert product, is \(J/B_-\). Its squared norm is
\[
 R_-=\frac1Z\int |J|^2 B_+/B_-,\qquad
 Y^2\le S R_- .                                                   \tag{S3}
\]
Indeed \(\langle Ak,J\rangle_{\rm HS}=\langle A,Jk\rangle_{\rm HS}=ZY\) by self-adjointness of k. Apply weighted Cauchy–Schwarz. Independently, conditional independence given x,r gives this overlap by splitting the reflected diameter word there. Either way the test price \(R_-\) is **not** Y. The approach of bounding it by the full \(\mathbf E|Q|^2\) fails to give the required scale. The difficulty is the inverse short-arc weight. The following argument instead works on the norm loss in (S2).


## 3 · What the actual preparation pays at the far end

**PROVED under the stated imports · right density matrix.** Let V denote the **kernel** like A with central insertion replaced by 1 and with the very same train, unrelated to hypothesis V of (7). Define trace-one operators on the far row
\[
 \rho_A=\frac{\sum_\alpha A_\alpha^* A_\alpha}{ZY},\qquad
 \rho_V=\frac{V^*V}{\|V\|_{\rm HS}^2}.
\]
For each fixed t,T the following holds, with no transfer trace bound as hypothesis:
\[
                  \boxed{\ \limsup_* \|\rho_A-\rho_V\|_1=0.\ }    \tag{S4}
\]
Here \(\|\cdot\|_1\) is the trace norm. This is uniform over **all** contractions on the right row, which can vary with the entire experiment. For example any family of right spectral subspaces costs exactly its selected no-mark weight up to a vanishing additive error in *fraction*. The same holds for multiplication by an indicator on z. Equation (6) in P only tests the conditional first moment of Q. This assertion tests the distribution of its predicted square and the off-diagonal matrix entries. It does not test arbitrary functions of x,z.

### 3.1 A finite inequality at one period

**PROVED.** At fixed train spacing and finite list of experiments, leave an empty interval after the last insertion. Let d be the length in steps from x to an auxiliary end in that interval, with \(2d<L\). In this subsection a kernel \(A_i=H_i U^{L-d}\) has all its insertions strictly inside the first d steps. Include the empty word if needed. For real coefficients \(b_i\) form
\[
 X=\sum_i b_i H_i^*H_i,\qquad
 W=\sum_i b_i A_i^* A_i=U^{L-d}XU^{L-d}.
\]
The list may include individual components, with signed coefficients, and finite linear combinations within a kernel. Then
\[
 \frac{\|W\|_1^2}{Z^2}
 \ \le\ \frac{\operatorname{Tr}(X U^{L-2d} X U^{L-2d})}{Z}
 \ \le\ \frac{\operatorname{Tr}(X^2 U^{2L-4d})}{Z}.               \tag{S5}
\]
For the first inequality, factor W with \(U^{L/2}\) on each side of \(U^{L/2-d}XU^{L/2-d}\). In pairing against a contraction E the other Hilbert–Schmidt factor is \(U^{L/2} E U^{L/2}\). Its norm squared is at most Z, since in the U basis
\[
 \sum_{ij}\lambda_i^L\lambda_j^L |E_{ij}|^2
 \le\frac12\sum_{ij}(\lambda_i^{2L}+\lambda_j^{2L})|E_{ij}|^2
 \le Z
\]
by the row and column bounds for a contraction. Take E the sign of W for the trace norm. For the second inequality put \(q=L-2d\). The middle numerator is \(\sum_{ij}|X_{ij}|^2\lambda_i^q\lambda_j^q\). Bound the eigenvalue product by the average of the two squares and use \(X=X^*\). All sums converge at this finite stage by boundedness and Hilbert–Schmidt composition, or by the displayed nonnegative majorants. The even L is available by N/CutoffTrajectory:35.

**Second derivation of (S5) · PROVED.** The second inequality also follows by Hilbert–Schmidt Cauchy–Schwarz on the two products \(X U^q\) and \(U^q X\). Their norms agree by adjunction, and either squared norm is the last numerator. For the first inequality diagonalize W. With \(F=U^{L/2-d}XU^{L/2-d}\) and eigenbasis \(e_i\) of W, sum \(|\langle U^{L/2}e_i,FU^{L/2}e_i\rangle|\) by putting the sign of each expectation on the corresponding rank-one test. The Gram matrix of the \(U^{L/2}e_i\) has squared sum Z, so the Hilbert–Schmidt norm squared of that signed sum of rank-one tests is at most Z, even for finite partial sums. This proves the bound by Cauchy–Schwarz without taking matrix entries of the dual witness in the U basis. These are author checks only.

### 3.2 Bringing both pairs to finite positions

**PROVED under the imports.** Keep the central difference displacement and all polynomial coefficients fixed for now. Write \(\lim_0\) for mesh, refined periods, then spacing s of the stations, in that order. For a central word \(Q_i\) with train polynomial \(P_i\), put
\[
 h_i(\chi)=|P_i(\chi)|^2
              \langle(\Theta Q_i)Q_i\rangle_\chi ,
 \qquad h=\sum_i b_i h_i .
\]
Here the central insertions are in coordinates translated so x is at time 0, the mirror is at 0, and the fixed shift T is included. Empty central pairs have reading 1. The bracket includes the conjugations and coefficients of the pair. The functions are continuous by the separated hierarchy. The central readings are real and nonnegative, also obtainable by testing the limiting squared norms against all squared signature polynomials and using density and full support.

Use the **last** expression in (S5) to bound the middle one. Its numerator divided by Z is an ordinary periodic expectation. The two factors X give two centered, internally reflected words, centered \(2d\) steps apart. There is an empty arc of length \(2L-4d\). No coincident insertion is involved at the join since the end of each H is blank. Choose d at each fixed s by rounding \(a d\) to a physical length \(m s\) in the sense \(a d\to m s\), for a fixed integer m larger than the largest station index with room for the offsets. This is possible on the period and mesh tails. Positions are fixed for the first two limits. In the spacing limit the centers are \(2m\) stations apart, the expanded trains have disjoint station lists, and one can translate the earliest index to zero. Thus N/Phases:31–48 applies to the **one** word after expansion. It gives
\[
 \lim_0 Z^{-1}\operatorname{Tr}(X^2 U^{2L-4d})=\int h^2\,d\mu .
\]
In particular the two pairs are read at the *same character*. The translation of each positive station and reflection of the negative stations give exactly the factors used in the diameter argument. Terms with an empty insertion, different train lengths or fixed fractional offsets use empty stations and the same common choice of d. There is no claim of uniform clustering at a half-period. The bound on a word there came from (S5), before taking any limit.

### 3.3 Removing a fourth-power localization cost

**PROVED under the imports.** In fact
\[
                 \limsup_0 \|W\|_1/Z\ \le\ \int |h|\,d\mu .         \tag{S6}
\]
To see the improvement over the \(L^2(\mu)\) bound just proved, approximate the continuous functions \(\sqrt{h_+},\sqrt{h_-}\) uniformly by signature polynomials \(P_+,P_-\) at fixed coefficients of the original experiment. This uses the same self-adjoint separating algebra as D:242. Use empty-center train kernels \(V_+,V_-\) for these polynomials, without normalizing them. Apply (S5) to \(W-V_+^*V_++V_-^*V_-\), enlarging m before the inner limits. The limiting upper cost is at most
\(\|h-|P_+|^2+|P_-|^2\|_{L^2(\mu)}\).
The two positive terms have trace norms divided by Z tending to \(\int |P_\pm|^2d\mu\). The triangle inequality and arbitrarily good uniform approximations give (S6). The auxiliary polynomials only prove a bound on the original kernels. They do not replace the selector in the experiment.

Apply (S6) to \(\sum A_\alpha^*A_\alpha-c V^*V\), where c is the selected central sum at fixed differences. The right side is
\[
 \int |P_{\rm tr}(\chi)|^2
       \left|\sum_\alpha\langle(\Theta Q_\alpha)Q_\alpha\rangle_\chi-c\right|
       \,d\mu(\chi)
\]
with \(Q_\alpha\) in this formula denoting just the central components. It tends to zero under the specified localization for **any** such approximants. The traces divided by Z tend to c and 1 respectively before multiplying the latter by c. For all sufficiently small fixed differences \(c>0\) by convergence to \(C(t+2T)>0\). Normalize and then take the difference limit. This proves (S4), with no fourth moment condition on the selector. No uniformity of four-point estimates in t or in an increasing train is used.


### 3.4 A controlled loss and the near-row issue

**PROVED · finite and ordered bounds.** Work on right row vectors viewed as columns, conjugating each row of A, so that its outer product is the contribution to \(A^*A\). Put
\[
 T_x=k\,\operatorname{mult}_{r}\!\left(\frac{B_-(x,r)}{B_+(x,r)}\right) k,
 \qquad D_x=I-T_x .
\]
These operators are continuous in x in norm and \(0\le D_x\le I\) by (S1)–(S2), testing kernels supported on arbitrary x sets and using full support. The following price involves the **unmarked** propagation and the no-central-mark density \(\sigma=\rho_V\). In it, \(H\) can be any countable list of Hilbert–Schmidt kernels with total square one, also viewed as one operator into the direct sum. Define
\[
 \delta(\sigma)=\sup_{H^*H=\sigma} \sum_\alpha\int
                 \langle H_\alpha(x,\cdot)^*,D_x H_\alpha(x,\cdot)^*\rangle\,dx .
\]
Here and below a star on a row means its conjugate column. No marked predictor enters this supremum. Set \(e=\|\rho_A-\sigma\|_1\). Then
\[
 \boxed{\quad \sqrt{1-S/Y}\le \sqrt{\delta(\sigma)}+\sqrt e,\qquad
          \liminf_* S/Y\ge 1-\limsup_* \delta(\sigma).\quad}       \tag{S7}
\]
Thus one may charge **zero** asymptotic loss for the use of the selected no-mark right state. One still has to pay for the dependence of the right test on the near row. The bound is optimal given only the right density constraint in this enlarged space, by definition of the supremum. This is no assertion that arbitrary kernels in it are realizable preparations.

For a proof, write \(A/\sqrt{ZY}=W_0\sqrt{\rho_A}\) by polar decomposition. Extend the partial isometry on its initial space to an isometry on the full right space by adding a disjoint copy of the output row space. Pad A by zeros. Then \(H=W_0\sqrt{\sigma}\) is admissible and the squared Hilbert–Schmidt distance is at most e. Here is the square-root inequality used in that assertion. For \(P=\sqrt{\rho_A}, Q'=\sqrt{\sigma}, J'=P-Q'\), test \(P^2-Q'^2=PJ'+J'Q'\) against \(\operatorname{sign} J'\). The trace is \(\operatorname{Tr}|J'|(P+Q')\), at least \(\operatorname{Tr}J'^2\), since in each eigenvector of \(J'\) the sum of the two nonnegative diagonal entries dominates the absolute difference. The sign test is contractive. Products are trace class by Hilbert–Schmidt bounds. Apply the triangle inequality after \({\cal D}^{1/2}\) to obtain (S7). In particular the same e controls all choices of right test and all lists simultaneously.

**PROVED · finite positive floor.** With \(b=\min_{x,r} B_-/B_+>0\),
\[
  S/Y\ \ge b\,\operatorname{Tr}(k^2\rho_A),\qquad
  1-\delta(\sigma)\ \ge b\,\operatorname{Tr}(k^2\sigma).
\]
Both traces are positive when the corresponding kernel is nonzero, because it ends with an empty positive power of U, which kills the kernel of k. Compactness gives b only at that cutoff. No survival of this floor through the limits is inferred.

**PROVED · selective use of (S4).** For any right orthogonal projection P, variable with the finite stage, throwing away \(A(I-P)\) costs at most
\[
          \sqrt{\operatorname{Tr}((I-P)\sigma)+e}
\]
in the normalized square root of the loss or of the retained norm. This follows by applying the contractions in (S1) or (S2) and trace duality. In particular every right sector rare in the selected no-mark density has now been paid, with no factor for rank, volume, cutoff or the norm of Q. The set may be defined spectrally, by far-row coordinates, or by any other right subspace. For a finite or infinite family with small *joint span* the charge applies once to the span.

**ARGUED · where this main attack stalls.** Replacing \(D_x\) by an x-independent test inside (S2) would let (S4) price it outright. The x-dependence cannot be dropped. Even identical right densities allow very different correlations of the right vectors with the x selecting the test. The bound (S7) allows every such association. In particular it permits rearrangements of the left vectors between very different energies. The narrower attempt below restricts that freedom at the physical scale.


## 4 · Narrower attempt · the two transfer energies and the cost of extending an empty arc

**ARGUED · aim.** Retain (S4) but exclude left vectors inconsistent with the physical energy differences. Look for the loss in the values of the *empty* propagator on the pairs still occupied. A low right energy alone need not keep those pairs typical. The estimates here keep the full bounded observable, even at pairs with arbitrarily large likelihood ratios.

### 4.1 Which pairs of energies can be charged

**PROVED under the imports.** On the positive spectral support let
\[
 u_i=\lambda_i^n,\qquad d_{ij}=u_i/u_j,\qquad
 a_0=A/\sqrt{ZY},\qquad \tau=e^{-Tm_W}.
\]
The subscript on \(a_0\) denotes a unit kernel, not the lattice spacing. Both null-space indices are absent in A by blank steps at both ends. For fixed \(T>0,\eta>0\) let \(\Pi=\Pi_{T,\eta}\) be the Hilbert–Schmidt projection onto pairs with both eigenvalues positive and \(|d_{ij}-\tau|\le\eta\). Then
\[
 \limsup_{t\to\infty}\limsup_*\|(1-\Pi)a_0\|_{\rm HS}^2=0.        \tag{S8}
\]
In fact let \(A'\) be the diameter kernel when the whole preparation is a further n steps from its near cut, without changing the train. It is \(k A k^{-1}\) on the matrix entries used here, where the right inverse just cancels n empty end steps. There is no inverse acting on general data. For any real b,
\[
 \sum_{\alpha ij}|d_{ij}-b|^2 |(a_0)_{\alpha ij}|^2
 =\frac{\|A'-bA\|_{\rm HS}^2}{ZY}
 \ \longrightarrow_*\ 
 \frac{\int e^{-(t+2T)E}(e^{-TE}-b)^2\,d\nu(E)}{C(t+2T)} .        \tag{S9}
\]
For the cross term use the mirror Gram with central separation \(t+3T\). Each side still has the same signature polynomial, since a finite common translation on one side has no effect on its phase reading. All word separations hold on the tails. This proves (S9) without an assumption on the signs of eigenvalue *differences* at cutoff. Taking \(b=\tau\), the right side vanishes at late t. Indeed the tilted probability above \(m_W+\epsilon\) tends to zero by comparison with the positive mass below \(m_W+\epsilon/2\), factoring out any fixed positive integrable time in both bounds. The continuous bounded integrand vanishes at the edge. Divide by \(\eta^2\) to prove (S8). In particular under the gapless hypothesis use \(\tau=1\) for every T. Neither n nor any thermal energy has been held fixed in lattice units.

**PROVED · joint restriction.** In (S7) one may restrict the supremum to lists H satisfying also \(\|(1-\Pi)H\|_{\rm HS}\le\epsilon\) for any fixed positive \(\eta,\epsilon\), after taking the two inner sets of limits, star then late t. Indeed the isometric replacement there has error at most \(\sqrt e\), so its off-strip norm is at most \(\|(1-\Pi)a_0\|+\sqrt e\). Equivalently, any test on the *unit* kernel which costs at most one in operator norm can be compressed to the strip at error at most \(2\|(1-\Pi)a_0\|\) in expectation. Thus an arbitrary amount of joint behavior outside the strip has zero limiting price. The strip by itself still allows two large energies tracking one another.

### 4.2 A bounded scalar test of the surviving joint information

**PROVED · controlled loss on the actual law.** In the following formulas x,z denote arguments on the two copies of the row space. In particular \(B_\pm(x,z)\) are evaluated at the **same configurations** even though the empty kernels have different lengths. Set
\[
 d\gamma(x,z)=|a_0(x,z)|^2\,dx\,dz,\qquad
 h_c(x,z)=c^2 B_-(x,z)/B_+(x,z),\qquad
 J_\ell=\int\frac{\ell}{\ell+h_c}\,d\gamma .                      \tag{S10}
\]
Here c is any positive transfer normalization varying with the finite experiment and \(\ell>0\). This is a single bounded test of the two diameter rows under the predicted **square**, without propagating the marked kernel to r. The loss side of this test is where \(B_+\) is large compared with \(c^2 B_-\). A constant rescaling of U changes nothing if c scales like k.

Take any spectral multiplier \(0\le g=g(k)\le1\) with \(0\le w=kg/c\le1\). For example take \(g(u)=\min(1,c/u)\) on \(u>0\), so \(w(u)=\min(1,u/c)\). This caps both tails before invoking (S4). Write \(m_f=\operatorname{Tr}(\rho_A f)\) here for the finite formula. If \(m_{g^2}>0\) put
\[
 p=\frac{m_g^2}{m_{g^2}},\qquad
 b=\frac{\ell}{m_{g^2}}\left[\frac{m_w^2}{J_\ell}-m_{w^2}\right]_+,
 \qquad
 {\cal F}(p,b)=
 \left[\sqrt{pb}-\sqrt{(1-p)(1-b)}\right]_+^2 .
\]
Then
\[
             \boxed{\quad S_n/Y_n\ \ge\ {\cal F}(p,b).\quad}       \tag{S11}
\]
All four moments used in p,b can be taken on the **no-central-mark** state with individual error at most e. This does not require that the unnormalized operator \(k/c\) be bounded along the sequence. A scale c, cutoff g and price \(\ell\) may be optimized jointly. The finite supremum can also include (S3) and the floor in §3.4.

To prove it set \(v=a_0 g/\sqrt{m_{g^2}}\). This unit vector has overlap \(\sqrt p\) with \(a_0\). By (S1), the retained square of \(a_0g\) is \(\int h_c |a_0 w|^2\). Weighted Cauchy–Schwarz gives
\[
 m_w^2=|\langle a_0,a_0w\rangle|^2
  \le (J_\ell/\ell)\big(m_{g^2}\|{\cal C}v\|^2+\ell m_{w^2}\big).
\]
Thus \(0\le b\le\|{\cal C}v\|^2\le1\). Map both unit vectors isometrically by \(f\mapsto({\cal C} f,{\cal D}^{1/2} f)\). Writing \(s=S_n/Y_n,\ B=\|{\cal C}v\|^2\) for this calculation only gives
\[
               \sqrt p\le\sqrt{sB}+\sqrt{(1-s)(1-B)} .
\]
Take angles in the closed first quadrant, with cosines \(\sqrt s,\sqrt B\). Their difference in absolute value is at most \(\arccos\sqrt p\). Since \(B\ge b\), the largest possible first angle is at most \(\min(\pi/2,\arccos\sqrt b+\arccos\sqrt p)\). This proves (S11). The threshold is \(p+b>1\), so part of the signal can be deliberately left uncontrolled. If \(m_{g^2}=0\), use the bound zero for this test.

**PROVED · how to use this without a quotient limit.** In p one can use \([m_g^{V}-e]_+^2/(m_{g^2}^{V}+e)\) and in b use
\[
 \min\left(1,\ \frac{\ell}{m_{g^2}^{V}+e}
         \left[\frac{[m_w^{V}-e]_+^2}{\overline J_\ell}
                         -m_{w^2}^{V}-e\right]_+\right),            \tag{S12}
\]
where \(m_f^{V}=\operatorname{Tr}(\sigma f)\) and \(\overline J_\ell\ge J_\ell\) is positive. Both replacements are lower bounds and \({\cal F}\) is nondecreasing in both arguments. Use zero at a degenerate denominator. These formulas hold **before** every limit. For instance an eventual margin \(p+b\ge1+\zeta\) for the lower bounds gives \({\cal F}\ge\zeta^2\), by multiplying the difference of square roots by their sum, which is at most one. Alternatively, with \(m_{g^2}^V\) bounded below and \(\ell\) fixed, the e errors can be dropped inside the inner limits when using a fixed positive upper bound for \(J_\ell\). There is no use of (S4) divided by a vanishing probability.

**PROVED · a useful special case.** If \(u/c\to1\) in the no-mark spectral probability in the relevant nested tails, the capped g,w have all four moments tending to one by boundedness. Then \(p\to1\), and any fixed \(0<j<1\) bounding \(J_\ell\) from above in upper limit gives at least \(\ell(1/j-1)\) in lower limit (capped at one). Even just \(\gamma\{h_c\ge h\}\ge f>0\) on those tails for some \(h>0\) gives \(j=1-f h/(\ell+h)\). Letting \(\ell\) grow **after** the estimates yields at least \(fh\). This example of using (S11) adds hypotheses. In general the capped price and the four no-mark moments must be evaluated together. There is no assertion of concentration of the thermal energy.


### 4.3 How much of the scalar price is paid

**PROVED · on the matched law.** Denote by R the multiplication operator \(\ell/(\ell+h_c)\) on kernels. Write \(N_{\rm R}\) for right multiplication by a positive contraction N on the row space. These symbols are local to this subsection. For the strip of (S8) define the empty-kernel price
\[
 d_N=\big\|\big[\Pi(R-N_{\rm R})\Pi\big]_+\big\|,\qquad
 \theta=\|(1-\Pi)a_0\|_{\rm HS}.
\]
Here positive part is spectral and the norm is the operator norm. An upper bound allowed in (S12) is
\[
 \overline J_\ell=\min\{1,\ \operatorname{Tr}(\sigma N)+d_N+2\theta+e\}. \tag{S13}
\]
Indeed \(-I\le R-N_{\rm R}\le I\). Compress its quadratic form to the strip and use the contraction estimate in §4.1, then (S4) on \(N_{\rm R}\). One may infimize over N with **no** change of e or \(\theta\). The right state, sign of the error, time scale and orientation of the ratio are essential. For a direct lower certificate, with \({\cal T}={\cal C}^*{\cal C}\), the same calculation gives
\[
 \frac{S_n}{Y_n}\ge \operatorname{Tr}(\sigma N)
       -\big\|\big[\Pi(N_{\rm R}-{\cal T})\Pi\big]_+\big\|
       -2\theta-e .                                                \tag{S14}
\]
Neither price calls for a uniform estimate on a low transfer block. One can use (S10)–(S12) on the mark alone if either operator test is too strong. For the gap consumer the strip can be centered at 1 under the zero-edge hypothesis. For S itself retain the actual center. At each fixed T, e and \(\theta\) cost zero on the prescribed late tails. There is no joint choice of a mesh and a diverging T in this statement.

**PROVED · handling rarity before selection.** There is also a way to discard right sectors using the ordinary empty torus, with a restriction on the order. Let \(\omega=U^{2L}/Z\) and let E be any right positive contraction. For fixed selector \(P_{\rm tr}\) and fixed physical differences let \(M_0=\sup_\chi |P_{\rm tr}(\chi)|^2\). Then
\[
 \limsup_0\big(\operatorname{Tr}(V^*V E)/Z-M_0\operatorname{Tr}(\omega E)\big)
 \le0 .                                                           \tag{S15}
\]
Indeed approximate \((M_0-|P_{\rm tr}|^2)^{1/2}\) uniformly by another train polynomial. Add its positive Gram to \(V^*V\) and subtract \(M_0 D_0^*D_0\). Equation (S6) makes the normalized trace norm of this signed combination arbitrarily small in upper limit. Drop the positive Gram in testing against E. This proves (S15) even when the tests vary. In particular a right sector with empty weight tending to zero **for each fixed selector before localization** has zero selected price. One cannot multiply a late small probability by a common bound on \(M_0\), since it need not exist.

**ARGUED · unresolved part.** The first unpaid estimate in the scalar version is enough control of the large values of \(B_+/(c^2 B_-)\) on the *joint* diameter square to clear \(p+b>1\) with a tail margin for some compatible choices of c, g and \(\ell\), using the actual no-mark moments. The upper bound (S13) would suffice if small enough. Its first two terms are not shown small. There is no conclusion that the empty spectrum lies in one multiplicative window. The direct version needs a positive lower margin in (S14), or in (S7) with the restrictions just proved. These are sufficient estimates, with no strict-weakening claim. The only unconditional numerical lower bound I obtain for the requested iterated fraction is zero. I have not shown that zero is attained for the Wilson preparation.


## 5 · Controls and scope

### 5.1 A joint mark on an actual periodic path measure

**PROVED · outside the Wilson class.** This tests the remaining inference in §4. It makes the relative energies **identical**, the right density **exactly** that of the empty preparation, and even the absolute transfer multipliers uniformly close to one, yet loses the signal. In particular (S4), (S8) and the separate predictions alone cannot pay (S10) in that class.

Use an integer physical circumference P tending to infinity, mesh first with \(2La=P\). Take \(N=P^2\) independent spins and \(\epsilon=P^{-4}\). With counting measure, one spin has symmetric stochastic transfer over physical length s
\[
 U_s=\begin{pmatrix}p_s&q_s\\q_s&p_s\end{pmatrix},\quad
 p_s=(1+e^{-2\epsilon s})/2,\quad q_s=1-p_s .
\]
The constant and alternating eigenvectors have eigenvalues 1 and \(e^{-2\epsilon s}\), so the one-step transfer \(U_a\) composes to this formula. For the product use \(\mathbb U_s=U_s^{\otimes N}\) and periodic trace normalization. Let F flip **all** spins. Mark a single strictly interior step \((y,y')\) by
\(\mathbb U_a(y,Fy')/\mathbb U_a(y,y')\).
Multiplication replaces the transfer there by \(\mathbb U_a F\). F commutes with every \(\mathbb U_s\) and is orthogonal. The mark has no uniform raw bound.

Write \(l=P/2,\ v=na\). At the diameter the kernel is \(\mathbb U_l F\). Its normalized right density is exactly that of \(\mathbb U_l\), its Y is one and its matrix entries join only equal energies. Every eigenvalue of \(\mathbb U_v\) is at least \(e^{-2\epsilon v N}\to1\) for fixed T. The conditional prediction given **any** single row is the same scalar
\[
 m=\left(\frac{1-e^{-2\epsilon P}}{1+e^{-2\epsilon P}}\right)^N .
\]
Indeed closing the path at that row gives the ratio of the diagonals of \(\mathbb U_P F\) and \(\mathbb U_P\). Subtract m to get a mark invisible at either end separately, with \(Y=1-m^2\). This changes the normalized right density by a trace norm tending to zero. For example, in Hilbert–Schmidt units the kernel change divided by the original norm is m, and the trace norm change in a Gram is at most the norm change times the sum of the two norms by factoring the difference.

For one uncentered flip, classify the x,r entries as equal or opposite. By (S1) the retained square is
\[
 s_1=\frac{q_{l+v}^2 p_{l-v}/p_{l+v}
          +p_{l+v}^2 q_{l-v}/q_{l+v}}{p_l^2+q_l^2},\qquad
 1-s_1=\frac{4b(a'-b)}{(1-b^2)(1+a'b)},                            \tag{S16}
\]
where \(a'=e^{-2\epsilon(l-v)}, b=e^{-2\epsilon(l+v)}\). The two row multiplicities cancel. For the second equality use \(p_l^2+q_l^2=(1+a'b)/2\) and expand, as in Bounds.flipLoss. The product has squared norm \(s_1^N\) by independence. Its centered ratio is \((s_1^N-m^2)/(1-m^2)\). First \(v\to T\). Next \(a'-b\sim4\epsilon T,\ 1-b^2\sim4\epsilon(l+T)\) by differentiability of the exponential, and \(b,a'\to1\). Thus \(P(1-s_1)\to4T\). At every \(T>0\), \(s_1^N\le e^{-N(1-s_1)}\to0\) and \(m\to0\). The centered retention tends to zero.

**Independent path check · PROVED.** Under the original single-spin bridge from x back to itself, the probability of an opposite r is proportional to \(q_{l+v}q_{l-v}\), of an equal r to \(p_{l+v}p_{l-v}\). In the marked arc the last state is toggled. Thus the prediction is respectively \(p_{l+v}/q_{l+v}\) and \(q_{l+v}/p_{l+v}\). Squaring and averaging gives the first expression in (S16). One can see the bad set in (S10) directly. Under the uncentered diameter square each coordinate is opposite with probability \(p_l^2/(p_l^2+q_l^2)\). The probability of any exception is at most \(N q_l^2/(p_l^2+q_l^2)\to0\) since \(q_l=O(P^{-3})\). On all-opposite pairs with \(c=1\), \(h_c=(q_{l-v}/q_{l+v})^N\to0\), since \(1-q_{l-v}/q_{l+v}\sim 2T/(l+T)\) after the mesh limit. Centering has vanishing effect on this bounded test by the same norm comparison. Thus \(J_\ell\to1\) for fixed \(\ell>0\).

The pure flip has a static diameter reading. To test the objection that a vacuum atom is doing the work, tensor the **centered** mark with the independent wave mark of P:396–427. Conditional expectations factor with both sets of rows observed. The diameter squared norm multiplies by \(1-m^2\to1\), so its limit is now the strictly positive Laplace sum with no zero atom in (23). The retained fraction multiplies by the centered ratio and tends to zero. Every one-row prediction still vanishes. This is a product control, with no Yang–Mills identification. In particular it uses a growing, nonlocal flip and does not have the fixed Wilson stencil of the brief. It does not disprove a statement confined to the matched family.

### 5.2 Wave, phase and slab

* **CITED · CHECKED by Opus 5.6, Check 0:198–210,465.** The periodic Gaussian soft modes of P:396–427 alone have \(S_n/Y_n\to_*1\) and K zero. Their occupied spatial fraction vanishes late for arbitrarily light tails. Thus a radiative signal need not fail S. The physical loss test alone cannot exclude massless waves. No such conclusion for an interacting Coulomb phase is being imported.
* **PROVED under the imports · phase.** A phase variable shared by the two ends can survive even on the vacuum train. The reference in (S4) keeps this weight. Equation (S6) suppresses the difference using \(L^1\) of the phase readings times the squared selector. It is invalid to argue just from the smallness of a test on an unselected mixture at the end of localization. A phase label constant in time would be predicted by either row if observed there, and P:84–90 rules out a surviving such first moment for this mark. A label modulating a joint code is a different issue.
* **ARGUED · slab.** A surviving degree of freedom visible only through a joint boundary correlation can still exhaust the estimate, as in §5.1. A mode entirely absent from the diameter predictor makes no contribution to Y. That fact alone says nothing about a state of another Hilbert space. The transfer to the full physical gap here requires cyclicity of all physical words, the same stress implementing the transformations on them and the other detector premises of P:24–35. An added sector outside that implementation would require a separate argument. A cutoff excitation absent from the resulting physical theory does not by itself obstruct the Clay gap.


## 6 · What this buys in (5)

**PROVED · exact shortfall test.** One way to specify the outstanding bound without a quotient of two predictions is to fix \(\zeta>0\) and ask for
\[
 J_\ell\big(\ell m_{w^2}+(1+\zeta)m_{g^2}-m_g^2\big)
                         \ \le\ \ell m_w^2,\qquad m_{g^2}>0.      \tag{S17}
\]
This is exactly the \(p+b\ge1+\zeta\) test in §4.2, since \(p\le1\). For a sufficient test solely with no-mark moments and the bounded joint price, replace \(m_{w^2},m_{g^2}\) by their V values plus e and \(m_g,m_w\) by their V values minus e floored at zero. Require a positive lower bound on the corrected \(m_g\) for that use. One may also use (S13) for the first factor. A strictly positive margin in the corrected test on common tails would pay S with at least \(\zeta^2\). Neither (S17) nor a bound uniformly away from zero in (S14) is proved here. Failure of either sufficient test would not refute S.

**PROVED conditional on P.** Let \(s_f\in[0,1]\) be any finite-stage lower certificate from the preceding bounds, including the maximum of applicable certificates. Restore P's symbols B, F, K and V. At positive denominators the shielding of P:263–269 and (5) give
\[
 F\ge s_f\,Y_n/S_0,\quad
 B\ge\frac{\sum r_j}{\sum S_j}\,s_f\,Y_n/S_0,\qquad
 naB^2\le (1-s_f Y_n/S_0)\big[(a+1/\rho)B+K\big].               \tag{S18}
\]
For the last inequality the bracket is nonnegative. A certificate controlling only the *limiting* fraction is used through the corresponding eventual lower bounds with arbitrary slack. For fixed T, \(Y_n/S_0\to_* C(t+2T)/C(t)\to e^{-2Tm_W}\) at late t by the tilt in (S9). If the edge were zero, a strictly positive tail fraction and V on the same tuple would bound B below throughout the nested tails. Dividing (S18) by T and using \(B\le1\), \(na/T\to1\) first, forces a positive lower limit for \(K/T\) as T grows, contrary to K. A proof just for the zero-edge case would suffice for this contradiction. It would leave S at a positive edge undecided.

For the one-duration use, suppose the late lower fractions at a common T are \(s_*,v_*>0\) for retention and response, and the late lower limit of \(K/T\) is at most \(k_*<\infty\). If \(x_*\) is the positive root in P:434–451 of
\[
 v_*^2 x^2-(1-x)(k_*+v_*x/(\rho T))=0 ,
\]
then \(s_*>x_*\) gives \(m_{\rm phys}\ge (4T)^{-1}\log(s_*/x_*)\) by P (24)–(25) and the detector (plan-2533-H-astra63.md:327–363, checked scope in P:26–35 and Check 0:79–95). In particular full retention would suffice with any finite price and positive response. The different stages of each lower limit stay nested. Only the price uses subsequences and all fractions have to hold on the same tails. No such triple is supplied here.

**ARGUED · decision under P:231–239.** One ordinary S session spent. The right density and relative energy restrictions give inputs to a controlled loss, pending the one independent check. The physical comparison stays open. The spin control tests an inference on a larger class. It supplies no rejection of S, a Wilson branch, or another team's work. No repair request, exhaustion of the physical question, strict weakening, band move or gap claim. No use of V or K as a proved premise.


## 7 · Kernel and work record

**CHECKED by the author · finite scope only.** All support files are in `ym4d-S-2551/`. The report is the only output outside that directory. No SSH, external fetch, other numerical job, post, commit or record edit. The generic physics-loop skill's repository freshness and workflow references were absent from this staging. I used the staged lane sources, owner's rules and logistics footer. I did not launch a campaign or make a PR. The single checkpoint is checkpoint.md. The audit script checks source identities, theorem/print correspondence, successful log lines in the report and the final result marker. The independent check assigned to another session is pending.

**CHECKED · process.** The shell inventory passed (audit.log). The sandbox denied nice's setpriority request for that file and log inventory, which ran at the default priority. No numerical experiment was run. The first preflight could not enumerate processes with pgrep (preflight-01.log), and started no Lean job. The guard then used lsof with a live shell PID as positive control and required no lean process and at least 40 percent free from memory_pressure before each run. The logged free percentages for runs 02, 03 and 04 were 67, 68 and 68. From the support directory the commands executed by guard.sh were equivalent to

~~~sh
ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0 ~/.elan/bin/lean -j1 -M 4000 Joint.lean
ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0 ~/.elan/bin/lean -j1 -M 4000 Bounds.lean
ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0 ~/.elan/bin/lean -j1 -M 4000 Margin.lean
~~~

Joint.lean uses plain decide. Bounds.lean uses kernel-checked proof terms and decide +kernel at the two list base cases. No native evaluator or admitted theorem is used for a result. The Joint output is verbatim in §1. Bounds checks the rational spectral slack and its list sum in (S5), the finite summation and optimization of scalar square inequalities underlying weighted Cauchy–Schwarz in (S11), a rational unit-circle identity for the margin, and the cleared spin identities for (S16), composition and the diagonal flip numerator. For the angle check take \(r=\sqrt{s}, z=\sqrt{1-s}, c=\sqrt B, d=\sqrt{1-B}\). The identity gives \(p+B-1\le r\) directly using the overlap bound. The rational checks do not certify the real-variable extensions, compact operator theory, Wilson integration, train limits, reconstruction, asymptotics, or a physical estimate. Those arguments are written above or imported at the stated scope.

**CHECKED · final Bounds output verbatim, lean-04.log**

~~~text
'Bounds.pairSlack' depends on axioms: [propext, Classical.choice, Quot.sound]
'Bounds.paired' depends on axioms: [propext, Classical.choice, Quot.sound]
'Bounds.sumTest' depends on axioms: [propext, Classical.choice, Quot.sound]
'Bounds.price' depends on axioms: [propext, Classical.choice, Quot.sound]
'Bounds.angleSlack' depends on axioms: [propext, Classical.choice, Quot.sound]
'Bounds.flipLoss' depends on axioms: [propext, Classical.choice, Quot.sound]
'Bounds.spinProduct' depends on axioms: [propext, Classical.choice, Quot.sound]
'Bounds.zeroMean' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

**CHECKED · Margin.lean, additional rational implication.** Given (S17), the weighted square bound and the overlap and unit-vector hypotheses, the two theorems check the implication to the \(\zeta^2\) floor by clearing positive factors and using the polynomial slack. Here b in fromPrice denotes the actual trial retention \(B=c^2\) in the angle calculation. Both preflights 05 and 06 logged 68 percent free and no lean match. The successful lean-06.log reads verbatim

~~~text
'Margin.fromPrice' depends on axioms: [propext, Classical.choice, Quot.sound]
'Margin.toFraction' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

**FAILED build · lean-05.log.** Automatic square nonnegativity failed and a subtraction lemma name was unavailable. The successful source gives a sign split and an explicit subtraction inequality. Verbatim axiom lines from the failed attempt, not used

~~~text
'Margin.fromPrice' depends on axioms: [propext, Classical.choice, Quot.sound]
'Margin.toFraction' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]
~~~

**FAILED build · full lean-03.log verbatim.** Two empty-list goals were left by simplification. The provisional axiom output in this failed build is unusable. Both cases were closed explicitly in run 04.

~~~text
'Bounds.pairSlack' depends on axioms: [propext, Classical.choice, Quot.sound]
Bounds.lean:22:8: error: unsolved goals
case nil
⊢ 0 - 0 = 0
'Bounds.paired' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]
Bounds.lean:40:8: error: unsolved goals
case nil
t : Rat
h : ∀ (r : Row), r ∈ [] → 2 * t * r.x ≤ r.y + t ^ 2 * r.z
⊢ 0 ≤ 0 + 0
'Bounds.sumTest' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]
'Bounds.price' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]
'Bounds.angleSlack' depends on axioms: [propext, Classical.choice, Quot.sound]
'Bounds.flipLoss' depends on axioms: [propext, Classical.choice, Quot.sound]
'Bounds.spinProduct' depends on axioms: [propext, Classical.choice, Quot.sound]
'Bounds.zeroMean' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

RESULT: PROVED in writing under the stated imports the same-period far-row trace-norm comparison (S4), the relative-energy restriction (S8) and controlled retention bounds (S7), (S11)–(S15) with consumer (S18). CHECKED only the stated finite parts in Lean. FAILED to prove or refute S on matched SU(2). The first unproved step here is a positive tail margin in (S17) controlling the joint empty-arc ratio on the marked diameter square, or a compatible direct lower bound. No mass gap proved.
