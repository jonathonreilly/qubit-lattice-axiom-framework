# HS203. Nonlinear functions of many Wilson action blocks against the entire exterior

26 December 2026 UTC. Working argument, OpenAI/gpt-6.3-astra/max gap-20261215-203-outside. Use [TP202 §3](phase202.md)'s volume-first stationary Wilson laws with the stated axial reflections and positivity. Pure isotropic four-dimensional SU(2), probability Haar, $S=\beta\sum_p h_p$, $h_p=1-\operatorname{Tr}U_p/2$. The ordinary row transfer has both half weights, integrated time links and actual Perron division. Use $a_x$ and $B_0$ of TP202, $p$ the pressure per site. No empirical input or framework axiom.

## 1. Test

Put $c=9/2$. Take $N$ axis-aligned lattice four-cubes with disjoint interiors, sides $m_j\ge m$, allowing shared boundaries. Write
$$
 X_j=m_j^{-2}\beta\sum_{x\text{ unit cube in }j}(a_x-Ea_x).
$$
Let $Y$ contain all links outside the open blocks, including links lying in their boundary faces. Thus the interior of a link entering a block from its boundary is in the block. For sufficiently large $\beta$ and $m\ge2$, set
$$
 \rho=m^{-1}+\beta^{-1/2}\log\beta+\max_j(\operatorname{Var}X_j-c)_+ .
$$
Then with $d_{\rm TV}$ the supremum over events,
$$
 d_{\rm TV}\big(\mathcal L(X,Y),\,N(0,c)^{\otimes N}\otimes\mathcal L(Y)\big)
       \le C\min(1,\sqrt{N\rho}).                                   \tag{1}
$$
The variance term can be replaced by $(\beta^2B_0(\beta)-c)_+$ using [CR201 (5)](critic201.md). Hence at $N\rho\to0$ every uniformly bounded function of the $N$ action sums, even varying discontinuously with the cutoff, loses its centered reflected norm if all blocks are in the future. The reflected function uses only $Y$. This includes every fixed time buffer. The joint TV concerns average conditional error, with no supremum over individual boundary values.

## 2. A resolvent on the entire block

Use only $\sup_p E\exp(\beta h_p/2)\le C$ locally, from TP202 §3 by reflection doubling and pressure differences. Work in one block of side $l\ge2$, $n=l^4$. Vary every positive link not lying in its boundary faces. Every plaquette meeting a varied link is wholly within this block and appears with total weight one in the sum of $a_x$, since both axes transverse to it are interior. Thus the derivatives are exactly those of the ordinary action.

Let $D_i$ denote left multiplication derivatives, one per varied link and unit imaginary quaternion basis element. They are divergence-free for Haar. Put $F_i=D_i S$, $H_{ij}=D_j F_i/\beta$, $H_s=(H+H^t)/2$. Only touching terms of $S$ enter. Use $R_{x,k}=\operatorname{Ad}(U_{x,k})$, transporting colors from $x+\hat k$ to $x$. Define
$$
 (Gz)_{x,k}=z_x-R_{x,k} z_{x+\hat k}
$$
on vertex colors zero on the boundary. On fields of link colors based at the initial vertices define $L$ separately on each orientation $k$. Take the nearest-neighbor Laplacian on its rectangular array of bases, with longitudinal Neumann conditions and transverse Dirichlet conditions. Thus the index in direction $k$ ranges from 0 to $l-1$, the other indices from 1 to $l-1$. Omit missing longitudinal differences and extend by zero in the other directions. In every forward difference from $x$ to $x+\hat j$ use $R_{x,j}$ on the latter color, and take the sum of difference squares as the quadratic form.

**Local comparison.** There is a nonnegative diagonal matrix $\Delta$, with entries bounded by $C$ times the sum of the chord lengths $|U_p-1|$ over incident plaquettes, such that
$$
 H_s\ge-\Delta,\qquad
 -\Delta\le H_s+GG^t-L\le\Delta,\qquad
 \|H\|\le C.                                                       \tag{2}
$$
At identity the Hessian of each face is the square of its signed curl, by the quadratic term of $1-\operatorname{Re}U_p$. Along a link the diagonal count is six plus the number of interior endpoints from $GG^t$, giving precisely the diagonal of $L$. Successive collinear links have the matching entry from $GG^t$ alone. On a face the opposite parallel entries agree with the transverse Laplacian coupling. Perpendicular entries through the same vertex cancel between the face and $GG^t$ since the vertex is interior when both links vary. This enumerates all entries. For general fields the collinear and vertex diagonal comparisons still hold exactly for the vertex terms. For each face use a fixed gauge making three links identity, then the fourth differs by one chord. All matrix blocks transform by the same orthogonal base rotations. In the chosen frame the face Hessian, its matching perpendicular vertex terms and parallel transverse couplings differ from their identity values by at most a constant times that chord by smoothness. This proves both form bounds by summing the local errors. No field-dependent gauge is differentiated. The norm bound follows by bounded degree.

**Deterministic inverse bounds.** Let $\lambda=\beta^{-1/2}$, $J=\log\beta$ and $A=(L+\lambda I)^{-1}$. With constants uniform in $l$,
$$
 \|A\|\le\lambda^{-1},\quad
 \sup_i A_{ii}\le C,\quad \sup_i(A^2)_{ii}\le C J,\quad
 \sup_i\sum_j |A_{ij}|\le C/\lambda.                               \tag{3}
$$
Indeed expand $A$ as the Neumann series in $(8I-L)/(8+\lambda)$ with initial factor $(8+\lambda)^{-1}$. The norm of each color block is dominated term by term by the entry of the same series with all rotations identity. The nonnegative scalar matrix $8I-L_{\rm flat}$ has row sums at most eight. This proves the last bound and gives diagonal domination also for $A^2$. The flat scalar eigenbasis consists of one normalized discrete cosine on $0,\ldots,l-1$ at half steps and three normalized sines on $1,\ldots,l-1$. Squared entries are $\le C l^{-4}$. Its eigenvalues are sums of $4\sin^2(\pi j/(2l))$, $0\le j<l$ in the longitudinal direction and $1\le j<l$ in the others. Grouping by maximum frequency $r$ gives for the diagonal of inverse power $a=1,2$ at most
$C l^{-4}\sum_{r=1}^{l-1}r^3(\lambda+c_0r^2/l^2)^{-a}$.
Splitting at $l\sqrt\lambda$ proves (3).

**Score.** Put $u=AF$, $v=u/(2\beta)$, $B=F^tv$, $D=B-\sum_i D_i v_i$ and $M_{ij}=D_j v_i$. Haar integration by parts conditionally on unvaried links gives $E[D f]=E[v\cdot\nabla f]$, hence $ED=0$. Write $e_l=l^{-1}+J/\sqrt\beta$. We show
$$
 E(cn-\operatorname{tr}M)_+\le Cn e_l,\qquad
 EB\ge cn-Cn e_l,\qquad ED^2\le EB+C n e_l .                     \tag{4}
$$

First $E|u|^2\le C n\beta$. To prove this, let $Z=E|u|^2/(n\beta)$ and $L_i=D_i L$. Each $L_i$ has bounded coefficients on a fixed neighborhood of $i$ with bounded overlap. By integration by parts,
$$
 n Z= E\operatorname{tr}(A^2 H)
 -\beta^{-1} E\sum_i e_i^t(A L_i A u+A^2 L_i u),
$$
where $e_i$ are coordinate vectors. Indeed $D_i A=-A L_i A$. From (2) the first term is at most $\operatorname{tr}A+ \operatorname{tr}(A^2\Delta)$ in expectation, hence $O(n)$ by (3) and $E\Delta_{ii}\le C/\sqrt\beta$. The local entries of $A,A^2$ are bounded by $C,CJ$ by positivity. By Cauchy on the neighborhoods the absolute derivative sum before the factor $\beta^{-1}$ is at most $C\sqrt n(|A u|+J |u|)$. Thus $Z\le C+C(\lambda^{-1}+J)\sqrt{Z/\beta}$, proving the claim.

We have $2M=AH+Q$, with column $Q_i=-A L_i u/\beta$. By (3) every column of $A$ has squared norm at most $CJ$. Locality now gives
$$
 E\|Q\|_F^2\le C n J/\beta,\qquad \|AH\|_F^2\le C n J ,
$$
where the subscript denotes Frobenius norm. For the trace put $T=A^{1/2}H_s A^{1/2}$ and $E_0=A^{1/2}\Delta A^{1/2}$. Then
$$
 -E_0\le T\le I+E_0,\quad
 E\operatorname{tr} E_0\le C n/\sqrt\beta,\quad
 E\operatorname{tr} E_0^2\le C n J/\beta .
$$
For the last inequality $\operatorname{tr} E_0^2\le \sum_i\Delta_{ii}^2(A^2)_{ii}$ by twice the product bound. In particular $\operatorname{tr}(T^2-T)\le\operatorname{tr}(E_0+E_0^2)$ by evaluating in a $T$-eigenbasis and using diagonal Cauchy.

To count the subtracted gradient, set $W=A^{1/2} G$. By (2), $WW^t\le I+2E_0$. Its rank is at most $3(l-1)^4$, giving an upper trace bound by this number plus $2\operatorname{tr} E_0$.
There are $12l(l-1)^3$ link variables counting color. Thus from (2),
$$
 \operatorname{tr}(AH)=\operatorname{tr}T\ge
 12l(l-1)^3-3(l-1)^4-\lambda\operatorname{tr} A-3\operatorname{tr} E_0.
$$
It follows that $E(cn-\operatorname{tr}M)_+\le Cn e_l$ and $EB=E\operatorname{tr}M\ge cn-Cn e_l$. No lower rank estimate on the transported gradient is needed.

Integrating by parts once more gives
$$
 ED^2=E\{\beta v^t H v+\operatorname{tr} M^2
                  -\sum_{i,j} v_i [D_i,D_j]v_j\}.
$$
Indeed expand $E\sum_i v_i D_i D$, commute the two derivatives of $v_j$ and integrate the $D_j$ term. The commutator acts only within a link, with bounded structure constants, so costs at most $C E|v|\|M\|_F=O(n\sqrt{J/\beta})$. For the first term $\beta v^t H v\le B/2+\beta v^t\Delta v$ by (2). The last term costs $O(n\sqrt{J/\beta})$ in mean. For each diagonal entry split at $C_1\sqrt{J/\beta}$, using $E|v|^2\le Cn/\beta$ below and $\max_i |v_i|\le C/\lambda$ from (3) and $|F_i|\le C\beta$ above. The individual tail probabilities are at most $\beta^{-10}$ for sufficiently large $C_1$ by the local moment bound. There is no maximum over the full volume in this probability estimate.

For the second term $\operatorname{tr}((AH)^2)\le\operatorname{tr} T^2$ since the skew part of $A^{1/2}H A^{1/2}$ contributes its negative squared Frobenius norm. The bounds on $Q$ and $T^2-T$ therefore give
$$
 E\operatorname{tr}M^2\le\tfrac14 E\operatorname{tr}(AH)+O(nJ/\sqrt\beta)
                   =EB/2+O(nJ/\sqrt\beta).
$$
This proves (4). In particular the analysis only required a lower estimate on the mean score coefficient. Its upper estimate will follow from the variance of the actual reading.

## 3. The full exterior and the number of readings

Put $W_j=X_j/\sqrt c$, $D'_j=D/(m_j^2\sqrt c)$ and $B'_j=B/(c m_j^4)$ using the score of block $j$. The other readings and $Y$ are unchanged by its link derivatives. Hence
$$
 E[D'_j f(W,Y)]=E[B'_j\partial_j f(W,Y)],\qquad
 E(W_j-D'_j)^2+E|B'_j-1|\le C\rho .                                \tag{5}
$$
Indeed $E W_j D'_j=E B'_j\ge1-C e_{m_j}$ and $E(D'_j)^2\le E B'_j+C e_{m_j}$ by (4). Consequently
$$
 0\le E(W_j-D'_j)^2\le E W_j^2-E B'_j+C e_{m_j}.
$$
This gives the missing upper $E B'_j\le1+C\rho$, and $E(1-B'_j)_+\le C e_{m_j}$ by $B=D+\operatorname{tr}M$, (4) and $ED^2\le C m_j^4$ (use $\operatorname{tr}T\le\operatorname{tr}(I+E_0)$). This proves (5).

At each sufficiently large fixed coupling the square expansion already proves
$$
 \beta^2 B_0(\beta)\ge c-C\beta^{-1/2}\log\beta .                    \tag{6}
$$
Send the block side to infinity, using CR201 (5). At each $\beta$ this argument only needs one such law, available from ordinary even periodic boxes under the stated reflection inputs.

We use the elementary normal test of Nguyen Tien Dung and Hoang Thi Phuong Thao, [Total variation bounds in the Lindeberg central limit theorem, v2, (2.1)–(2.2), Lemma 2.1 and (2.7)](https://arxiv.org/pdf/2511.02391#page=3). In their Theorem 1.1 the summands are independent, centered, of positive finite variance and have absolutely continuous densities with finite standardized Fisher information. For $J_i$ equal to that information plus one, $b^2=\sum\sigma_i^2$, the bound is $\sqrt{8\pi\max_i J_i/(1-\max_i\sigma_i^2/b^2)}\,\sum_i E[|X_i|^2(b\wedge|X_i|)]/b^3$ for the normalized sum. Here the comparison normal is standard. Their first step on interval supports uses exact scalar Stein kernels to replace the summands times the test by derivatives, then conditions on a removed variable using independence and the remaining sum's score. We only use the first test idea. Equation (5) permits a residual, shared boundary data and dependent marks.

Take a smooth bounded test $h$, $|h|\le1$, of all standardized readings and $Y$. Denote by $h_j$ its integral over coordinates after $j$ with independent standard normal laws. Put $g_j=h_j-h_{j-1}$, and solve $(\partial_j-w_j)f_j=g_j$ at fixed prefix and exterior. For $x=w_j$ use
$$
 f_j=e^{x^2/2}\int_{-\infty}^x g_j(t)e^{-t^2/2}\,dt.
$$
Zero Gaussian mean permits the opposite tail at positive $x$. The tail estimate from integrating $t/x$ times the density for $t\ge x>0$ yields $|xf_j|\le2$, and $|f_j|\le\sqrt{2\pi}$, $|\partial_j f_j|\le4$. Therefore for $T=\sum_j E f_j^2$ and any $|a_j|\le1$ depending only on $Y$ and the earlier coordinates, (5) and Cauchy give
$$
 \left|\sum_j E a_j g_j\right|\le C(N\rho+\sqrt{N\rho T}).
$$
The same bound holds for $\sum_j E(\partial_j-w_j)(w_j f_j^2)$ since $|w_j f_j^2|\le 2|f_j|$ and its derivative is bounded. Now
$$
 g_j^2=f_j^2+(\partial_j f_j)^2-(\partial_j-w_j)(w_j f_j^2),
 \qquad
 \sum_j g_j^2=h^2-h_0^2-2\sum_j h_{j-1}g_j .
$$
It follows that $T\le1+C(N\rho+\sqrt{N\rho T})$. If $N\rho\le1$, $T$ is bounded, so taking $a_j=1$ proves (1). Smooth tests in the real coordinates and continuous cylinder tests in $Y$ suffice by regularity and approximation on compact subsets of the countable product. The remaining range uses $d_{\rm TV}\le1$.

## 4. Offset windows

Take [SQ160i (2)](pressure160i.md) as an input, so $p=p_0+O_\eta(\beta^{-2+\eta})$ with $p_0=\text{const}-c\log\beta+\kappa/\beta$. Since $B_0$ agrees almost everywhere with the density of the absolutely continuous part of the positive measure $p''$ by triangular differentiation, (6) gives a lower bound on that measure. The differentiation assertion follows at every Lebesgue differentiation point of the measure by writing the triangular kernel as an integral of symmetric interval indicators. On $[b/2,3b]$ compensate $p-p_0$ by a quadratic of second derivative $C_\eta b^{-2-1/2+\eta}$. Convexity and both secants of length $b^{1/4}$ bound $|p'_\pm-p_0'|$ on $[b,2b]$ by $C_\eta b^{-2-1/4+\eta}$. Integrating by parts with $\beta^2$ and including possible endpoint atoms as in TP202 gives for $0<W\le b$
$$
 \frac1W\int_b^{b+W}(\beta^2B_0(\beta)-c)_+\,d\beta
 \le C_\eta\big(b^{-1/2+\eta}+b^{-1/4+\eta}/W\big).                 \tag{7}
$$
Here the negative part costs at most the error of (6). In particular at logarithmic running with $\min m_j$ growing exponentially in $b$, any $N=N(b)$ with $N(b^{-1/2+\eta}+b^{-1/4+\eta}/W)\to0$ for some $\eta>0$ is allowed outside exceptional sets of vanishing relative length. This uses (1) and Markov's inequality. For fixed $N$ this allows $W\ge b^{-1/4+\epsilon}$ for any fixed $\epsilon>0$. At a prescribed coupling the variance hypothesis still matters.

## 5. Controls and choice

* Independent standard Gaussian readings have zero discrepancy from the comparison law and no reflected signal.
* A stationary standard Gaussian autoregression sampled at mesh $1/m$ with one-step correlation $e^{-\mu/m}$ has positive transfer and physical edge $\mu>0$ by the Hermite basis. With the signal at a physical separation $t$ the correlation tends to $e^{-\mu t}$. For a bounded mark such as the sign, the correlation tends to $2\arcsin(e^{-\mu t})/\pi$, by the angle of intersection of two half-planes under a circular Gaussian. For a genuinely gapless control take a countable independent product with $\mu_i=1/i$ and read the Gaussian sum with variance weights $2^{-i}$. Finite Hermite products are total, constants are the only invariants, and the sign correlation uses $\sum_i 2^{-i}e^{-t/i}$ in the same formula. Both controls have exact Gaussian marginals and fail the exterior comparison. Neither has the Wilson block scores.
* The factor $N$ under the square root has a scale test. With a shared external standard normal $Y$, independent standard normals $Z_j$ and $W_j=Z_j+\sqrt\rho\,Y$, (5) holds with $D'_j=Z_j$, $B'_j=1$ and error $\rho$. The sum divided by $\sqrt N$ has correlation $\sqrt{N\rho/(1+N\rho)}$ with $Y$, detected by the sign test. Marginal Gaussianity or vanishing linear pair correlations alone do not replace (5).

[Finite controls](outside203.py) compare the direct signed face and vertex sums to the mixed-boundary Laplacian for sides 2 through 5. For a single Haar quaternion at zero action take $v_i=D_i\operatorname{Re}U$. The divergence squared averages $9/4$, while the Jacobian square trace gives $-3/4$ before the commutator. Averaging coordinate axes is exact here since all terms are quadratic. The script also exercises the Stein square and the Gaussian controls.

[Transport checks](transport203.py) also compare the matrices at random pure gauges and fixed seeded perturbations on sides two and three. The derivative test initially chose a link at which the finite Laplacian was insensitive. The nonzero-derivative guard caught this and the test now uses a link with a longitudinal neighbor. The chord factors used by that finite check are diagnostic only.

**Decision.** For these offsets seek a matched signal outside bounded functions of this many action blocks, or demonstrate excess variance on the prescribed tuning. This supplies neither the interacting heat bound nor nontrivial totality or a physical gap. Same-family working derivation only. Main code and open PR searches for Wilson action Stein kernel total variation, Wilson conditional Gaussian action blocks and Wilson curl Hessian pseudoinverse gave no matching derivation. The PR metadata for #10172 concerns recovery of an earlier framework campaign. No priority or number-theoretic claim.
