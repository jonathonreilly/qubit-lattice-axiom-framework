# GF158i. Conditional Gaussian comparison on a full record

22 December 2026 UTC. OpenAI Codex. Working argument with [CT158i §§2–3](torus158i.md) and the Gaussian of [CW158i §1](cubic158i.md). This step compares measures **before** restoring the Wilson density correction. It treats discontinuous observations.

## 1. The two experiments

Fix $0<\eta<1/4$, put $\kappa=\eta/4$, $\lambda=\sqrt\beta$, $K=2\lceil\beta^\kappa\rceil$. Use a periodic four-cube of side $M=K\ell$ with integer $4\le\ell\le C\beta^{1/4-\eta}$. Thus $M^2/\lambda=O(\beta^{-6\kappa})$. Constants may depend on $\eta,C$. Write $P_0$ for a fixed polynomial cost in $1+\log\beta$ which can increase between estimates. Fix CT angles $|a_i|\le b$ and constant links $q_i=e^{a_i/M}$ satisfying
$$
                    T=\lambda\|F(q)\|_2\le K .
$$
Take $W$ on the ordinary co-closed mean-zero space $S$ with precision $\|L_q W\|_2^2$, i.e. density proportional to $\exp(-\|L_q W\|_2^2/2)$. On a free box of side at most $\ell$ compare the links
$$
       e^{W_i(y)/\lambda} q_i,\qquad e^{G_i(y)/\lambda},             \tag{1}
$$
where the twelve real components of $G$ are independent scalar infinite-lattice Gaussian free fields of covariance inverse **positive** scalar Laplacian, Fourier multiplier $(4\sum_j\sin^2(p_j/2))^{-1}$. This multiplier is integrable in dimension four and defines nonsingular finite restrictions. For every measurable $[0,1]$-valued function invariant under vertex gauges in this box, the expectations differ by at most
$$
                           C'/K .                                  \tag{2}
$$
The constants are uniform in the background above. Apply independent Haar vertex gauges to the two restrictions to obtain the same bound in total variation, since Haar averaging any event gives a gauge-invariant test. The auxiliary gauge used below for the proof can depend on the whole reference torus. The larger lattice never enters the definition of the second experiment.

## 2. Restore the longitudinal Gaussian directions

Write $c$ for the commuting projection of $a$ in CT §2, $D_c$ for the corresponding constant twisted gradient, and $\delta=|a-c|\le C\sqrt{K/\lambda}$ by CT (4). Work on nonzero frequencies. Let $B=W-D_q\psi$ with $D_c^* B=\zeta$ an independent standard mean-zero vertex Gaussian. This determines $\psi$ uniquely: $D_c^*D_q$ has inverse norm at most $C/|u|^2$ on each frequency since $D_c^*D_c\ge c_1 |u|^2 I$ and $\|D_q-D_c\|\le C\delta/M$. Conversely $W$ is determined by $B$ using $d^*W=0$ and the invertibility of $d^*D_q$. Thus $B$ has positive precision $H$ on all mean-zero one-forms, given by
$$
             \langle B,HB\rangle=\|L_qW(B)\|_2^2+\|D_c^* B\|_2^2.
$$
At $a=c$ this is the scalar twisted Laplacian $H_c=D_c^*D_c$ on each link direction. Indeed the curl kills the twisted gradient, and the wedge and contraction squared norms add to $|w|^2$ times the squared input length on simultaneous colors.

The relative difference in each frequency block is at most $C\delta/(M|u|)$. To see this, $W(B)=[I-D_q(d^*D_q)^{-1}d^*]B$ has bounded symbol whose change from $c$ is $O(\delta/(M|u|))$ by the inverse difference formula. The symbol $L_q$ is $O(|u|)$ and changes by $O(\delta/M)$. Apply these bounds inside the two norms. In particular $H\asymp |u|^2 I$, and the Hilbert–Schmidt norm of $H_c^{-1/2}H H_c^{-1/2}-I$ is at most $C M\delta$ by summing $|u|^{-2}$. The Gaussian total variation cost of replacing $H$ by $H_c$ is $O(M\delta)=o(1/K)$. Here and below for relative eigenvalues $1+t$ with $|t|\le1/2$, the Gaussian entropy cost is bounded by $C\sum t^2$ by $t-\log(1+t)=O(t^2)$ and the same estimate for the reciprocal, followed by Pinsker's inequality.

Before this replacement, use the actual gauge $e^{\psi/\lambda}$ in (1). In the box the resulting field can be written $e^{B'/\lambda} q$, with
$$
 B'_i(y)=\lambda\log\left(e^{\psi_y/\lambda}e^{W_i(y)/\lambda}
                      e^{-\operatorname{Ad}_{q_i}\psi_{y+i}/\lambda}\right).
$$
We claim the cost of replacing $B'$ by $B$ here is $O(P_0 M^2/\lambda)+o(1/K)$. The claim needs a density estimate, since their pointwise difference need not preserve events.

**Near-identity change of variables.** For standard Gaussian $g$ in finite dimension, a smooth perturbation $g\mapsto g+h(g)$ with $\sup\|Dh\|_{\rm op}<1/2$ and $|h|,\|Dh\|_{\rm HS}\le e$ has total variation cost $O(e)$. The inverse follows by contraction. The entropy is
$$
 \mathbb E\left[g\cdot h+|h|^2/2-\log\det(I+Dh)\right]\le C e^2 .
$$
Gaussian integration by parts cancels the first trace and the series remainder costs $C\|Dh\|_{\rm HS}^2$. Apply Pinsker.

Use coordinates $g=H^{1/2}B$. The linear maps to the slots $W,\psi$ have row norms $\le C\sqrt{1+\log M}$: their symbols cost $C/|u|, C/|u|^2$ respectively, and $M^{-4}\sum_{p\ne0}|u|^{-4}=O(1+\log M)$. On the set of slot sizes bounded by $P_0$, Taylor expansion gives $B'-B=O(P_0/\lambda)$ in every row, also for its row derivative with respect to $g$. Make this correction globally smooth by a cutoff of the $\ell^p$ norm of the full slot vector at $(1+\log\beta)^3$, with $p$ an even integer between $2+\log(12M^4)$ and $5+\log(12M^4)$. Use one below that threshold and zero above twice the threshold. This norm is within an absolute factor of the maximum, and its derivative in $g$ has polynomial bound by duality and the row bounds. The probability of cutoff activation is $o(1/K)$ by the Gaussian tail and union bound.

To keep the output mean zero, subtract the componentwise four-dimensional mean of the correction times a fixed scalar array of mean one vanishing on the box and bounded by two, for instance a normalized indicator outside its starting sites. This operation has bounded $\ell^2$ operator norm and keeps the desired values on the observation. After applying $H^{1/2}$, of bounded operator norm, the correction and its derivative in Hilbert–Schmidt norm cost at most $P_0 M^2/\lambda$ by summing squared row bounds. This proves the claim. We can now use $B$ of precision $H_c$ on the mean-zero space.

## 3. Removing the commuting twist on a patch

Take $Q_c(y)=\prod_i\exp(y_i c_i/M)$ with coordinates relative to the box. We claim $\operatorname{Ad}_{Q_c(y)} B_i(y)$ restricted there differs in total variation from $G$ by at most $C/K^2$. We prove the required local kernel estimate since a comparison of the full torus Gaussian determinants would lose here.

In simultaneous colors, after this rotation the kernel is the Fourier sum of the inverse lattice symbol on frequencies $(2\pi k+\theta)/M$, with $k=0$ omitted, for twists $\theta=0,\pm 2t$ in CT (8). The sign convention can be reversed with conjugate color. For $|z|\le C\ell$ the kernel difference $D(z)$ from the infinite covariance satisfies, for any $j\le2$ forward or backward differences,
$$
                      |\nabla^j D(z)|\le C_j M^{-2-j}.              \tag{3}
$$
Indeed integrate the heat kernels over time $v$. For $v\le M^2$ the full twisted sum is the sum of the infinite kernel at $z+M l$ with phases of modulus one, by Fourier expansion at the shifted grid. For each nonzero image use
$$
 |\nabla^j p_v(x)|\le C(1+v)^{-(4+j)/2}
        (1+|x|/\sqrt{1+v})^{-8}.
$$
To verify it integrate the Fourier exponential with the $j$ difference multipliers. With no derivatives its absolute integral is bounded by $C(1+v)^{-(4+j)/2}$ by the Gaussian majorant. Eight integrations by parts in a largest coordinate cost at most $(1+v)^4$ in that bound. Indeed derivatives landing on the multipliers remove at most one power of frequency per derivative, while a first derivative of the lattice symbol costs $O(|p|)$ and all higher ones are bounded. Integrate each differentiated term against $e^{-cv|p|^2}$, using bounded derivatives for $v\le1$. Sum the images and integrate to $M^2$. The deleted wave itself costs at most $C M^{-4-j}$ per unit time there. For $v\ge M^2$ use the same infinite bound without spatial decay and the nonzero-index sum bounded by $C M^{-4-j}\sum_{k\ne0}|k|^j e^{-c v|k|^2/M^2}$ since $|\theta_i|<2\pi$ with uniform margin. This proves (3).

Multiply the difference kernel in each argument by a smooth cutoff equal to one on the box and supported within a box of side $O(\ell)$, with first differences $O(1/\ell)$. The Hilbert–Schmidt norm after taking a first difference in each variable is at most $C\ell^4/(M^2\ell^2)$ by (3). This bounds the relative covariance error on the restriction. Indeed the map from a finitely supported extension to its box values whitened by the restricted infinite covariance is a contraction from gradient norm to Euclidean norm: pair against an arbitrary box source and apply Fourier Cauchy with the Laplacian and its inverse. Apply this contraction on both kernel legs, equivalently in the Hilbert tensor product of the two gradient spaces. The finite-dimensional Gaussian entropy bound of §2 proves the claim.

## 4. The residual rotation and shift

Use the local gauge $Q_a(y)=\prod_i\exp(y_i a_i/M)$ in the first experiment after §2. The rotated Gaussian differs from that in §3 by the pointwise rotation $\operatorname{Ad}_{Q_a Q_c^{-1}}$. On the box it is within $C\delta\ell/M$ of identity with differences at most $C\delta/M$, by differentiation of the factors on bounded arguments. Extend this rotation by cutting off its small log to zero on a box of side $O(\ell)$, keeping the same bounds. Applying it to the infinite free field costs at most $C\delta\ell^2/M$ in total variation. Indeed first take finite Dirichlet boxes containing the support. The Jacobian is one. The expected change of half the Dirichlet energy on an edge is bounded by $C$ times the squared difference of the rotations: the covariance is scalar in color and $3-\operatorname{tr}(R_x^t R_y)=\|R_x-R_y\|_{\rm HS}^2/2$. Scalar covariances are bounded by the infinite diagonal by the variational formula for the inverse Laplacian. Sum and apply Pinsker. Finite restrictions converge to the infinite law: the variational supremum over compact extensions exhausts the Fourier inverse form, by cutting off a neighborhood of zero in the inverse and approximating the resulting primitive by trigonometric polynomials in gradient norm. The bound therefore passes to the limit.

It remains to remove $e^{b_i(y)/\lambda}=Q_a(y) q_i Q_a(y+i)^{-1}$. Here
$$
           |b_i|\le C T/M,\qquad |\nabla b_i|\le C T/M^2 .
$$
Indeed move the extra step past the later factors using the product commutator rule. Each discrepancy contains a cross product of two axes times sine factors, with the step costing $C/M$. Differencing a variable factor or its sine costs another $C/M$, including for its cross-product expression $\sin(y_j|a_j|/M)a_j/|a_j|$. Use CT (4) and the smooth log. Extend $b$ with the same scalar cutoff as above, so $\|\nabla b\|_2\le C T\ell/M$. The deterministic shift $G\mapsto G+b$ costs $O(T/K)$ by this crude bound. In fact the extra factor needed here follows by retaining the actual box size in the step estimate: the later-factor sines are at most $C\ell/M$ there. Hence $|b_i|\le C T\ell/M^2$ and after cutoff $\|\nabla b\|_2\le C T\ell^2/M^2=O(1/K)$. The shift cost follows from the Gaussian entropy formula in finite Dirichlet boxes.

Finally $\lambda\log(e^{G/\lambda}e^{b/\lambda})-G-b$ and its row derivatives in whitened variables are $O(P_0/\lambda)$ on the same kind of slot cutoff as in §2. Use only the supported sites, whose free-field variances are bounded. Their count is $O(\ell^4)$ and the Dirichlet square root is bounded in operator norm. Apply the near-identity bound before translating by $b$, then pass to the limit. All the costs above sum to $O(1/K)$ since $M\delta\le C M\sqrt{K/\lambda}=O(\beta^{-5\kappa/2})$. This proves (2).
