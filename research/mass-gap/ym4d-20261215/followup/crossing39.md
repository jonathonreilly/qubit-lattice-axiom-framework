# XC39. Location of the PA37 crossing and the logarithmic noise cost

17 December 2026 UTC. Working derivation by lead39, with seams39, face39, pa39 and a further reading by seamaudit39. OpenAI GPT-6.3 Astra at max, same family. Uses [SR39](row39.md) and [FP39](face39.md) on their earlier Wilson premises. No independent verification.

Use the **unit-normalized** two-cell packet of [PA37](pairs37.md), in pure four-dimensional isotropic Wilson SU(2), positive 12-faces, the bit order and left reflection of [DS39](seams39.md). Noise on each observed link is reused at every occurrence. The stationary Perron cylinder is taken first at each cutoff. Let $m$ be dyadic, $a=1/m$, spatial side $n$ even, $n/m\to\infty$. In particular one may use $m^2\ll n\ll m^3$ with both ratios divergent in the indicated direction as in [CE37](coexist37.md). Fix the smooth nonzero bump and fixed small $\eta,\kappa>0$ of [TH37 §4](theta37.md). We use $D_*$ there and $C_B$ from DS39 (1), with natural logarithms.

For **every** sequence $cm^3\le\beta=\lambda^2\le m^{20}$ with fixed $c>0$, write $\gamma=m^3\log m/\beta$. The filtered squared norm at the actual Perron normalization satisfies
$$
 Q_m^\circ(\beta)=Q_{\rm hi}\exp(-2\eta^2 C_B\gamma)+o(1),\qquad
 Q_{\rm hi}=e^{-2\eta^2 D_*} Q_{*,\kappa}.                          \tag{1}
$$
Here $Q_{*,\kappa}>0$ is the filtered squared norm of the Gaussian exact-link comparison described in [PA39](pa39.md). The error is absolute, including when $\gamma\to\infty$. Consequently for every $0<q<Q_{\rm hi}$ the first crossing satisfies
$$
          \boxed{\displaystyle
            \frac{\beta_m^\circ}{m^3\log m}\longrightarrow
                \frac{2\eta^2 C_B}{\log(Q_{\rm hi}/q)}} .            \tag{2}
$$
The power of the log comes from the branches of the particular noisy observation. It is no claim about physical running of the coupling.

## 1. Second order of a reused link array

In the pure noise term of FP39 put $\theta=\sqrt m/\lambda$, $\omega_e=\exp(\theta W_e)$, with principal imaginary quaternion logarithm divided by $\theta$ on each positive edge. These independent vectors are centered by conjugation invariance and have bounded fixed moments by $|\omega_e-1|\le 2\theta |G_e|$ and the comparison of principal angle with chord. Write $W(P)$ for their signed path sum. For a face in oriented order with signed noises $w_1,\ldots,w_4$, put $D=\sum_i w_i$, $B=\sum_{i<j}w_i\times w_j$. The scalar part of the one-link second Taylor term contributes no imaginary vector. The expansion in joint second norm is
$$
 X(\omega)=\lambda\sum_x f_x
  \big[\theta D_x+\theta^2\{B_x+2W(P_x)\times D_x\}\big]+o_{L^2}(1). \tag{3}
$$
A term-by-term estimate with paths of length $O(m)$ would not suffice.

As in FP39 peel the possible last reversed edge by cyclic rebasing, obtaining $P'_x$ and the primed face words, with the same linear $D_x$. The quadratic expression in braces is unchanged using $P'_x,B'_x$. This follows by expanding the exact conjugation equality to order two for fixed noises, including the term $2W(t_x)\times D_x$ when the peeled word $t_x$ is nonempty.

Write $R(P)=\operatorname{Ad}(\omega_P)$ and
$T(P)=R(P)-I-2\theta[W(P)]_\times$, where the brackets mean cross product on the left. For length $l=O(m)$ on a simple tree path,
$$
 \|R(P)-I\|_2\le C\theta\sqrt l,\qquad \|T(P)\|_2\le C l\theta^2 .
$$
The first follows from FP39. For the second, telescope products. At step $i$ denote the rotation by $R_i$, its linear increment by $L_i$. The sum of $R_{<i}(R_i-I-L_i)$ costs $O(l\theta^2)$ by Taylor. The summands $(R_{<i}-I)L_i$ are orthogonal martingale differences with second moments $O(i\theta^4)$. For a common prefix $P$ and suffix $S$ use
$$
 T(PS)=T(P)+T(S)+(R(P)-I)(R(S)-I).
$$
Independence of prefix and suffix gives $\|T(PS)-T(P)\|_2\le C\theta^2\sqrt{m |S|}$.

The face Taylor remainder is centered by rotation invariance and has second norm $O(\theta^3)$ by Taylor with bounded derivatives of each exponential along its real parameter. The other face error is $\theta^2(R(P'_x)-I)B'_x$, again centered over the face at fixed prefix, with norm $O(\theta^3\sqrt m)$. For both sums the vertex-disjoint cross terms vanish by the FP39 depth argument. Since $\sum f_x^2=O(m)$ their total squared cost after scaling is $O(\lambda^2 m^2\theta^6)=O(m^{-1})$.

The remaining error is $\lambda\theta\sum_e C_e W_e$, grouping the linear face terms by edge. For the two incident bases $x,y$,
$C_e=\pm(f_x T(P'_x)-f_y T(P'_y))$, independent of $W_e$. Use zero extension in the interior margin. Each path in this coefficient uses edges of lesser endpoint depth at most that of $e$. Any tie occurs on a final step incident to a face vertex. For unequal depths integrate out the deeper noise to get zero cross term. At equal depth only boundedly many neighboring ties can contribute for any edge. This does not treat all distinct edges as orthogonal.

For a carry of size $h$ in DS39, the two paths agree up to suffixes of length $O(h)$, still true after at most one step is removed on each path. Therefore
$$
 \|C_e\|_2\le C\theta^2(m^{-1}+\sqrt{h/m}),\qquad
 \lambda^2\theta^2\sum_e\|C_e\|_2^2
       \le C m\theta^4\sum_{h\ {\rm dyadic}}\frac{m^3}{h}
                                  (m^{-2}+h/m)
       =O(\log m/m).
$$
The first term uses the smooth difference $f_x-f_y=O(m^{-2})$. This proves (3) with the same draw on a shared tree edge and on the face.

## 2. From noise to the crossing

Rotate the test direction to color 3. The bracket part of (3) uses only the two transverse colors. It is exactly $(m/\lambda)W_1^{\mathsf T} M W_2$ in DS39, with the local face brackets contributing its skew $N$. The linear coefficient is that of DS39. Replace the principal logarithms in both terms by the coupled Gaussian tangent variables by the last paragraph of DS39's attenuation proof. The linear and quadratic terms are then independent. The determinant formula there gives for either cell
$$
 \mathbb E \exp(i\eta p\cdot X(\omega))
     =\exp[-\eta^2(D_*+C_B\gamma)/2]+o(1),\qquad |p|=1.              \tag{4}
$$
Conjugation makes the characteristic real and independent of $p$. The conclusion is a comparison at fixed frequency. It does not include a logarithmic relative error for very small means.

Apply FP39 and conditional Jensen. The sine vector is consequently the corresponding multiplier times the exact-link sine vector with $o(1)$ error in first norm after noise averaging. The bridge is independent conditional on the spatial links and contributes $s_{\beta/m}^{\lceil\log(m+16)\rceil}=1-o(1)$. Multiply the two factors, then average spatially. Boundedness makes the stationary second-norm error $o(1)$. The true $R^m(1-R^m)$ is a contraction, with $R$ the transfer divided by its Perron top. The exact-link Gaussian limit in PA39 uses just SR39 and compactly supported profiles on fixed scaled boxes, so it holds through the stated volume range. For clarity, positivity of its filtered norm can be checked without assuming a crossing. Before the spatial average $v(X)\cdot v(Y)$ is nonconstant since $(X,Y)$ is nondegenerate Gaussian by the open momentum support and nonzero displacement. Thus its centered expansion in PA39 with scalar prefactor one and spatial multiplier one has some nonzero positive degree. The multiplier for the spatial average is real analytic in total momentum up to complex phase, one at zero, and kills no such wave. The positive time filter vanishes only at zero among finite energies. This proves positivity and (1) without invoking (2) in the comparison.

At small coupling use the bridge for $\beta/m<1$ and PA37 (P1) otherwise. This forces $\beta\ge c_q m^3$ whenever the specified positive level is attained. At any fixed sufficiently large $K$, (1) at $\beta=K m^3\log m$ exceeds $q$ eventually. Continuity gives a first crossing between these bounds. At the crossing (1) forces (2), without monotonicity in $\beta$ or exchange of a small-level limit and a cutoff limit. This replaces the need for the much larger upper endpoint of PA37. In particular the motion of the coupling and the signed spectral law in PA39 can be read jointly on the same sequence.

The optional radial extension of TH37 is exponentially close on this cubic range by PA37. The first-crossing conclusion for that extension needs its own lower bound, such as PA37's specified common-prefix hypothesis. A different order of tree axes changes the carry average and requires a new constant.

[Exact controls](crossing39.py) and [log](CROSSING39.txt) test the quadratic expansion with the two orientations, path correction, determinant losses and filter powers. See DS39 and FP39 for the separate finite tree checks. These are auxiliary calculations. The Wilson inputs remain working arguments. Changing the limiting dynamics to a massive control would preserve the noise calculation. The distinction in the late returns comes from the magnetic covariance in SR39, as tested in PA39.
