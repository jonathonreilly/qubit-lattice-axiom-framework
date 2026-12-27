# PL220x. A Fourier bound for the point plaquette action on the original torus

27 December 2026 UTC. Working argument. Use ordinary four-dimensional isotropic Wilson SU(2), probability Haar, no changes to its measure. Write $q=\operatorname{Tr}(U_p)/2$, $H=\beta(1-q)$ for one face, and $h$ for the centered incident average of [MC218 §1](match218.md). The following estimate keeps the actual lengths. It uses neither a long tree nor a cone.

## 1. Estimate and limitations

On a four-torus of sides at least eight, suppose for fixed $\theta>0,D_0<\infty$,
$$
             \sup_{p} E \exp(\theta H_p)\le D_0 .                  \tag{1}
$$
Section 5 proves (1) with absolute constants for $\theta=1/2$ and all $\beta\ge1$ on every such torus. For large enough $\beta$, constants below depend only on those of (1).

Let $\mu$ be the centered raw translation spectral measure of $h$, so its Fourier coefficients are covariances, and $\omega$ uniform probability on the frequency grid. Use principal angles $|p|=\max_j |p_j|$. For every bounded weight $f$ on the grid,
$$
 \int_{p\ne0}|f|^2\,d\mu
     \le C\int_{p\ne0} \frac{|f(p)|^2}{|p|^2}\,d\omega(p)
                + C e^{-c\beta}\|f\|_\infty^2 .                     \tag{2}
$$
This also holds for one centered face action, for $h_B$, and for the centered single-face squared length $\beta(1-q^2)$, the latter without changing the rate. In fact the error is unnecessary for the centered combination $\beta(1-q^2)-3q$.

In any stationary local spatial limit at fixed cutoff, (2) holds off zero with Haar probability on the four-torus of angles. First test continuous functions vanishing near zero, then exhaust the punctured torus. Thus a cube $0<|p|\le z\le1$ costs $C(z^2+e^{-c\beta})$. If $A$ is the **actual** raw joint invariant squared norm of the centered scalar, for integers $m\ge4$,
$$
 0\le E[h(0)h(2me_0)]-A \le C(m^{-1}+e^{-c\beta}).                \tag{3}
$$
Averaging each insertion over the same translated $m^3$ spatial cube gives $C(m^{-2}+e^{-c\beta})$ instead, with the same $A$. The same conclusions hold for $h_B$. This supplies a volume-first estimate at every logarithmic trajectory, with no lower at the true divisor. On the stronger swap and cone hypotheses compare [MT200 (1)](match200.md), which already gives a better positive-band power for a point in that limit. The separate interest of (2) is the **finite rectangular** statement with no swap input and no cost at the scale of the action.

To prove (3), use (2) with $f$ the multiplier of a time average over $m$ steps. The integral over the three other angles of $|p|^{-2}$ is bounded uniformly in the time angle, and the squared time multiplier integrates to $1/m$. For the full four-dimensional average integrate directly in $|p|\le 1/m$, then use $|p|^{-2}\le m^2$ and the squared multiplier integral $m^{-4}$ elsewhere. For either average the time-lag covariance of its spatial mark, less $A$, is nonnegative and nonincreasing for lags at least two. Indeed the mark is time-reflection even, supported in three rows, and the positive transfer gives a positive moment sequence there. Its limiting value is the squared raw time-invariant projection, equal to $A$ by [NZ218 §2](neutral218.md) with averaging in time as in [SA219p §4](skew219p.md). Short lags contribute at worst $O(1/m)$ in the first case. In the spatially averaged case their centered absolute values after subtracting $A$ are bounded by $C(m^{-2}+e^{-c\beta})$ by (2) with the spatial multiplier alone. Indeed average $|p|^{-2}$ first in the time angle to get $O(1/|p_{\rm sp}|)$, then split at $1/m$. At least a fixed fraction of the time pairs have lag between two and $m$ for $m\ge4$. This proves (3).

## 2. A quadratic comparison including the diagonal

Fix a normal axis. Write $U$ for its unit shift, $T=D C D$ for its unnormalized ordinary transfer, $C$ the product kinetic convolution with kernels $\exp(\beta(x_e\cdot y_e-1))$ on $S^3$, and $D$ the tangential half weight. Use the physical trace and restore normal links as in SA219p §2. We estimate
$$
             E\left|\sum_i a_i (F_i-U F_i)\right|^2
                               \le C_0 \sum_i |a_i|^2              \tag{4}
$$
for all translates throughout spacetime. We use real coefficients first. All insertions are gauge invariant. Constants in (4) will be uniform in (1).

Two ways to insert one difference are needed. For a tangential multiplication $F$, insert $K=C^{-1/2}[F,C]C^{-1/2}$ between the square roots of $C$ on one step. For a crossing face take a real selfadjoint polynomial $P$ of the scaled positive link Laplacian $L=-\Delta/\beta$ on its active link and let $F=(P C)/C$ on that link, a kernel ratio. Its one-step kernel is $D P C D$, and its difference inserts
$$
                   K=D^{-1}P D-D P D^{-1}                          \tag{5}
$$
between two full transfers. This follows by $PC=CP$. Both $K$ are skew on smooth vectors. On the same interval two differences on disjoint enlarged tangential supports insert the product of the two $K$'s. In (5), include every tangential plaquette touching the active link in that enlargement. For example the choice of both first bonds inserts $D^{-1}P_iP_j D$, and taking opposite choices uses the commuting local conjugates with opposite signs. For disjoint normal step interiors the insertions just concatenate.

Color the intervals so each pair in one color either coincides with disjoint enlarged supports or has disjoint step interiors. The cost is bounded by the fixed interval length and the fixed local geometry, independent of the polynomial degree. In each occupied interval replace the identity at the indicated position by $\exp(t\sum_i a_i K_i)$, first compressing every $K_i$ by a common finite product harmonic projection on the row, commuting with the gauges. For real $t$ these are unitary. The absolute normalized trace is at most one by Schatten Hölder at the actual normal period $n$. There are $n$ full transfers in (5). In the tangential case the two factors $D C^{1/2},C^{1/2}D$ each have Schatten $2n$ norm $(\operatorname{Tr}_{\rm phys} T^n)^{1/(2n)}$. At zero the normalized trace is one, hence the second derivative of its real part is nonpositive.

Remove the projections **after** differentiation. At fixed torus and parameters the kernels adjoining the compressed operators are smooth, the differential operators preserve smoothness and the finite-degree multiplication formulas below have polynomial growth on blocks. Product harmonic truncations converge in all smooth seminorms by repeated Laplacians. Thus products of two projected operators in the sandwiched traces converge as well. No unbounded exponential is invoked. Off the diagonal the mixed derivatives give precisely the true pair expectations of the differences. On the diagonal write $-d_i$ for the normalized trace with $K_i^2$ in its slot. Consequently the left of (4) within one color is at most
$$
              \sum_i a_i^2\big(E|F_i-U F_i|^2+d_i\big).           \tag{6}
$$
Combine colors by Cauchy and split complex coefficients. It remains to control just single-site costs. Replacing the diagonal derivative by a raw square without its correction would leave out $d_i$.

## 3. Tangential faces at action scaling

Take $F=\beta M$ for $M=1-q$ or $1-q^2$, or any fixed real polynomial in $q$ with the same prefactor and zero at one. Its raw second moment is bounded by (1). Put $\Lambda=-\sum_e\Delta_e$ on the fixed active links and
$$
       Q=\beta(C^{-1} M C-M),\qquad Q_0=[\Lambda,M]/2.
$$
Only the active convolutions enter the inverse. For some fixed integer $k$ depending on the degree, in quadratic forms on smooth vectors,
$$
 (Q-Q_0)^* C (Q-Q_0)\le C_1 C(1+(\Lambda/\beta)^k).                 \tag{7}
$$

Here are details on the coefficient of the commutator. The consecutive single-link eigenvalue ratio $r_j=c_{j+1}/c_j$ equals $I_{j+2}(\beta)/I_{j+1}(\beta)$ by the character series of [RG219 §2](gradient219.md). These ratios decrease with $j$, also including $r_{-1}=I_1/I_0$. Indeed $r_j$ is the mean of $t$ for weight $e^{\beta t}(1-t^2)^{j+1/2}$ on $[-1,1]$, by termwise beta integration and differentiation. At fixed $|t|$ the mean is $|t|\tanh(\beta|t|)$, increasing in $|t|$, and the next weight tilts by $1-t^2$. The Bessel series gives $1/r_j-r_{j+1}=2(j+2)/\beta$. Hence
$$
 2(j+1)/\beta\le 1/r_j-r_j\le2(j+2)/\beta ,
$$
so both $r_j^{\pm1}=1\mp (j+3/2)/\beta+O(\beta^{-1}+(j+1)^2/\beta^2)$ and $r_j^{\pm1}\le C(1+(j+1)/\beta)$. The expansion follows by solving the quadratic, or using $0\le\sqrt{1+x^2}-1\le x^2/2$.

Between tuples $p,q'$ coupled by multiplication the total degree change is bounded by a fixed $d$. Use $\lambda_p=\sum p_e(p_e+2)$, $J=1+\max(p_e,q'_e)$ over active links and $c_p$ for product eigenvalues. When $J\le\beta$, telescoping at most $d$ ratios gives
$$
 \beta(c_{q'}/c_p-1)=(\lambda_p-\lambda_{q'})/2+O_d(1+J^2/\beta).
$$
When $J>\beta$ the error is at most $C_d(1+J^2/\beta)(1+J/\beta)^d$ by the rough ratio bound. After multiplying the error by $\sqrt{c_p/c_{q'}}$, its square is bounded by $C_d(1+(\lambda_{q'}/\beta)^k)$ for sufficiently large fixed $k$. This uses comparability of $1+\max p_e$ and $1+\max q'_e$. There are boundedly many neighboring tuples in either direction and each multiplication block has norm at most $\|M\|_\infty$. This proves (7).

Since $K C^{1/2}=C^{1/2}Q$, the positive contact $d_i$ uses $Q^* C Q$ in place of $C$ on the step. The remaining trace weight $D T^{n-1}D$ on physical rows is positive. By (7) it suffices to bound the contacts for $C(1+(\Lambda/\beta)^k)$ and $Q_0^* C Q_0$. The first kernel divided by $C$ is bounded in mean by (1) and the fixed-order derivative estimate below. In the second kernel apply $Q_0^*$ in each of $x,y$ to $C(x,y)$ by integration by parts. Its order-zero coefficients are bounded and its first-order coefficients are $O(\sqrt{1-q})$ by the tangential plaquette derivative. One differentiated convolution divided by itself costs $C\sqrt{\beta H_{\rm cross}}$ and two cost $C\beta(1+\sum H_{\rm cross})$, with the sum on active links. Tangential factors cancel those powers of $\sqrt\beta$ in mean by (1) and Hölder. For these kernel bounds place the gauge projection on another step and use the original positive integral. Thus (4) holds **exactly** for the indicated tangential actions.
## 4. Crossing faces by a finite polynomial with exponentially small remainder

Here $q=x\cdot y$ on the crossing, $C=e^{-H}$ on the active link and $L=-\Delta/\beta$. In particular
$$
           LC/C=3q-\beta(1-q^2).                                   \tag{8}
$$
This proves the exact option in §1 once its contact is bounded. For the original point action start from $f_j=C H^j$. The radial Laplacian on $S^3$ is $(1-q^2)\partial_q^2-3q\partial_q$, hence
$$
 L f_j=-j(2j+1)f_{j-1}+
 (4j+3+j(j+2)/\beta) f_j
 -(2+(2j+3)/\beta) f_{j+1}+\beta^{-1} f_{j+2}.                    \tag{9}
$$
A term with zero coefficient at $j=0$ is omitted. Solve this for $f_{j+1}$. At positive height $k=j+1$ the three possibilities are a descent by one with factor $(4j+3+j(j+2)/\beta-L)/(2+(2j+3)/\beta)$, a descent by two with factor $-j(2j+1)/(2+(2j+3)/\beta)$ when $j>0$, or a rise by one with factor $\beta^{-1}/(2+(2j+3)/\beta)$.

Start with $f_1$ or $f_2$, denoting the starting height by $r$. Stop at height zero or immediately after $N$ rises. The sum at zero is $P_r(L) C$ for a finite real polynomial. At $u$ rises the total descent distance is $r+u-k_{\rm end}$, so each path has length at most $r+2u$ and reaches height at most $r+u$. We claim, for $N=\lfloor\epsilon\beta\rfloor$ with sufficiently small fixed $\epsilon>0$ and $\beta$ large,
$$
    \|H^r-(P_r(L) C)/C\|_2\le C_2 e^{-c_2\beta},
       \qquad d_i(P_r)\le C_2,\qquad r=1,2 .                      \tag{10}
$$
This also treats $\beta(1-q^2)=2H-H^2/\beta$ by linear combination. For (8) use $P=L$ directly.

### Derivative price in the original measure

We give the uniform estimate used to sum these paths. Let $\ell\ge1$ be an integer with $\ell\le c_0\beta$. A product of at most $4\ell$ left-invariant derivatives, each scaled by $\beta^{-1/2}$, on a fixed set of links can be priced as follows. In an expression with $d$ such derivatives acting in any nested order on a bounded number of local factors $D^{\pm1},D^{\pm2},C$ and one possible $H^j$, $0\le j\le\ell$, divide out the product of the undifferentiated exponential factors. Its second norm is bounded by
$$
                   C_3^\ell \ell^{d/2+j}.                         \tag{11}
$$
Only the links differentiated and the faces incident to them are counted. Unaffected exponential factors cancel. The required number of nested factors is absolute, including for the product of two operators in (5).

For a proof, represent each derivative by a separate variable in a right multiplication by $\exp(z X/\sqrt\beta)$ with $X$ a unit imaginary quaternion. Use the order prescribed by the derivatives, so an outer variable also moves every inner factor it acts on. For example in a product $L^a M L^b$ the left variables move both $M$ and the last argument, while the right variables only move the latter. Inversion in a plaquette uses the analytic group inverse. On polydiscs $|z|\le c/\sqrt\ell$ the cumulative displacement parameter is $O(\sqrt{\ell/\beta})$. The real part map on quaternions here is the scalar coordinate extended complex linearly. For each affected plaquette the change of $\beta(1-q)$ is at most
$$
                C\sqrt{\ell H_p}+C\ell .
$$
Indeed the derivative of its scalar coordinate along a unit rotation at the real configuration is bounded by the original imaginary length $\sqrt{1-q^2}$. Products of the matrix exponential series from degree two onward cost a constant times the squared total displacement, for $\ell\le c_0\beta$. The ratio of the changed exponential factors to the real factors is therefore bounded in modulus by $\exp(C\ell+C\sum_p\sqrt{\ell H_p})$. A possible power costs $(C(H_p+\ell))^j$. By Young's inequality absorb each square root using arbitrarily small positive multiples of $H_p$, and likewise bound the power by $(C'\ell)^j e^{\delta H_p}$. Choose $\delta$ small enough for (1) and Hölder over the fixed faces even after squaring. Cauchy's formula in the separate variables costs $(C\sqrt\ell)^d$, without a factorial for repeated directions. This proves (11), also with fixed additional tangential links for §3. In a power of $L$ the sum over the three coordinate vector fields costs at most $3$ per Laplacian.

### Summing the two errors

For a path ending with $N$ rises and positive height $k$, use $\ell=r+N$. Each rise costs at most $\beta^{-1}$, each one-step descent at most $C\ell$ including a possible $L$ by (11), and each two-step descent at most $C\ell^2$. The remaining factor $H^k$ costs $\ell^k$ in (11). Thus the entire second norm of the remainder divided by $C$ is at most
$$
             C_4^\ell \ell^\ell \beta^{-N}.
$$
Here and below bounds on paths include the at most exponential number of choices of steps, scalar terms and derivative directions. The displayed quantity is exponentially small if $\epsilon$ is sufficiently small.

For the diagonal $d_i$ in (6) use the ratio $(K^2 T)(x,y)/T(x,y)$ with (5), placing the gauge projection on a different step. Expand the two copies of $P_r$ in paths reaching zero with $u,v<N$ rises. Set $\ell=2r+u+v$. The two descent distances sum to $\ell$, hence at most $2\ell$ scaled first derivatives occur. Between the two powers of $L$ there are only multiplications by fixed powers of $D$. The spectator factors cancel and (11) applies, since $K^2 T$ has the same undifferentiated weight as $T$ term by term. Consequently the total absolute cost at these $u,v$ is at most
$$
                C_5^\ell \ell^\ell \beta^{-u-v}.
$$
With $\epsilon$ small and $\beta$ large this is at most $C_6\ell^{2r} 2^{-u-v}$, summable. This proves (10). For any fixed combination of $P_1,P_2$ with bounded coefficients the same argument uses the sum of the two starting heights in place of $2r$. The raw second moments of the resulting marks are bounded by (1) and (10). Thus (6) gives (4) for these replacements uniformly. The analytic derivative argument is only used on finite products. It requires no convergence of a series of unbounded operators.

### Fourier conclusion

At each normal axis $a$ take the exact tangential faces and the corresponding crossing replacements, with the original coefficients. Call this centered mark $h_a'$. It need not be the same for all normals. Its error from $h$ has raw second norm at most $C e^{-c\beta}$. From (4), testing separately with the real and imaginary parts of each Fourier mode normalized in counting second norm, its spectral measure satisfies
$$
        |1-e^{ip_a}|^2\,\mu_{h_a'}(\{p\})\le C\,\omega(\{p\}).
$$
Assign every $p\ne0$ to a maximal coordinate $a$. Use the triangle inequality in the raw Hilbert space after applying the frequency multiplier $f$ restricted to that assigned set. The replacement error costs at most $C e^{-c\beta}\|f\|_\infty$ in norm **once per axis**. Since $|1-e^{ip_a}|\ge 2|p|/\pi$ there, squaring and summing the four bounds gives (2). For (8) there is no replacement error. This argument would fail if a separate raw error were charged at each Fourier point.

## 5. Uniform verification of the face input on arbitrary rectangular periods

In fact (1) holds with absolute constants for $\theta=1/2$, all $\beta\ge1$ and every torus in §1. Here is a direct comparison that does not spend $\log\beta$ per boundary face. It keeps the last four holonomies in both bounds. Compare [CP110 §2 (2)](period110.md), which already uses triangular plaquettes and four seeds with a factor $\beta^{6/(BV)}$. The change here is to integrate the commutators of all four seeds at both temperatures, uniformly even when $\log\beta$ greatly exceeds the volume.

Write $W=\prod_{i=1}^4 n_i$ for the number of vertices, and $Z(\beta)$ for the partition with action $\beta S$, $S=\sum_p(1-q_p)$. Set to identity the tree links $(x,i)$ for which all coordinates later than $i$ are zero and $x_i<n_i-1$, using representatives $0,\ldots,n_i-1$. This spans by successively walking in coordinate order, with a unique incoming tree edge at each nonroot vertex. Haar integration from the root leaves product Haar on $3W+1$ nontree links. Let $g_i$ be the four wrap links on the coordinate axes through the root. They are also the based cycle products.

Keeping these four variables fixed, replace the other $3W-3$ links by plaquette products. Process directions $i=1,2,3,4$ in increasing order. **Within** each direction proceed as follows.

1. For an $i$-wrap with later coordinates zero and some earlier coordinate positive, take the largest such $j<i$ and the $(j,i)$ square at $x-e_j$. The other $i$-wrap has smaller sum of earlier coordinates, the $j$ link on the zero side is a tree edge, and the $j$ link on the far side is already available since $j<i$. Process in increasing sum of earlier coordinates.
2. For $(x,i)$ with some $x_j>0$ for $j>i$, use the largest such $j$ and the $(i,j)$ square at $x-e_j$. Both $j$ edges are tree edges. The parallel $i$ edge has a smaller sum of later coordinates. Process in increasing order of that sum. At sum zero the $i$ edges are tree edges or the available wraps.

Thus every square contains its new link once and its three other links are available. No square can recur, and successive left and right translations or inversions preserve product Haar. Write $K=3W-3$.

For $v_i=\operatorname{Im} g_i$, put $R=\sum_{i<j}|v_i\times v_j|^2$ and $J(t)=\int e^{-tR}\prod_i dg_i$. The chord of the commutator $g_i g_j g_i^{-1}g_j^{-1}$ from identity is $2|v_i\times v_j|$. Its loop bounds the whole coordinate rectangle of sides $n_i,n_j$ in the lifted lattice. Interchange the two coordinate runs by adjacent square moves, each used once. Chordal distance is bi-invariant, so the chord is bounded by the sum of the corresponding plaquette chords. Cauchy gives $R\le C W S$. Spend half of the action at $\beta/2$ on this bound and the other half on the $K$ distinct squares. Since $\int e^{-\beta(1-q)/4}dg\le C\beta^{-3/2}$ by the polar density proportional to $\sin^2 t$ and $1-\cos t\ge 2t^2/\pi^2$,
$$
          Z(\beta/2)\le e^{C W}\beta^{-3K/2} J(c\beta/W).           \tag{12}
$$

For the lower bound keep the $g_i$ free, use them on every parallel wrap as a reference field, and identity on other links. Only faces wrapping in both their directions have a nonzero cost in this reference, bounded by $2R$ each. On each of the $K$ independent links before the plaquette change allow a chord ball of radius $\beta^{-1/2}$ about the reference, of Haar measure at least $c\beta^{-3/2}$. A face chord changes by at most $4\beta^{-1/2}$, so $S\le C W R+C W/\beta$. Consequently
$$
          Z(\beta)\ge e^{-C W}\beta^{-3K/2} J(C\beta W).           \tag{13}
$$
The radial density for each $v_i$ is a constant times $(1-|v_i|^2)^{-1/2}\,d^3v_i$ on the unit ball. Restricting all four radii to $[0,1/2]$ retains a fixed positive fraction of $J(t)$, by conditioning one radius at a time and using that $e^{-tR}$ decreases in that radius for fixed directions. On these smaller balls the density is bounded above and below. Shrink all four vectors by $\alpha=(c/C)^{1/4}W^{-1/2}\le1$. The exponent at $C\beta W$ equals the original one at $c\beta/W$ since $R$ is homogeneous of degree four. The volume factor is $\alpha^{12}$. Hence $J(C\beta W)\ge c' W^{-6}J(c\beta/W)$ and $Z(\beta/2)/Z(\beta)\le e^{C' W}$.

Finally put $e^{H_p/2}$ strictly inside a slab of width three in each axis. For a slab mark with kernel $B$ of width $w$ and normal period $n\ge2w$, Hilbert–Schmidt Cauchy as in MC218 §2 gives
$$
 |\operatorname{Tr} B T^{n-w}|^2
       \le \operatorname{Tr}(BB^* T^{n-2w})\operatorname{Tr}T^n.
$$
The doubled slab contains the mark and its reflection. Double in each axis while it fits. The resulting $k\ge W/6^4$ copies lie on distinct faces, also for odd periods, and all use the same ordinary measure. Thus $(E e^{H_p/2})^k\le Z(\beta/2)/Z(\beta)$. This proves (1).

## 6. Controls, sources and decision

* The constant in (2) cannot bound the atom. A static scalar gives zero in every gradient. A massive Gaussian field with Fourier density $(M^2+4\sum_a \sin^2(p_a/2))^{-1}$, and a massless one with its zero oscillator deleted, both obey the same off-zero bound. Their infinite-volume positive energies have lower edges $2\operatorname{arsinh}(M/2)$ and zero respectively by integrating the time angle. Neither a positive edge nor a nonzero normalized return follows. The Wilson relation (8) misses a linear $q$ term if the curvature of the sphere is omitted. At $q=1$ it gives three, whereas $\beta(1-q^2)$ vanishes.
* [Finite controls](critic220x-length.py) use exact polynomials for (8)–(10), test the failure when the highest residual is dropped and check (6) for a finite positive convolution with a coupled half weight. They also check the ordered link assignment of §5, including a failure under reversed order. They test components only. Independent review and physical matching are open.
* The comparison with [GA30](activation30.md) used its dyadic padding, common placements and squared trace. The [SA219p](skew219p.md) disjoint skew insertion here is differentiated at zero with an explicit diagonal price. [RG219](gradient219.md) gives a stronger exponential observable bound at the unscaled tangential normalization. The spectral logarithmic derivative for the **exact** crossing action would have eigenvalues $-\beta\partial_\beta\log(e^{-\beta}c_j)$ in the convention with the constant removed from $c_j$. Conjugation by $D^{\pm1}$ need not preserve local moment bounds for a nonlocal spectral multiplier. The finite Casimir expansion avoids that issue and retains the residual in (2).
* Targeted searches on main and open PRs for Wilson scalar infrared bounds, invariant phase pressure differentiability and late escape, and a literature query on infrared bounds for Wilson plaquette correlations gave no matching estimate used here. The review compared [MC218](match218.md), [MT200](match200.md), [AZ212c](shell212c.md), [AX216](axis216.md), [AF219](frequency219.md) and [DA219 §4](spread219.md). In particular no assertion of Gaussian independence of adjacent lengths is needed.
* Primary method comparison, [OpenAI manuscripts at d8a83e95](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints), build sources. Euclidean intro.tex 36–101 distinguishes one common label from three independent labels. Arithmetic main.tex 432–520 controls a restriction by a squared norm before using divisibility of a minor. Dedekind main.tex 5813–5876 prices the choice of active positions and fixes sensors before taking pressure limits. In (9) the positions of rises are counted even on paths that never hit zero. The square error in (2) is a total mass, with no arithmetic minor bound. [November mirror](https://github.com/homeowmorphism/riemann-hypothesis-original/blob/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src/Formalism/ThetaLiftIndependence/ThetaOrbitSums/ChainScalar.lean#L8-L31) reverses adjoints through a chain. The [unofficial December mirror](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M62381.lean#L21-L61) uses positive exponent slack before rounding the square-root scale. Here small fixed $\epsilon$ is chosen only after the growth estimates on both derivatives. See [219p §2](sources219p.md) on the separate Alpöge and Alpöge–Anonymous–Claude records. No arithmetic theorem, archive comparison or formal replay enters.

**Decision.** Keep the original action and its own divisor. The point upper at logarithmic running is compatible with loss of all signal after normalization at any longer lag. Test a lower on the same positive-energy return or the ratio of two returns on the same trajectory. A static contribution would have to be removed or controlled separately as in [VC220x](critic220x.md).
