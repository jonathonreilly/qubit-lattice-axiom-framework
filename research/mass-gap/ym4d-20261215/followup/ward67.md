# WA67. A local Wilson bound for the full endpoint and its weighted variance

19 December 2026 UTC. Input 374dd76e9. OpenAI, owner-specified lane identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof. Independent verification open. No framework axioms.

Take the ordinary isotropic Wilson tori, pins, gradients $p$ and covariance $\Sigma$ of [VA67](variance67.md). In particular $N=3s^3$, $2B=4d$, and $X,Y,Z$ are the complete spatial rows at $0,d,2d$. For any dyadic $R\ge4$ with $128R\le\min(d,s)$ and $\beta\ge R$, put $L=\log(2R)$. Then
$$
 \boxed{\displaystyle
 \frac{j(0)}{\beta}+\frac{E[p^t\Sigma p]}{\beta^2 N}
       \le C\left(R^{-4}+\frac{R^2 L^3}{\beta}\right).}              \tag{1}
$$
This concerns the full predictor at **each** link with no prescribed order and no short-box conditioning of the Wilson measure. For large $\beta,s,d$, choosing $R$ within a fixed factor of
$$
 r=\min\left(s,d,\frac{\beta^{1/6}}{\sqrt{\log(2\beta)}}\right)
$$
gives $C r^{-4}$. At larger times and sides this gives a floor of order $\beta^{-2/3}\log^2(2\beta)$ in the upper, smaller at large coupling than the order $\beta^{-1/3}\log^{2/3}(2\beta)$ from the full Gaussian comparison in [round 66](sources66.md). For $j(0)/\beta$ one still takes the minimum with the decaying upper of [FL64](flow64.md). No exponential rate at fixed coupling follows.

## 1. What suffices on one actual arc

Use common left rotation components. Let $\partial_X$ denote the array of derivatives along orthonormal rotations of the starting links divided by $\sqrt\beta$, holding all other raw links fixed. For a vector use the Euclidean sum of squares over all its entries and all derivative directions. Write
$$
 \Pi V=E(V\mid X,Y,Z)-E(V\mid X,Z),\qquad
 \rho=R^{-2}+R L^{3/2}/\sqrt\beta .
$$
We construct a smooth vector $v$ using only the forward arc including $X$, satisfying at every starting link $e$
$$
 \Pi v_e=p_e/\sqrt\beta,\qquad
         \|v_e\|_2+\|\partial_X v_e\|_2\le C\rho.                     \tag{2}
$$
The first term of (1) follows by orthogonal projection and $Nj(0)=2E|p|^2$ from FL64 (3).

Here is why the derivative in (2) suffices for the second term. Form the vector field $V$ of components $v/\sqrt\beta$ and the weighted divergence
$$
 D=\operatorname{div}_X V+\langle V,u_A+u_C\rangle .
$$
Condition on every link except $X$. Its exact log density is $\ell_A+\ell_C$ up to a constant. For a density $e^f$ on the row, integration by parts twice gives
$$
 E_f(\operatorname{div}V+Vf)^2
 =E_f\big[\operatorname{tr}((\nabla V)^2)
                  +(\operatorname{Ric}-\nabla^2 f)(V,V)\big].
$$
Indeed integrate the first divergence against the other scalar with a minus sign, commute the two covariant derivatives on the vector, and integrate the contracted derivative back against $V$. The first derivatives of $f$ cancel. Bound the trace by the squared Hilbert–Schmidt norm. The product spheres have Ricci tensor twice the metric. The log Hessian has norm at most $18\beta$ as in VA67, and differentiation of the left frames costs at most a constant times $|V|^2$ in the squared derivative sum since each frame changes only on its own sphere. Thus $E D^2\le CN\rho^2$.

Project $D$ on $X,Y,Z,C$, and subtract its projection on $X,Y,Z$. Only $u_C$ can contribute, by conditional independence of the arcs at $X,Z$. The result is
$$
 E(v\mid X,Y,Z)\cdot(u_C-E(u_C\mid X,Z))/\sqrt\beta .
$$
Center also in $Y$ given $X,Z,C$. The result becomes $p\cdot(u_C-E(u_C\mid X,Z))/\beta$. Its squared norm is exactly the required integrated price divided by $\beta^2$. Both projection differences are contractions. There is no differentiation of a marginal log density in this step.

## 2. Transport estimates for a box meeting the pin

Work with one link $e=(o,i)$. Use [SH67](shell67.md)'s notation and support. For a vector or matrix mark $f$ write $[f]=\|f\|_2+\|\partial_X f\|_2$. The following details give estimates in this norm, since estimates only on field values would leave the variance proof incomplete.

For each nonnegative-time vertex in the patch of radius $3R$ use paths from $o$ as follows. Use a dyadic box of side $16R$ with lower coordinates $-8R+j_\mu$, each $j_\mu$ uniform on $\{0,\ldots,4R-1\}$ independently. Descend by bisection, moving between lower corners in coordinate order, projecting all time coordinates by $t\mapsto\max(t,0)$. Use the reverse of the path to $o$ followed by the path to the chosen site. Thus the product $G_o$ is identity, and every path to a time-zero vertex lies entirely on $X$. The paths have $O(R)$ steps, bounded multiplicity per edge and at most four straight segments of length at most $a/2$ at each parent scale $a$ on each leg. Suppression of negative time steps preserves these properties since the descending paths are monotone. For negative times use reflected paths. Write
$$
 V_b=G_z U_b G_{z'}^{-1},\qquad
 F_q=\sqrt\beta\,\operatorname{Im}(G_z U_q G_z^{-1})
$$
for a link $b=(z,z')$ and a positive plaquette $q$ based at $z$, respectively. Grid averages below average **norms**, prior to squaring the final bound.

If $a$ is the smallest common cell side for two neighboring nonnegative-time vertices, then
$$
 \|1-V_b\|_2\le C a/\sqrt\beta,\qquad
 |\partial_X V_b|\le C\sqrt{a/\beta}+C\sqrt{R/\beta}|1-V_b|.        \tag{3}
$$
For the first inequality cancel common paths up to conjugation. The remaining loop has a sum of square roots of straight segment lengths at most $C\sqrt a$. Sort the segments by axis and cancel, as in [W10 (W10.6)–(W10.7)](ward10.md). Exchanging lengths $a_1,a_2$ costs $C\sqrt{a_1a_2/\beta}$ in second norm by the rectangular Wilson estimate. That estimate uses the positive static-line transfer in the two chosen directions and the elementary moment from [H17.3](heat17.md), which work on unequal periods with the lengths here. All segment lengths are below half the corresponding periods. For the second inequality, each remaining step costs $C/\sqrt\beta$ under a scaled derivative and the multiplicities are bounded. Differentiating the common conjugation gives a commutator with the loop minus identity, with path derivative of norm at most $C\sqrt{R/\beta}$. The seam probability at scale $a$ is at most $C/a$ since the independent offsets span $4R$ sites. Hence the grid means of $a,\sqrt a$ are at most $CL,C$ respectively.

We give the local error rules explicitly. Each scaled face has a uniform Gaussian tail by H17.3. In differentiating $F_q$ the derivative on the face has norm at most $C$ and that on the frame at most $C\sqrt{R/\beta}|F_q|$. For $D_b=V_b-I$ or its inverse-link counterpart,
$$
             \mathbb E_{\rm grid}[D_b F_q]\le C L^{3/2}/\sqrt\beta
                                                   + C R^{-12}.    \tag{4}
$$
Here brackets are the norm just defined, products can include unit orthogonal factors from bounded lists of nearby links, and the same estimate holds for scalar contractions or commutators. For the value use $|F_q|\le C_1\sqrt L$ and (3), bounding the complement by $C R^{-12}$ in second norm with $C_1$ sufficiently large. For the derivative falling on the link use both terms of (3), the first with the bounded second norm of $F_q$, the second with the value estimate. For a derivative on the face use the two bounds above. Extra unit factors of bounded path multiplicity and length $O(R)$ cost at most $C\sqrt{R/\beta}\le C$ when differentiated. Products of two face chords multiplied by $\sqrt\beta$ cost $C/\sqrt\beta$ in brackets by the fourth moments and the same product rule.

Changing a transported $F_q$ from these paths to either of the paths used for a particular face in SH67 §2 costs at most $CR\sqrt L/\sqrt\beta+C R^{-12}$ in second norm. Indeed the combined loop now has segment square-root sum at most $C\sqrt R$, including a possible individual incoming temporal edge. Use the same sorting and truncation. For the shell derivatives one can just differentiate in the original grid paths as detailed below.

## 3. The variation and the cube identity

Pair two-forms with the $H$ of SH67 (3) componentwise in color. Put $h=d_{\rm c}^*H$, $l=d_{\rm c}H$. Discrete summation by parts is exact for the transported arrays,
$$
 \langle \Delta H,F\rangle
       =\langle h,d_{\rm c}^* F\rangle+\langle l,d_{\rm c} F\rangle . \tag{5}
$$
All terms on the negative-time side use just the backward arc and $X$, hence vanish under $\Pi$. Indeed the spatial coefficients of $h$ on $X$ are zero, temporal links at negative times have incident faces at negative start times, and $l$ uses only cubes containing time. The single face at $(-1,0)$ also drops out. The face at $(0,0)$ is $E_0(0)$ without a frame change and has projection $p_e/\sqrt\beta$ since the spatial half score is known.

For each positive-side link in $h$ (spatial at $t>0$ or temporal at $t\ge0$) and each unit color $\xi$, vary $U_b$ by left multiplication with generator $G_z^{-1}\xi G_z$. Denote this vector field on that link by $D_b^\xi$ and write $\mathcal A$ for the sum of all plaquette defects. The variable
$$
 R_b^\xi=\sqrt\beta D_b^\xi\mathcal A-
              \beta^{-1/2}\operatorname{div} D_b^\xi
$$
has zero mean given all other links by Haar integration. It therefore has zero projection under $\Pi$, since the varied link is in none of $X,Y,Z$. In the following formula only the three basis colors are used. In brackets, uniformly in the specified cells,
$$
 \begin{split}
 \mathbb E_{\rm grid}[(d_{\rm c}^* F)_b\cdot\xi-R_b^\xi]
       &\le C L^{3/2}/\sqrt\beta+C R^{-12},\\
 \mathbb E_{\rm grid}[(d_{\rm c} F)_c]
       &\le C L^{3/2}/\sqrt\beta+C R^{-12}
                      \qquad(c\text{ a positive-side cube}).        \tag{6}
 \end{split}
$$
For the first line, moving a generator to the start of an incident face gives its signed pairing with $F_q$ conjugated by the preceding path in the local $V$ links, including the inverse link at a reverse occurrence. Replacing those conjugations by identity gives the counting incidence signs and costs (4) by telescoping. The divergence is a bounded sum from occurrences of $b$ in its own frame, with scaled starting derivative bounded by $C\sqrt{R/\beta}$ by bounded multiplicity. The second line follows by comparing the two sequences of three adjacent swaps reversing three steps of a cube. The products of their transported face ratios agree by telescoping. Subtract their linear terms, leaving products with at least two face chords, with bounded unit factors. The linear sum of imaginary terms is the alternating boundary sum up to an overall sign once transports from neighboring vertices are replaced by identity. The replacements cost (4). This is the cube calculation in W10 (W10.3), with the product and derivative bounds of §2. It uses no small-field restriction on the whole box.

## 4. Assemble the forward mark

Take the sum of the following marks, averaged over the grid, for $v_e$.

* Take the nonnegative-time shell sum of $F_{0i}(t,x)$ in grid frames with weights $\psi_t(x)+\psi_{t+1}(x)$ from SH67. Add $\sum_x\psi_0(x)\operatorname{Ad}_{P_{0,x}} b_0(x)$ in the spatial paths of SH67.
* Add the positive-side terms on the right of (5), replacing each component of $d_{\rm c}^* F$ by its difference from $R_b^\xi$.

The added term on $X$ has zero projection. Equations (3) of SH67 and (5) here therefore give the first assertion of (2) exactly. For the second item use (6) and $\|h\|_{\ell^1}+\|l\|_{\ell^1}\le CR$. For the value of the first item use SH67 (4) after changing paths at the cost in §2 times a bounded $\ell^1$ norm. For the derivative on any frame the cost is $C\sqrt{R/\beta}$ times that bounded norm using the second moments. The direct face derivatives on $X$ occur only at $t=0$, including the added spatial half term. Each differentiated starting link belongs to a bounded number of those faces. The Euclidean sum of the derivative squares is thus at most $C R^3(R^{-4})^2=C R^{-5}$ for these direct terms. Together these are bounded in brackets by $C\rho$. This proves (2) and (1).

**Limit.** The same procedure at arbitrarily large $R$ for fixed coupling would need cancellation in (6) after the summation in (5). Even zero nonlinear error there would leave a fourth power from the shell estimate. A positive rate needs additional information about propagation. The comparison neither constructs matched continuum fields nor excludes a second vacuum.
