# A positive term at every Wilson swap prefix

21 December 2026 UTC. Working calculation on [TW132](tensor132.md), [CR132 §4](critic132.md) and [SP132](single132.md). The estimate needing a positive physical rate remains open. No numerical input, continuum construction or independent check is assumed.

## 1. A comparison at each finite side

Use ordinary isotropic pure Wilson SU(2) with probability Haar, action $\beta(1-\operatorname{ReTr}U_p/2)$ per face, $\beta>0$, even spatial side $s\ge8$ and $V=s^3$. Extend the physical symmetric transfer by zero off the invariant subspace of the spatial link tensor product. Retain the time integrations and both spatial half weights. With $P=T/\|T\|$, even $n\ge4$, write
$$
 G_n=\log\operatorname{Tr}P^n,\quad
 \rho_n=e^{-G_n}P^n,\quad
 \Psi_n(x,y)=e^{-G_n/2}P^{n/2}(x,y).
$$
The last expression uses the integral kernel and is a unit vector. Its first marginal on the $3V$ spatial link registers is $\rho_n$. Let $R$ denote the entire second row of registers. All entropies below are von Neumann entropies with natural logs. In particular $S_n=S(\rho_n)$.

For any order of the spatial links let $A$ precede link $e$ and $B$ follow it. Write a bar for uniform position, optionally followed by any averaging over independently chosen orders. Define
$$
 v_n(A,e)=S(eA)-S(A)+S(eB)-S(B)=I(e:R\mid A)_{\Psi_n}.
$$
The last identity follows by purity of $AeBR$. Strong subadditivity gives $v_n\ge0$ separately at **every** mask. The two entropy differences each telescope to $S_n$ in the appropriate order. Consequently
$$
 G_n\ \le\ 2G_n-G_{2n}\ \le\ \tfrac{3V}2\,\overline{v_n}
       = S_n\ \le\ \tfrac n2 G_{n-2}-(\tfrac n2-1)G_n.                 \tag{1}
$$
Indeed $2G_n-G_{2n}=-\log\operatorname{Tr}\rho_n^2$ and Jensen with weights the eigenvalues of $\rho_n$ gives the middle inequality. The final bound follows by nonnegativity of the classical divergence of the spectral probabilities at $n$ from those at $n-2$, using the same $P$. Equivalently $S_n=G_n-nG'_n$ and $G$ is convex. The Hilbert-Schmidt property suffices for the spectral sums. The left inequality uses $0\le P\le1$.

The signed spatial average in CR132 §4 times $3V$ is the second expression in (1). Equation (1) controls that **average**. It makes no comparison of an individual signed price with $v_n$ at that mask. At period $n+2$ the right side is at most $(1+n/2)G_n$. Thus passing to the positive terms costs two lattice steps and a polynomial prefactor in the converse. The corresponding estimate at the original period would involve $G_{n-2}$.

## 2. Control of the link Hilbert spaces

At fixed other variables, the amplitude as a function of $u=x_e$ on the unit three-sphere has form
$$
 f(u)=\int \exp(b\cdot u)\,d\nu(b),\qquad \nu\ge0,\qquad |b|\le3\beta .
$$
At this endpoint one temporal face and four spatial half faces involve the link. Each half trace is linear in the quaternion with coefficient of norm one before multiplication by its coupling. The remaining integrations and the normalization supply positive weights in $\nu$. The same argument holds on the reference row. With $\Delta$ the sphere Laplacian of nonpositive spectrum, $\Delta\log f\ge-9\beta$ by the covariance term in differentiation and $\Delta u_i=-3u_i$. Integrating by parts against $f^2$ gives
$$
 \int|\nabla_e\Psi_n|^2\le 9\beta/2,\qquad
 S(e)\le C+\tfrac32\log(1+\beta),\qquad
 0\le v_n(A,e)\le 2S(e).                                               \tag{2}
$$
For the entropy use the Gibbs upper with Hamiltonian $-\Delta$ at inverse temperature $(1+\beta)^{-1}$. Eigenvalues $j(j+2)$ have multiplicities $(j+1)^2$, giving partition at most $C(1+\beta)^{3/2}$. The last inequality uses subadditivity for both terms.

Here are details allowing ordinary finite-dimensional strong subadditivity in (1). Every finite set of links has finite mean sum of these Hamiltonians and finite entropy by (2) and subadditivity, or by the product Gibbs upper. Project **both** rows onto degrees $\le K$ on every link and normalize. This converges in vector norm at fixed $s,n,\beta$. Mean energies are bounded uniformly as $K\to\infty$ because the projections commute with the Hamiltonians and the normalizer tends to one. Entropies of all the reduced states used in (1) converge as well. Indeed for any such sum $H$ with expectation bounded by $C_*$, pinch into energies $\le M$ and $>M$. The latter has probability $p\le C_*/M$. Pinching increases entropy by at most the binary entropy $h(p)$ by recording the projection outcome coherently and using subadditivity. The tail contributes at most $r C_*+p\log\operatorname{Tr} e^{-rH}$ in addition to the binary mixing term, by the Gibbs upper on the normalized tail, at arbitrary fixed $r>0$. The low block is finite dimensional and continuous after weighting by its trace. Take $K\to\infty$, then $M\to\infty$, then $r\downarrow0$. This proves convergence and justifies the finite-dimensional inequalities and chain rules on the actual masks. No uniform bound on the entropy of a whole row as the spatial side grows is needed.

## 3. Only the tested edge needs a finite register

Use a harmonic basis $|j,a\rangle$, $1\le a\le(j+1)^2$. Split the current link isometrically into $L,C'$ by
$$
 |j,a\rangle\longmapsto
 \begin{cases}
 |j,a\rangle_L |0\rangle_{C'} & j\le J,\\
 |\perp\rangle_L |j,a\rangle_{C'} & j>J .
 \end{cases}
$$
Every other link, including all of $A$ and $R$, keeps its full Hilbert space. With $D_J=1+\sum_{j=0}^J(j+1)^2$, embed $L$ in $q=\lceil\log_2 D_J\rceil$ qubits $L_i$. Define
$$
 h_i(A,e)=I(L_i:R\mid A L_1\cdots L_{i-1}),\qquad
 b_{n,J,s}=\tfrac32 q\,\overline{h_i(A,e)} ,
$$
where the average now also chooses $i$ uniformly. Each $h_i$ lies in $[0,2\log 2]$. Conditional mutual information gives
$$
 0\le v_n(A,e)-\sum_{i=1}^q h_i(A,e)
     = I(C':R\mid AL)\le 2S(C').                                     \tag{3}
$$
For the limiting argument of §2 use the inherited energy on the high degrees of $C'$ and zero on its flag, and zero energy on the finite qubits. Conditional entropy bounds follow from subadditivity and the entropy triangle inequality. The isometry is used afresh at each edge. Keeping only the low registers of earlier links would change the conditioning state.

Let $p_j$ be the degree probabilities of this edge. Replacing the exponential by its Taylor polynomial through degree $k-1$ leaves a sup norm remainder at most $\nu(\mathbb R^4)e^{3\beta}(3e\beta/k)^k$. The polynomial has no components in degrees $\ge k$ and $\|f\|_2\ge\int f\ge\nu(\mathbb R^4)$ by Jensen. Integrating the squared bound over the other variables gives
$$
 \sum_{j\ge k}p_j\le e^{6\beta}(3e\beta/k)^{2k}.
$$
Dephase the tail and flag in the displayed basis to upper bound $S(C')$. With $p=\sum_{j>J}p_j$, this gives
$$
 S(C')\le -(1-p)\log(1-p)+\sum_{j>J}p_j\log((j+1)^2/p_j)
       \le C_1 e^{-cJ\log(J/(1+\beta))}=:\epsilon_J                 \tag{4}
$$
for $J\ge C_0(1+\beta)$, with absolute constants. Indeed the first term is at most $p$, and the remaining terms are bounded by $C(j+1)\sqrt{p_j}$ using $\sqrt u\log(1/u)\le 2/e$ for $0<u\le1$. For sufficiently large $C_0$, the Taylor bound makes their majorant geometrically summable with the displayed exponent. All these errors are uniform in side, period and mask. Combining (1) and (3) gives
$$
 S_n/V-3\epsilon_J\le b_{n,J,s}\le S_n/V.                             \tag{5}
$$

## 4. One late period and the cost of the comparison

Take the spatial limit first at fixed $m,\beta,n,J$, with $n\ge6$ even. Write $a(n)=\lim_s G_n/V$ and $b^\pm(n,J)$ for the upper and lower limits of $b_{n,J,s}$. No existence of the entropy density limit is needed. For even $n\ge6$ at $k=n,n+2$,
$$
 a(k)\le 2a(k)-a(2k)\le b^-(k,J)+3\epsilon_J,\qquad
 b^+(k,J)\le \tfrac k2 a(k-2)-(\tfrac k2-1)a(k).                     \tag{6}
$$
In particular $b^+(n+2,J)\le(1+n/2)a(n)$. On the input sequence of SP132 take one even $n$ per inverse spacing $m$, $\beta=\beta_m\ge1$, $t=n/m\to\infty$, $(1+\beta)m^8\log^4(2+t)=o(t)$. For any fixed $d>0$ the same
$$
 J=\left\lceil K_d\,t/\log(1+t/(1+\beta))\right\rceil
$$
with $cK_d>d+1$ works at both periods with $\epsilon_J\le e^{-d(t+2/m)}$ eventually, choosing $cK_d>d+1$ with $c$ from (4). Indeed $J/(1+\beta)\to\infty$ and $J\log(J/(1+\beta))\sim K_dt$. Thus $D_J=O(J^3)$, $q=O(\log(2+t))$ and $\log n=o(t)$.

For $0<g<d$ an upper $b^-(n,J)\le e^{-gt+o(t)}$ suffices for $a(n)\le e^{-gt+o(t)}$. Conversely this last upper gives $b^+(n+2,J)\le e^{-g(t+2/m)+o(t)}$. Existence of one eligible sequence for the positive test is therefore equivalent to existence for the signed test, allowing the two-step displacement. No estimate of $b^+(n,J)$ from $a(n)$ at exactly the original period was used. At fixed side every order gives the same full sum before truncation and satisfies (5) after it.

This is a quantum entropy criterion. Even a single qubit term uses the full prefix and the reference. If exact values of chosen terms were available, the random-position report $3q h_i/2$ is in $[0,3q\log 2]$. Independent choices give variance at most $3q\log 2$ times the mean per draw. Chebyshev therefore distinguishes mean $\le z$ from $\ge 2z$ at failure probability $\eta$ with $O(q/(\eta z))$ such calls using the threshold $3z/2$. This counts exact entropy calls only. It gives no efficient implementation, sample accuracy for an infinite mask or extrapolation from a finite side.

The conclusion under the additional translation-ergodic phase, reflection, exterior, information and common fixed-window refinement hypotheses of SP132 is its centered edge $\ge g$ on the bounded-raw-second-norm buffered local completion. In particular its (5) excludes limiting spectral weight below $g$ for each generator and then on the closed span, without dividing by a possibly tiny return. This leaves the rate itself, identification with a nontrivial total interacting theory and uniqueness on that target unresolved.

## 5. Controls and a doubling obstruction

An independent two-level mode per site of physical energy $g$ has $a(n)=\log(1+e^{-gt})$ and entropy density $a(n)+gt/(1+e^{gt})$. Both exponents are $g$. An extra single arbitrary two-level mode, including a zero-energy one, changes both total quantities by at most $\log2$. Density alone cannot exclude it. A massless distribution of independent binary modes with density $3r^2\,dr$ in physical energies $r\in[0,1]$ has both densities of order $t^{-3}$ by rescaling.

There is a sharper caution about the proposed small power in [DB130 (6)](doubling130.md). Compare the Gaussian estimates in [DS52 §5](discrimination52.md) at a different aspect ratio. The nearest-neighbor four-dimensional isotropic free scalar with action $\sum_{x,\mu}(\phi_{x+\mu}-\phi_x)^2/2+(\cosh M-1)\sum_x\phi_x^2$ has gap $M>0$. A spatial Fourier transform gives oscillators of energy
$$
 E(k)=\operatorname{arcosh}\left(\cosh M+\sum_{j=1}^3(1-\cos k_j)\right).
$$
Indeed the one-variable step kernel is proportional to $\exp[-\cosh E\,(u^2+v^2)/2+uv]$. Its Perron function is proportional to $\exp[-\sinh E\,u^2/2]$. The Perron transform is Gaussian regression with mean $e^{-E}u$ and variance $e^{-E}$, giving eigenvalues $e^{-lE}$ by orthogonal polynomials for the stationary Gaussian. Taking volume first yields
$$
 a(n)=\int_{[-\pi,\pi]^3}-\log(1-e^{-nE(k)})\,\frac{d^3 k}{(2\pi)^3}
 \sim \left(\frac{\sinh M}{2\pi n}\right)^{3/2} e^{-Mn}.
$$
For fixed $M>0$ the logarithm is asymptotic to its first term uniformly. Expand $E=M+|k|^2/(2\sinh M)+O(|k|^4)$ at the unique minimum and use Gaussian domination after rescaling by $\sqrt n$. Thus $a(2n)/a(n)^2\sim(\pi n/\sinh M)^{3/2}$. Even this gapped transfer fails every fixed $K n^p$ doubling upper with $p<3/2$. Replacing $a(n)$ by $(2a(n)-a(2n))/3$ multiplies the asymptotic quotient by $3/2$. With $M=0$ and the zero oscillator removed, $E(k)\sim|k|$ and the same rescaling by $n$ instead gives $a(n)\asymp n^{-3}$, hence a doubling quotient of order $n^3$. These comparisons challenge a general doubling argument. They do not disprove an inequality specifically for Wilson SU(2).

[Finite checks](entropy133.py) test the nonnegative terms, isometry, energy and tail calculations and the controls. They do not supply the missing Wilson upper.
