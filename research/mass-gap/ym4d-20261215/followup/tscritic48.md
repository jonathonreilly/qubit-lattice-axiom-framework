# TC48. Gaussian noise and the last interval of the odd-seam drift

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, tensorcritic48. Same-family exploration of [TS48](tensor48.md), frozen SHA-256 `beb71aa1f7e98a8589d705ba55449748262d60aa88b1eb02dd54fb40254d4450`, on [this input](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/1442c56c61e969bf48dd42a8d426f6962e0afde6). Keep TS48's probability Haar, isotropic pure four-dimensional Wilson SU(2), stationary time first, even spatial side $n\ge4$, $N=3n^3$, $\beta\ge2$, $j=2s+1\ge3$, all its priors and notation. No empirical premise or independent verification.

## 1. Removing a terminal interval uniformly on a whole subspace

Set $T=\beta-\log(\beta N)/(32N)$, $\epsilon=(\beta N)^{-1/4}/4$ and $\Delta=h_{j-1}-h_j$. For both information costs $A=B,\widehat B$ and the stationary vector variance $A_v$ of TS48 §3,
$$
 A(T)-A(\beta)\le\epsilon(e^\Delta-1),\qquad
 A_v(T)-A_v(\beta)\le\epsilon A_v(\beta).                         \tag{1}
$$
In fact $A(T)\le4\Delta$ on **all** periods. Replacing $\log(\beta N)$ in the definition of $T$ by its square root gives $A(T)\le(2+o(1))\Delta$ uniformly. The second bound holds for every real $v\in L^2(\pi)$ and hence in quadratic form order on any finite test space. This interval is short but its length times $N$ tends to infinity. The crude pointwise order $N$ estimate alone would cost a divergent log price.

To prove this, write $w=O_\beta$, $g_v(w)=E_q[v(X)\mid w]$, $F=(v(X)+v(X'))/2$, $U=v(X)-v(X')$. The conditional iid identity gives
$$
 \nabla g_v=E_q[U(X-X')\mid w]/2,\qquad
 A_v(\beta)=E_q U^2/4,\qquad D_v(\beta)=E_q|\nabla g_v|^2.
$$
Conditional on the pair, integrate $\nabla(g_v-F)$ against the Gaussian of covariance $\beta I$ with mean $\beta S$. Thus for $G=(w-\beta S)/\sqrt\beta$,
$$
 D_v(\beta)=\frac{E_q[U(X-X')\cdot G\,(g_v-F)]}{2\sqrt\beta}
 \le 2\sqrt{N/\beta}\,A_v(\beta).                                   \tag{2}
$$
Indeed $E[U^2((X-X')\cdot G)^2]=E[U^2|X-X'|^2]\le 4N E U^2$. The subtraction used the latent pair, fixed during this integration. This is the Gaussian version of the center divergence test in [XC46 §1](excritic46.md). Use bounded truncations first and then $L^2$ convergence.

At the endpoint the mean shift of $S$ for the reference $q$ is $2\nabla\log g_{f_y}$. Its actual $(w,y)$ density contains $g_{f_y}^2/H_j$. Centering the shift conditionally on $w$ can only decrease its squared norm, so
$$
 D_B(\beta)\le D_{\widehat B}(\beta)
 =\frac{2}{H_j}\int D_{f_y}(\beta)d\pi(y)
 \le 2\sqrt{N/\beta}\,(e^\Delta-1).
$$
Here $\int A_{f_y}(\beta)d\pi=(H_{j-1}-H_j)/2$ by $R^s P R^s=R^j$.

For each conditioned prior $p=Q_{V\mid y}$ and reference $\mu$ of TS48 write $b,c$ for their posterior means of $S$, $C_p,C_\mu$ for their posterior covariances. Under $p$, with innovation $dI=dO_t-b\,dt$, the likelihood formula gives
$$
 d(b-c)=(C_p-C_\mu)dI-C_\mu(b-c)dt.
$$
Indeed each posterior expectation has diffusion given by covariance with $S$, with its own mean subtracted in the innovation. Hence $D'\ge-8ND$ by Itô and $\|C_\mu\|\le4N$. For the vector cost the same inequality follows by applying this to $dp=(1+\delta(F-EF))dq$, dividing by $\delta^2/2$ and passing to zero in the integrated inequality, then truncating. Integrating $D(t)\le e^{8N(\beta-t)}D(\beta)$ from $T$ to $\beta$ proves (1). For the uniform version put $l=\log(\beta N)$ and $T_u=\beta-u/(32N)$ with $0<u\le l$. If $\Delta\le l/8$, use $e^\Delta-1\le\Delta e^\Delta$ in (1), costing at most $e^{-l/8}\Delta/4$. Otherwise $D\le8N$ by bounded posterior means, so $A(T_u)-A(\beta)\le u/4\le(2u/l)\Delta$. With $\eta=\max(e^{-l/8}/4,2u/l)$ the bound in TS48 (1) gives $A(T_u)\le(2+\eta)\Delta$. The actual heat implication with $K_u=\log(A(0)/A(T_u))$ is
$$
 h_j\le A(0)-A(T_u)+\eta\Delta
     \le ((2+\eta)e^{K_u}-2)\Delta .
$$
In particular $u=\sqrt l$ still permits the TS48 sufficient test with the terminal interval removed and an $o(1)$ change to its coefficient. No upper on the interior price $K_u$ follows.

## 2. A test on the radial noise at each precision

For entropy, draw $y$ with its $Q$ marginal, $V$ independently with law $\mu$ and $G$ standard normal in $d=4N$ independent of both. Write $w=tS+\sqrt t G$, $f=dQ_{V\mid y}/d\mu$, $g=E_\mu[f\mid w]$ with $y$ fixed, and $J=f\log(f/g)-f+g$. For the vector cost draw $V\sim q$ and use $J=(F-E_q[F\mid w])^2$. For all three costs, $EJ=A(t)$ and
$$
 2tD(t)=E[J(|G|^2-d)],\qquad
 \frac{tD(t)}{A(t)}\le\sqrt{dH}+H,                                  \tag{3}
$$
where $H$ is the divergence of the law of $|G|^2$ tilted by $J/A(t)$ from $\chi_d^2$, for $A(t)>0$. Twice integrating by parts conditional on the input gives the first right hand side as $tE\Delta_w J$. For entropy the Laplacian is $(1-f/g)\Delta_wg+f|\nabla\log g|^2$. The first term has zero conditional mean and the gradient in the second is $b-c$. For variance the Laplacian of the predictor again cancels, leaving twice the squared gradient. All formulas at fixed cutoff follow by compactness and positivity, or by truncation for vectors. For $0<u<1/2$, the centered chi-square log moment is at most $du^2/(1-2u)$ by its power series. The entropy inequality and $u=\sqrt H/(\sqrt d+2\sqrt H)$ give the last bound by limits.

One can retain the whole standard noise covariance under the loss tilt. Its second moment matrix is $I+2t\mathcal D/A$ with $\mathcal D$ the matrix of posterior mean differences averaged as in $D$ (or the predictor gradient outer product for variance). This follows by the same two derivatives in any direction. In particular $\mathcal D$ has trace $D$. The divergence of the tilted noise law from standard normal is at least $\tfrac12\operatorname{Tr}[2t\mathcal D/A-\log(I+2t\mathcal D/A)]$ by comparison with the centered Gaussian of this second moment. The radial test retains only the trace. Neither condition can assume typical noise after reweighting by the prediction loss.

## 3. Challenges and scope

No failure found in TS48 (1)–(4) on the indicated inputs. At $\beta$ integrating the unused independent endpoint leaves $\int f_y^2d\pi d\pi=H_{j-1}$ in Jensen. Reusing a draw breaks this identity. The initial price for $B$ requires the actual tilted pair marginal $Q_V$, including projection. Deleting the neutral projection works in the single-orientation traces because the altered crossing is positive and $T^{j-1}$ commutes with the projection. The factor eight in the denominator follows from the nonnegative twisted traces. The small-field polynomial bound uses four observed coordinates, with the signed difference taken before the remainder. The log-volume choice keeps the factorial error times $\beta N$ small. This gives no constant-radius bound. The determinant step takes every combination before integration. For the slow-vector application the bounded heat and matched local hypotheses of [LW47](long47.md) and [VS47](visible47.md) are essential. Even a uniform loss of the terminal interval in (1) leaves the ordinary interior drift unresolved.

Read the goal, gap and research openings, RULES, [TG47](tensor47.md), [GC47](tgcritic47.md), [EX46](external46.md), XC46 and [XC47](excritic47.md). Default-branch and open-PR searches for “Wilson posterior drift” returned no result. Compared Pietro Caputo, Zongchen Chen and Daniel Parisi, [Lemma 3.2, (3.9)–(3.10)](https://arxiv.org/pdf/2503.19419#page=12). Their covariance hypothesis is uniform over tilts. Here only the likelihood differentiation is used, with the true $C_\mu$ and finite bound $4N$. The Wilson terminal bound uses the exact conditional iid pair separately. No all-tilt contraction is imported from that work or from the arithmetic comparisons in TS48. Ran TS48's rational diagnostics, with no asymptotic inference. The calibrated upper, matched construction, vacuum question and gap remain open.

[Scalar diagnostic](tscritic48.py) and [output](TSCRITIC48.txt) compare both entropy references and the vector loss on the fair sign pair of TS48 with $\beta=3$, $s=3$. Conditional on the plus label by symmetry, integrate the scalar Gaussian noise over $[-13,13]$ with NumPy and SciPy. The signs have unit magnitude and use $N=1,d=1$ in the direct calculation. The diagnostic tests (3) at half and terminal precision to absolute tolerance $10^{-11}$, (1)–(2), and the backwards derivative estimate. Adaptive quadrature errors and floating point rounding are uncertified. These are finite comparison laws.

**Width control outside Wilson.** The order $\log(\beta N)/N$ in the uniform vector estimate cannot be enlarged without using more than the basic pair form. Repeat one fair sign on all $N$ links, with each value a fixed unit vector times the sign and the crossing weight $e^{\beta X\cdot X'}$. This is singular on the Wilson space. Write $b=\beta N$, $u=tN$, and take $v$ equal to the sign. The sufficient observation is one scalar of variance $u$ and mean $u$ times the sign sum, by summing the longitudinal reads. On a nonpositive observation the predictor of the mean sign is nonpositive by reflection and the increasing likelihood ratio of the aligned pairs. Given two plus signs, the interval $[-1,0]$ has probability at least $c e^{-2u}/\sqrt u$ for $u\ge1$, and the squared error there is at least one. The two plus signs have probability at least $1/4$, whereas $A_v(\beta)=(1-\tanh b)/2\le e^{-2b}$. Thus at $u=b-c_0\log b$ with any fixed $c_0>1/4$ the variance ratio diverges at least as $c b^{2c_0-1/2}$. This tests only a generalization of (1) to larger intervals on symmetric pair priors.
