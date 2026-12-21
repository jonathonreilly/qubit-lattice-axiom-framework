# A finite positive transfer for the full pinned Wilson forecast

21 December 2026 UTC. Working proof for four-dimensional pure isotropic Wilson SU(2). One integration writer and same-family review, with independent verification open. This gives an error bound for removing continuous integration, including the whole list of true posteriors. The resulting finite inequality is still open. Concurrent [FA139 §§2–5](finite139.md), 6158d31ab, already gets this harmonic order and complete-row spectral tests, including an additional projective reduction. The issue here is the **nonlinear clipped forecast at every prefix**, (3)–(5). Merely evaluating its reciprocal conditional densities at the spectral cubature nodes would not integrate it. We keep all SU(2) coordinates and also treat the ordinary one-flip law.

## 1. Replace every face, keeping the gauge integrals

Take a periodic spatial rectangle with sides at least four, volume $V$, probability Haar and $\beta>0$. Use [NP137 §1](project137.md). The unnormalized transfer $T$ includes the vertex projection by integrating time links, $3V$ temporal faces and $3V$ spatial half faces at each end. The ordinary and flat-neutral transfers have the same simple top by positivity and symmetry. Denote either transfer by $T_E$, with $E=I$ or $P_0$ (average over the eight flat signs), and put $R_E=T_E/\|T_E\|$. For even $M\ge4$ set $Z_E=\operatorname{Tr} R_E^M$. In particular $Z_{P_0}=1+\theta(M)$.

Use $W_a(t)=e^{-a(1-t)}$, $t=\operatorname{ReTr}U_p/2$, $a=\beta$ or $\beta/2$ as appropriate. Expand in normalized SU(2) characters $\chi_j/(j+1)$, $j$ twice spin. For integer $L\ge0$ put
$$
 d=5L,\quad \delta=4\exp\{-\min((L+1)^2/(16\beta),(L+1)/4)\},
 \quad W'_a=(W_a)_{\le L}+2\delta .
$$
Replace all $9V$ factors by these same rules, including at every intermediate row. Primes use their **own** true top. With
$$
 K=\left(\int W_\beta\,dg\right)^{-1},\quad
 \rho=(1+3K\delta)^{3V}(1+3\sqrt{K}\delta)^{6V}-1,\quad
 b_E=\begin{cases}1&E=I,\\8&E=P_0,\end{cases}
 \qquad \eta_E=b_E^{1/M}\rho ,
$$
we obtain
$$
 (1+\rho)^{-M}\le Z'_E/Z_E\le(1+\eta_E)^M,\qquad
 \|(R'_E)^t-R_E^t\|\le 2t\rho\quad(t\in\mathbb N).                  \tag{1}
$$

The normalized character coefficients are nonnegative with sum one by the Poisson series in $t=\chi_1/2$ and tensor decomposition. At $\cosh u$ the normalized character is the mean of $e^{(j-2k)u}$ for $0\le k\le j$. This substitution is justified by nonnegative summands after decomposing each tensor power. At least one quarter of the weights have $j-2k\ge j/2$. Thus the omitted mass is at most $4\exp[a(\cosh u-1)-(L+1)u/2]$. Take $u=\min(1,(L+1)/(4\beta))$, using $\cosh u-1\le u^2$. On the real group
$$
                    \delta\le W'_a-W_a\le3\delta.                   \tag{2}
$$
The temporal convolution is positive semidefinite by its coefficients. It commutes with the true gauge and flat projections. The spatial factors are invariant and enter on both sides. Hence $T'_E$ is positive semidefinite with strictly positive kernel. It dominates $T_E$ **pointwise**, which alone would give no quadratic form order on signed vectors.

## 2. Pay for the errors before taking any conditional law

On an ordinary periodic four-torus, deleting a set $S$ of whole plaquettes increases the raw partition by at most $K^{|S|}$. Here is an explicit price, avoiding an unspecified volume constant. Apply the mixed fold of [S19.1](sharpen19.md) or [LS139 §2](localsigns139.md), allowing zero coupling. In an axis of length $l$, write $D_i$ for the full tangential multiplier in layer $i$ and $C_i$ for the outgoing positive crossing including gauge averaging. Split each $D_i^{1/2} C_i D_{i+1}^{1/2}$ at $C_i^{1/2}$. Schatten Hölder on the $2l$ factors bounds the partition by the geometric mean of the $2l$ partitions repeating $C_i$ with either $D_i$ or $D_{i+1}$ in every layer. These kernels have finite trace powers by the absolutely summable positive coefficients. This choice preserves the **mean** deletion count per orientation. Iterate in all axes, retaining earlier translation symmetries.

In each terminal torus restore one whole deleted orientation at a time. Take an incident axis as time. A link convolution with $W_\beta$ dominates $K^{-1}$ times the constant averaging kernel in form order, by the trivial coefficient and positivity of the remainder. Tensor over the restored crossing links, project, sandwich by the common tangential half weights, then use ordered eigenvalues and trace powers. Restoration therefore loses at most a factor $K$ per restored face. Average logs. Also $K\le(3\pi^3/8)e^{1/2}(1+\beta)^{3/2}$ by integrating the Haar ball of radius $(1+\beta)^{-1/2}$ about the identity. The orientation forest [M19.1](map19.md) gives a different, asymptotically sharper power in some regimes.

Let $D=T'-T$ on the full ordinary slice. For any even $p\ge4$ expand the $p$-step cyclic integral of $D$ using (2). Each step selects a **nonempty** subset of slots for residuals, all nonnegative. Bound them by $3\delta$ apiece. With $a$ temporal slots and $b$ spatial half slots selected, charge $K^{a+b/2}$. Indeed the remaining integrand is the geometric mean of two deletion integrands. Both delete all selected temporal and doubly selected spatial faces. Just one deletes the singly selected spatial faces as well. Apply Cauchy–Schwarz and the full deletion price. Summation gives
$$
 \|D\|_p^p=\operatorname{Tr}D^p\le \rho^p\operatorname{Tr}T^p .
$$
No positivity of $D$ as an operator was used. Restriction to $P_0$ decreases the left side. On the right $\operatorname{Tr}T^p\le8\operatorname{Tr}P_0T^p$, by keeping the identity in the average of nonnegative twisted traces. Thus $\|T'_E-T_E\|_M\le\eta_E\|T_E\|_M$ and the operator version has constant $\rho$ by $p\to\infty$. Pointwise domination also orders both raw trace powers and the two tops (test the old positive top vector). The norm triangle inequality and normalization give (1), telescoping contractions for $t$ steps.

## 3. A uniform comparison for a long list of posteriors

Reveal $X$, then the raw links of $Y$ in any fixed order. At step $i$ use $f_i$ given $X,Y_{<i}$ and $h_i$ given $Y_{<i}$, always computed in the current joint law $p$. Set
$$
 v_i=\int (f_i-h_i)^2/[2(f_i+h_i)],\quad
 S_p=1\wedge\sum_{i\in J}v_i,\qquad C_p=E_p S_p.
$$
The list can be any fixed sublist, and common predictable integration regions are allowed. For another joint law $q$ on the same spaces, use the same choices at the same histories. With $H(p,q)=\|\sqrt p-\sqrt q\|_2$,
$$
                         |\sqrt{C_p}-\sqrt{C_q}|\le 3H(p,q).        \tag{3}
$$
Indeed the function $(a,b)\mapsto(a^2-b^2)/\sqrt{2(a^2+b^2)}$ extended by zero has gradient norm at most $\sqrt2$ away from zero, by polar coordinates. The square root of the clipped score is the direct sum norm of these functions of the two density roots, capped at one. Integrate its squared change against the common submeasure $\min(p,q)$. Each prefix of this submeasure is dominated by the geometric mean of the two prefix densities. The identity
$$
 \sum_i\int\sqrt{p_{<i}q_{<i}}\, H^2(f_i,f'_i)
               =H^2(p,q)-H^2(p_X,q_X)
$$
telescopes the successive affinities, including $X$ in each prefix. For the $h_i$ use the $Y$ marginal, whose distance is at most $H(p,q)$. Thus the common-part squared change is at most $4H^2$. In the norm difference between $\sqrt{pS_p}$ and $\sqrt{qS_q}$ assign the score change to $\min(\sqrt p,\sqrt q)$ and the remaining root change to the score of the larger-density side, bounded by one. The triangle inequality proves (3). It needs no lower bound on the probability of a retained history.

Take $p=Q$ the normalized pointwise square of $T^{M/2}$, $A$ its randomization by **one** hidden relative flip on $X$, or $P$ the normalized pointwise square of $T_{P_0}^{M/2}$, with separately averaged arcs. Set $E=I,I,P_0$ respectively. The corresponding primed laws use the primed transfer throughout. Telescoping the raw half powers with Schatten Hölder ($M/2$ factors in class $M$) gives
$$
 \|(T'_E)^{M/2}-T_E^{M/2}\|_2\le
 ((1+\eta_E)^{M/2}-1)\|T_E^{M/2}\|_2 .
$$
For nonzero vectors the squared norm of the difference equals the squared difference of lengths plus their product times the squared distance of the unit vectors. The primed length is at least the original one. Hence
$$
 H(p,p')\le (1+\eta_E)^{M/2}-1.                                    \tag{4}
$$
This uses nonnegative amplitudes for $Q,P$ and contraction on forgetting the common flip for $A$. It prices all changed posteriors, without pretending the error is uniformly small at each fixed pin.

## 4. A fully discrete score

The primed open arc has degree at most $d=5L$ in each endpoint link (four tangential halves and one crossing). Internal spatial links have degree at most $10L$ and temporal links at most $6L$. Exact Haar moments or [AL26S](alpoge26-spectrum.md) positive cubature at sufficient degree implement the continuous integrations. In particular rank is at most $(\sum_{j=0}^{d}(j+1)^2)^{3V}$. The entrywise square and the operator square play different roles.

Use Hopf coordinates $(\cos\theta\, e^{i\phi},\sin\theta\,e^{i\psi})$, $\theta\in[0,\pi/2]$, phases in $[0,2\pi)$. Split each interval into bins of width at most $h$. Integrate the primed **pair density** over every product cell to get a finite table $q$. Use full three-coordinate symbols at each gate. Equivalently lift each cell to its conditional Haar law. The lifted forecasts are constant within each current bin, so their triangular scores equal the discrete scores exactly. Moments are finite trigonometric integrals with weight proportional to $\sin(2\theta)$. There is no quadrature of a reciprocal conditional density.

For a normalized nonnegative amplitude $a$ on a cell partition, the squared root distance from $a^2$ to its cell average is at most twice the integrated within-cell variance of $a$, since $E a\le\sqrt{E a^2}$ on each cell. In any one interval with weight $w$ constant or proportional to $\sin(2\theta)$, the variance is at most $h^2 E|a'|^2$. Indeed integrate $|a(x)-a(y)|^2\le h\int_x^y|a'(t)|^2dt$ for $x<y$, using $w(x)w(y)\le w(t)(w(x)+w(y))$ and divide the double integral by the squared interval mass. Tensorize by conditional variance. The inverse sphere metric dominates the Euclidean coordinate one. The degree bound gives integrated gradient square at most $d(d+2)$ per link by the sphere Laplacian. Use all $6V$ links, binning the separate flipped components before forgetting the label for $A$. Consequently
$$
 \boxed{\quad |\sqrt{C_p}-\sqrt{C_q}|
 \le 3\left[(1+\eta_E)^{M/2}-1+h\sqrt{12V d(d+2)}\right].\quad}     \tag{5}
$$

At fixed physical sizes, $M\asymp m$, $V\asymp m^3$, $\beta$ polynomially bounded as in [AP138 §1](application138.md), any inverse power accuracy for the relative trace, fixed-physical-time operator and forecast errors in (1), (4), (5) is available with $L=O(\sqrt{\beta\log m}+\log m)$ and inverse polynomial mesh. This improves the per-face Taylor degree of AL26S when $\beta/\log m\to\infty$. [H19](heat19.md) already controlled total degree and [ST134 §3](stopped134.md) single-link degree. Here **all** local factors and all conditional histories change together. Table size is still exponential in spatial volume. Exact moment formulas do not certify floating-point evaluation, the value of the crossing or any smallness for this table.

## 5. What the calculation has to show

* On the sign-hidden suffix of [FP136 (2)](prefix136.md), take the full triangular score. The original projected-cap error adds $O(|Y|e^{-\ell/2})$ to the **mean** on the original law by [LC135 (4)](local135.md). Bound the square of the discrete root plus the error in (5), then add that mean error. A fixed strict margin below $1/3000$ suffices. Reverse the comparison to test a strict violation. Keep the FP136 size and prefix hypotheses wherever its implication is used.
* Independently one can bound $(1+\rho)^M Z'_{P_0}\le5/4$ directly at the first finite crossing on all four [G4](four138.md) shapes, $8\mid M$, $8\le M\le n/32$, $n$ even. Avoid the actual short-time exclusion in [RT139 §5](rate139.md). A larger fixed time requires enlarging the boxes too. The primed spatial factors need not recombine to the primed temporal factor. Apply G4 to the **original** transfer after (1).
* For any prior wait $w$ test (1) on $R_E^w f/\|R_E^w f\|$ whenever defined. The bound is independent of $w$. Never replace an unbounded prior wait by the primed wait or assume its Perron vector unchanged. Multiplicities and tiny overlaps are retained by first transferring the full heat. No uniform sign, matching with a nontrivial interacting total theory or physical gap follows yet.

[Finite checks](polynomial139.js) exercise the character normalization, history weights and conditional score. They do not test a physical size sequence. Same-family review prompted the explicit constant-convolution deletion proof, the common-submeasure argument and the separate treatment of the hidden flip.

Running the standalone JavaScript in V8 gave 465 negative unshifted samples, maximum sampled root ratio 0.806278, second pinned parity score 0.315963 and thermal rare diagonal 0.49949975. The parity control has zero one-bit dependence before retaining the other bit. The rare diagonal reproduces [CR59](critic59.md)'s warning against using stationary product weights.
