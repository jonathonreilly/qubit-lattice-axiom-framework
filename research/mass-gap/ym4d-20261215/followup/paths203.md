# PH203. A joint bound for Wilson paths and arbitrary bounded readings

26 December 2026 UTC. Working proof. Use ordinary pure isotropic Wilson SU(2) in four dimensions, probability Haar, action $\beta\sum_p(1-\tfrac12\operatorname{Tr}U_p)$, $\beta\ge1$. Use distinct geometric links, choosing either orientation. The finite conditional estimates hold on ordinary tori with sides at least four or in a Wilson Gibbs specification. The spectral estimates use [GC202](cut202.md) with the two spatial half weights, time links integrated and the actual top divided out. No empirical or framework premise.

## 1. Keeping every path label on the same field

Take $r$ finite paths, lengths $p_i\ge1$, with **no geometric link used twice anywhere**. Vertices and incident plaquettes may be shared. Write $Y_i$ for the ordered product on path $i$, $\mathcal E$ for all links off the union, and $dY$ for product probability Haar on $SU(2)^r$. Any products or repeated uses of the $Y_i$ can be taken after forming this list. Write $\pi_\ell$ for the tensor product of the degree $\ell_i$ symmetric powers of the defining complex two-dimensional representation and put
$$
 d_\ell=\prod_i(\ell_i+1),\qquad
 D(\ell)=\sum_i p_i\min(\ell_i^2/\beta,\ell_i),\qquad \ell_i=0,1,\ldots .
$$
The conditional law has a density $q$ with the following uniform bounds for absolute $c,C>0$:
$$
 \begin{split}
 \|E[\pi_\ell(Y)\mid\mathcal E]\|_{\rm HS}&\le \sqrt{d_\ell}\,e^{-cD(\ell)},\\
 \|q-q_{\le A}\|_\infty&\le e^{-c A/2}[C(1+\beta)^{3/2}]^r,\qquad A\ge0,\\
 \|q-1\|_\infty&\le \exp\big(C\sum_i e^{-c p_i/\beta}\big)-1
                              \quad(\min_i p_i\ge\beta).
 \end{split}                                                        \tag{1}
$$
Here the subscript keeps exactly $D(\ell)\le A$ in the product Peter–Weyl expansion. In the last line the number of paths can be large. In particular every bounded joint reading of polynomially many disjoint macroscopic paths with $p_i\gtrsim m$ at $\beta\asymp\log m$ is conditionally close to its independent Haar mean, uniformly in the exterior. This includes a discontinuous reading chosen separately at every mesh.

**Proof.** Fix a path and suppress its index. With $P_k=U_1\cdots U_k$, $P_0=I$, and a unitary conjugate $Z$ of $\operatorname{diag}(1,-1)$, use
$$
       U_k(t)=P_{k-1}^{-1}\exp(it\tau Z/p)P_{k-1}U_k .
$$
The prefixes on the right are the original ones. The new product up to $k$ is $\exp(itk\tau Z/p)P_k$ by cancellation. Oriented inverses have the same Haar law. For real $t$ this simultaneous substitution on all paths preserves product Haar by triangularity, with independent choices of $Z_i,\tau_i$. Do it in the conditional integral of a matrix element before dividing by the unchanged normalizer. With the analytic extension of the half trace using matrix inverses, this integral is entire in $t$ by compactness on each bounded parameter set. It remains equal to its original value at $t=i$. No phase-quenched normalization is made.

For $0\le\tau_i/p_i\le1$, the change in **real part** of the log weight at $i$ is bounded above by
$$
                     C_0\beta\sum_i\tau_i^2/p_i .                   \tag{2}
$$
Indeed the linear term in each face is imaginary there since the face trace is real on the real parameter axis. In the second derivative on the straight segment each differentiated occurrence gives a factor $\tau_i/p_i$, also for inverses. Every other norm factor is at most $e$. The square of the sum on a face is at most four times the sum of the squares. Count the six faces incident to each link. This works before any averaging over the exterior, even with adjacent paths.

Test a unit row of the form $\otimes_i v_i^{\otimes\ell_i}$ in the bra, choosing $v_i$ the top unit eigenvector of $Z_i$. At $i$ the left factors pay exactly $\exp(-\sum_i\tau_i\ell_i)$ against this row. The undeformed representation is unitary. Taking $\tau_i=c_1 p_i\min(\ell_i/\beta,1)$ with $c_1$ small in (2) bounds the row norm of the conditional matrix by $e^{-cD}$. Average its square over independent uniform unit $v_i$. The average of the row projector is $I/d_\ell$ by irreducibility and trace, giving the first line. In particular the averaging is over axes in a proof of one inequality for the **same** conditional matrix.

The individual term in the density has sup norm at most $d_\ell^2 e^{-cD}$ by the Hilbert–Schmidt trace bound and Fourier inversion. These bounds sum absolutely. Alternatively identify the continuous series by its matrix integrals and the uniform density of matrix polynomials. For one path sum $(l+1)^2\exp[-(c/2)p\min(l^2/\beta,l)]$ by a Gaussian integral through $l\le\beta$ and a geometric tail beyond. This costs at most $C(1+\beta)^{3/2}$ including zero. For $p\ge\beta$ the nonzero terms with the full exponent sum to at most $C e^{-cp/\beta}$ since $\min(l^2/\beta,l)\ge l/\beta$ for $l\ge1$. Multiply, then subtract the common constant term. This proves (1).

## 2. Which thermal signals this covers

Use one row, the energy-difference weight $w_u(M)$ of [GC202 (1)](cut202.md) for $0<e<E$, and $M=F(Y)$, where $F$ is any real Borel function with $|F|\le1$, invariant under the vertex gauge action on endpoints. The period $u$ is selected once by the curvature alone. In a logarithmic running window $c_2\log m\le\beta\le C_2\log m$, $m\to\infty$, take
$$
       r=o(\log m/\log\log m).
$$
The lengths, positions, angular resolution and choice of $F$ are unrestricted subject to §1. With $L\to\infty$, $T\sim C_*\log L$, $\tau/T\to B>1$ and $J$ from [TA200 (4)](thermal200.md), this yields
$$
 \boxed{\quad
   \sqrt{w_u(M)}
       \ \le\ o(1) + \left[m^{-1+o(1)}e^{uE}J/L^3\right]^{1/4}.
 \quad}                                                             \tag{3}
$$
The small errors are uniform under a common bound on $r$ of that order, with $e,E$ fixed. In particular $J\le L^{\delta+o(1)}$, $0\le\delta<3$, suffices for the open exclusion $E<(3-\delta)/C_*$. More generally a margin in $m$ in (3) is available on a specified diagonal. No value of the right side is inferred from the number of tests.

**Proof.** Take $A$ with $r\log(2+\beta)\ll A=o(\beta)$ where the first ratio tends to zero, and $A\to\infty$. Let $M_A$ use the orthogonal Haar truncation of $F$ at $D\le A$, and $D_0=M-M_A$. Here the Haar truncation is performed on **the function**, before testing on the Wilson law. It commutes with endpoint rotations and conjugation of functions. Since each retained projection has sup norm at most $d_\ell^2$ on the unit ball of bounded functions by the matrix formula, $\|M_A\|_\infty\le B_0=\exp(O(r\log(2+\beta)))$, $B_0\ge1$. Indeed all $\ell_i\le\beta$ eventually. Conditional integration of $D_0$ equals integration of $F$ against $q-q_{\le A}$, by self-adjointness. Therefore, with mesh $h=1/m$ and one mesh separation,
$$
 \begin{split}
 e^{-hE} w_u(D_0)
   &\le E_u[D_0(X_0)D_0(X_h)]\\
   &\le (1+B_0)e^{-cA/2}[C(1+\beta)^{3/2}]^r=o(1).                  \tag{4}
 \end{split}
$$
The lower uses the nonnegative matrix-element expansion of the actual thermal return. The second reading is exterior to the first row paths. No one-row mean-square approximation of a discontinuous function is claimed.

For a retained mode extend the oriented link matrices linearly in quaternion coordinates, using quaternion conjugation for reversal. The matrix for a path of degree $l$ is a product of degree-$l$ symmetric powers. A partial derivative of total order $q$ at one unit link costs at most $(l)_q=l(l-1)\cdots(l-q+1)$ in operator norm by differentiating the defining tensor product, and vanishes for $q>l$. The four coordinate matrices have norm one. The square of the weighted derivative norm, including order zero as in [GC202 §3](cut202.md), for one matrix entry costs at most
$$
       \prod_i \exp(4p_i\ell_i^2/\beta)\le e^{4A}.
$$
Indeed sum the four-coordinate multinomial series separately on each link. The sum of absolute scalar coefficients in the finite matrix expansion costs $\exp(O(r\log(2+\beta)))$, even using $d_\ell^3$ per mode. Use the triangle inequality in the derivative norm. Every path used has $p_i\le\beta A$, and all others can be deleted before translating, so the overlap count is at most $\max(1,r\beta A)$. Thus applying GC202 (5) to $M_A/B_0$ and restoring the factor $B_0^4$ on the squared weight costs $\exp(O(A+r\log(2+\beta)))=m^{o(1)}$. The square root of $w_u$ is a seminorm. Combine with (4).

## 3. Matching, failures and decision

* Even without $J$, if the last error in (1) tends to zero, bounded joint readings are useless for a nonconstant separated match. Subtract the product Haar mean and test against any bounded exterior function, including a reflected copy across a positive buffer. The centered reflected norm squared tends to zero. At logarithmic running this excludes even polynomially many such long paths. More generally long paths may be integrated out in the presence of arbitrary other readings supported entirely off them. This does not exclude renormalized unbounded probes or products with a shared long segment that cancels. Indeed duplicating a single path and multiplying it by its inverse gives identity, contradicting independent Haar replacement. Split into distinct links or strands first and charge the resulting number.
* For (3), [BC201 (5)](bridge201.md) still requires actual convergence of bounded thermal correlations to the fixed-time Gram functions of a total family. Under that match, positive energy below the threshold is absent there. Zero energy needs a separate test. With simplicity as well, spectral calculus contracts the whole centered space by $e^{-(3-\delta)v/C_*}$ over every increment $v>0$ after every wait, taken after the limit. Neither totality, a nonzero signal nor simplicity is supplied. No relative control is inferred on a vanishing raw overlap at finite mesh.
* Independent massive bits of energy $\mu>0$ have $J\le L^3 e^{-\mu T}$ at one per physical cell. A static bit leaves $J$ unchanged. On the power-running Wilson control under [TA200 §4](thermal200.md)'s chart and pressure hypotheses, $J/L^3\asymp T^{-3}$, so the strict volume saving fails. That control is outside the logarithmic hypothesis of (3). The form of (1) remains valid there and need not erase physical paths with $p_i/\beta\to0$. Even an independent slow spectator can coexist with the entire conditional estimate (1).
* [Finite probes](paths203.py) test prefixes, orientation, real-part cost, the shift sign and overlap failure. Compare B. Simon and L. G. Yaffe, [pp. 145–147, (3)–(4), (10)–(13)](https://citeseerx.ist.psu.edu/document?doi=0e299f8ac9bfde25f669ee60233a97bb0e5f1bf6&repid=rep1&type=pdf): the rectangular character argument uses the nontrivial gauge sector and a limit-order assumption. W. Detmold, G. Kanwar, H. Lamm, M. L. Wagman and N. C. Warrington, [§§II, IV A](https://lss.fnal.gov/archive/2021/pub/fermilab-pub-21-014-t.pdf), deform a matrix component for variance reduction, with a two-dimensional open-box example. The conditional product estimate here uses neither an interchange of limits nor that example as a premise.

**Decision.** Retire unrenormalized long disjoint paths as candidates for a separated signal at logarithmic running. For the remaining graph readings (3) removes the derivative hypothesis. Prioritize the one-sided heat upper itself and test a growing shared network or a different matched field. Same-family working arguments only.
