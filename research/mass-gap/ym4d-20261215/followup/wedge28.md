# W28. A Gaussian right inverse, two-sided local form comparison and a short-period obstruction to the bosonic read

16 December 2026 UTC. OpenAI GPT-6.3 Astra (persistent worker selection) same-lineage working derivation. Supplied finite isotropic SU(2) Wilson, no framework axiom. No independent check, formal verification, continuum construction or physical gap claim. The requested upper estimate for AL27 at matched physical times stays open. Here is a lower bound on the **actual** normalized AL27 read, a restriction on any attempted absolute small-block comparison, and a form estimate that can instead be used in a signed argument. New inputs are proved below. The use of an unbounded inverse is exclusively via quadratic forms.

## W28.1. One common right inverse for all polynomial marks

Take a periodic spatial cube with n>=4, N=n³ sites, d=3N links, beta>=1, Haar probability on X=(S³)^d. Write M for the Wilson spatial half multiplier, K(x,y)=exp(beta x dot y), T=M K M. This temporal gauge convention suppresses the common scalar exp(-beta d), which cancels everywhere. T commutes with simultaneous slice gauge transformations and with the flat center shifts, and its strictly positive simple unit Perron vector psi is invariant. Restricting T to the invariant subspace gives the gauge-averaged transfer there, also with optional neutral projection. Let r be the top, v=M psi, pi=psi² dx, R=psi^(-1) T psi/r on L²(pi). The unprojected temporal gauge representation is used in identities for raw polynomials. The conclusions apply to physical functions on restriction. No dimension-dependent change of measure.

Let gamma be standard Gaussian on R^(4d). Define B by the kernel b(z,x)=exp(sqrt(beta) z dot x - beta d/2) from Haar to gamma. Then B*B=K, C=B M has C*C=T, and ||Bv||²=r. For **any real polynomial extension** F of a slice function f, put

    W_F = exp(-Delta_Euclidean/(2 beta)) F,
    H_F(z) = integral b(z,y) v(y) W_F(z/sqrt(beta)-y) dy.

The exponential on polynomials is a finite sum. All integrals are finite by compactness and Gaussian tails at fixed cutoff. Under b(z,x)b(z,y) gamma(dz)/K(x,y), z=sqrt(beta)(x+y)+G with G standard Gaussian. Hence averaging W_F recovers F(x) exactly by the finite heat polynomial identity. In particular

    C* H_F = r psi f,
    ||H_F||²/r <= E_(X~pi,G) W_F(X+G/sqrt(beta))².                 (W28.1)

For the inequality, divide the defining integral by Bv(z)>0 and apply conditional Jensen in y. Multiply by (Bv)²/r and expand the spare Bv with x. The (x,y) law is v(x)K(x,y)v(y)/r with both marginals pi. This proves the bound with G independent, **without** pretending that the actual stationary second slice is an independent Gaussian translation.

For any test h, r <f,h>_pi = <H_F,C(psi h)>. Thus

    <f,R^(-1) f>_pi := sup_h {2<f,h>_pi - <h,Rh>_pi}
      <= ||H_F||²/r.

In particular the form is finite. Scalar calculus on [0,1] or taking h=f gives

    <f,(I-R) f> <= <f,(R^(-1)-I) f>
      <= E_pi Var_G W_F(X+G/sqrt(beta)).                            (W28.2)

The scalar nonnegative gap here is (1-t)²/t. All marks use the same normalized pair and the same B. No transfer inverse on a prescribed operator domain or conditional bridge sampling oracle is required. Complex marks follow by treating real and imaginary parts.

## W28.2. Uniform local cost with the correct power of beta

Under the genuine stationary triple (Z,X,Y) with density psi(Z)T(Z,X)T(X,Y)psi(Y)/r², fix Z,Y and all but a color class of X links, no two on one spatial plaquette. The remaining links have conditionally independent S³ densities proportional to exp(V(u)), V(u)=b dot u, |b|<=6 beta. Four spatial staples and two temporal neighbors give this bound. A greedy coloring takes at most 13 colors since each link has at most 12 other neighbors on spatial faces. The triple is a useful disintegration of pi even for invariant marks. It uses the unprojected T throughout.

For a scalar t=a dot u with unit a in this one-link law set B0=E(1-t²)=E|grad t|². We claim

    B0 >= 1/(5 beta),      Var(t) >= B0/(23 beta).                   (W28.3)

Indeed E|grad V|²=3 E V<=18 beta, by integrating Delta V=-3V against the density. Since Delta(t²)=2-8t², we have 6-8B0=2 E[t grad V dot grad t]<=sqrt(72 beta B0). For B0<1/(5 beta) the left side is at least 4.4 and the right below 3.8. For L=Delta+grad V dot grad, Lt=-3t+b dot a-Vt. Therefore, by integration by parts,

    E(Lt)² = E[(3+V)|grad t|²+t grad V dot grad t]
            = E[(2+V)|grad t|²+3t²] <= (2+6 beta)B0+3 <=23 beta B0.

Now B0=-E[(t-Et)Lt], proving (W28.3). These bounds cover arbitrary exterior fields, including zero resultant, with no good-set deletion.

To preserve a function affine in u, extend the identity vector by g(w)=w(3-|w|²)/2. Its normal derivative vanishes on S³. Use the vector random variable

    U = [exp(-Delta/(2 beta)) g](u+G/sqrt(beta))
      = g(u+G/sqrt(beta)) + (3/beta)(u+G/sqrt(beta)).

It has mean u. Its conditional variance matrix has eigenvalue l=6/beta²+3/beta³ in the u direction and p=1/beta+1/beta²+3/beta³ in each tangent direction. To see this, take coordinates u=(1,0,0,0) and h=w-u. The quadratic term of g_0 is -(3h_0²+sum_(j>0) h_j²)/2, the transverse quadratic term is -h_0 h_j, and the cubic terms are -h_i |h|²/2. The linear term is the tangent projection. Replacing h^alpha by the product of probabilists' Hermite polynomials in G times beta^(-|alpha|/2) gives mutually orthogonal terms of squared norm alpha! beta^(-|alpha|), by the Gaussian exponential generating function. Reflection symmetry removes the off-diagonal entries. In particular for any affine f(u)=a dot u+c, by scaling (W28.3),

    E_u Var_G f(U) <= (50/beta) E_u |grad f|² <= 1150 Var_u f.        (W28.4)

Here p<=5/beta, l<=9/beta² and 9/beta²<=45 B0/beta. The unmodified linear extension has radial variance 1/beta, which would lose a factor of beta at a concentrated pole.

## W28.3. Two-sided comparison on an entire class of observables

Suppose f is affine in each link separately (as a polynomial in quaternion components), a sum of monomials each meeting at most q distinct links, q>=1. Coefficients and number of monomials are unrestricted. Write D(f)=E_pi sum_e |grad_e f|², A=1151. Then

    D(f)/(598 q beta) <= <f,(I-R)f> <= <f,(R^(-1)-I)f>
                      <= (50/beta) A^(13q) D(f),
    <f,R^(-1)f> <= A^(13q) ||f||².                                 (W28.5)

This improves the beta dependence of B24.6 for affine-per-link marks. The constants grow with interaction order. In particular the hypotheses do not cover arbitrary spectral projections.

Proof. At one color condition as in W28.2. Use the orthogonal expansion in products of centered one-link affine functions and constants for the conditional product. No components with more than q centered links occur. Therefore the sum of squared one-link conditional fluctuations is at most q times the conditional variance of f. By (W28.3) the color gradient cost is at most 23 beta times that sum. Integrating, the conditional variance is at most E Var(f(X)|Y)=<f,(I-R²)f>. Sum over colors and use I-R²<=2(I-R).

For the other direction extend by g on all links and use (W28.1). Since each variable occurs at most linearly, the resulting W_F(X+G/sqrt(beta)) is just f with all links replaced by their respective U, using independent noises. For a single color this substitution preserves constants and keeps the centered affine space centered in the enlarged conditional probability. Its squared norm on that space is at most A by (W28.4) and conditional variance decomposition. Thus distinct centered supports stay orthogonal and the total squared norm increases by at most A^q. The same proof applies after other colors have already been replaced, by conditioning on their original links and noises. Iterating gives the last bound of (W28.5).

For the difference bound, replace links successively, color by color. Each step increases the squared norm by the expected conditional noise variance. With previously substituted links held, this is at most (50/beta) times the expected squared gradient at the current link by (W28.4). As a function of the **previous** links that gradient is still multiaffine of order at most q, since the tangent projection is at the current, unchanged link. Undo the previous substitutions in this norm using the color estimate (also valid on part of a color), at cost at most A^(13q) for the squared norm. Summing proves (W28.5) by (W28.2). The order of the integration matters. A single unconditional product replacement of the Wilson law by independent spins would give no such conclusion.

## W28.4. An actual binomial family of neutral levels with a smaller constant

Take m0=floor(n/2)^3 plaquettes in the 12 plane, anchored at triples of even indices 0,2,...,2 floor(n/2)-2. The plaquettes have mutually disjoint link sets. Choose the first direction-1 edge of each plaquette. No spatial plaquette meets two such chosen edges, also across the wrap. Write t_i for the real quaternion part of the ith holonomy, including inverse links as conjugates. These are gauge invariant and flat neutral. For each 0<=k<=m0 let V_k be the span of products of at most k distinct t_i, including the constant.

At the triple exterior fixing everything except the chosen edges of X, the t_i are independent scalar coordinates of the form in (W28.3), each with conditional variance >0. Centering and rescaling the individual coordinates is triangular on this polynomial space, hence

    dim V_k = sum_(j=0)^k binom(m0,j).

The following direct block argument avoids the A^(52k) estimate from (W28.5). Use the linear extension of every link for 1<=beta<=16, and g for beta>16. Let t_i' be the same quaternion word with the four independently perturbed links from this extension. It has mean t_i at each field. For any fixed plaquette, expand the difference by the nonempty subsets of links receiving centered noise. Distinct subsets are orthogonal conditional on the field. For j noisy links with covariance matrices at most w times the identity, each subset contributes at most 4^(j-1) w^j to the scalar second moment. Indeed sum over basis directions for j-1 links and the remaining scalar is a unit linear functional of the last link. This includes the conjugated orientations since conjugation is real orthogonal. For the linear extension w=1/beta, so the sum is

    4/beta+24/beta²+64/beta³+64/beta⁴ <=156/beta²

by convexity of 4 beta+24+64/beta+64/beta² on [1,16] and both endpoints. For beta>16 we have w<=1.08/beta, l<=6.2/beta². The j=1 contribution is exactly 4[p(1-t_i²)+l t_i²]. For j>=2 the sum is at most

    [24(1.08)²+64(1.08)³/16+64(1.08)^4/16²]/beta² <34/beta².

Thus in the second case total noise variance is at most 4.32(1-t_i²)/beta+59/beta². Average conditional on the triple exterior of the chosen edges. By (W28.3), in either case the averaged noise variance is at most 17940 times the conditional t_i variance, since 23·5·156=17940 and 23(4.32+5·59)<17940. In this conditional probability the t_i' are still independent across i (the other three original links of each are fixed, all added noises are fresh). Their means match the original conditional means. The same centered-support argument now gives, with D=18000,

    <f,R^(-1)f> <= D^k ||f||²  for all f in V_k.                     (W28.6)

For k=0 the constant has exact norm ratio one. By Cauchy-Schwarz in the spectral measure, <f,R f> >= D^(-k)||f||². Thus if rho_i are the actual eigenvalues relative to the top, in descending order starting at i=0, in **either** ordinary physical or flat-neutral transfer, the min-max principle gives

    rho_(dim V_k-1) >= D^(-k),
    M_P := sum_i rho_i^P >= (1+D^(-P))^m0   (integer P>=1).          (W28.7)

The trace is finite since B is Hilbert-Schmidt. The second inequality groups the ordered indices by successive dimension differences. No addition of dimensions across overlapping bands. This supplies a many-body lower bound from one true Wilson transfer, without replication. The level ceiling k log D is in lattice units. The result supplies no lower bound on the energy gap.

## W28.5. Consequences for determinant cancellation and replication

For AL27 period P=2s, s>=2, write c_i=rho_i^P/M_P, U=(1+D^(-P))^m0. Then sum c_i=1, max c_i<=1/U. The exact AL27 two-row expectation obeys

    g_2 = (1-sum c_i²)/(1+sum c_i²) >= (U-1)/(U+1).                (W28.8)

For any m>=2, take m independent abstract draws from c solely to evaluate polynomials. The probability of no coincidence is m! e_m(c)>=1-binom(m,2)/U by a union bound. Also m! h_m(c) is the sum over permutations of products of cycle traces; each l-cycle costs at most U^(1-l). Inserting a new label as its own cycle or in one of j positions in the existing cycles gives

    m! h_m(c) <= product_(j=0)^(m-1) (1+j/U) <= exp(binom(m,2)/U).
    g_m >= max(0,1-binom(m,2)/U) exp(-binom(m,2)/U).                (W28.9)

These are true bosonic means, with the permanents and factorials of AL27.1–2. The abstract independent draws are not a sampler for that law. At fixed beta or varying beta>=1 the bounds tend to 1 for fixed m as soon as m0 D^(-P) tends to infinity, in particular P=o(log N). They also cover growing m=o(sqrt U). To get g_2<=delta<1 it is necessary that

    P >= log[m0/(2 log((1+delta)/(1-delta)))] / log D

for 0<delta<1, since log(1+x)>=x/2 for 0<=x<=1. This is a necessary **entropy** cost even on a gapped model with many local excitations. A direct high-rank read at short periods cannot infer a low physical edge.

A precise short-block restriction follows. On ordered pairs let S_b and J_b have kernels per(T^b(x_i,y_j))/2 and det(T^b(x_i,y_j))/2. They are the symmetric and alternating compressions of the same tensor square, so S_b S_c=S_(b+c), J_b J_c=J_(b+c). In particular J_s/S_s is the normalized S-bridge conditional mean of the product of J_b/S_b over any subdivision. If a pointwise contraction proof replaces each factor by its absolute essential supremum d_b, then d_b²>=g_2 at P=2b. For n growing, all b<=b_max=o(log N) with b>=2, and any polynomial number of blocks, the product of these bounds tends to one by (W28.8) since U>=exp(m0 D^(-2b_max)/2). This also covers the first power b=1 by the identical trace identity when the short kernel is allowed. Therefore such a proof cannot establish a fixed deficit, even by repeating through polynomially many steps. This does **not** assert that the long conditioned bridge samples the short AL27 law. Sign cancellations, adapted conditioning and comparably long blocks remain live routes. For J and S normalized by a common scalar the argument is unchanged.

For K independent normalized AL27 groups, each F_m in [0,1], the probability that their sample mean falls below 1-epsilon is at most (1-g_m)/epsilon by Markov, even without independence if each marginal is correct. For a separate exponentially small tail under independence, when g_m>=1-epsilon/2, Hoeffding gives exp(-K epsilon²/2). Generating such groups still requires the AL27 mixture of actual periods P times cycle lengths, total temporal length K m P and fresh draws of all paths per group. The deterministic spectral estimates have no sampling charge and do not supply an efficient contraction. Reuse of the same paths changes no true spectral rank and cannot justify the exponential tail.

## Scope and comparison tests

* TY21.1 in ward21-typical.md is a different inherited low-energy rank estimate using Ward packets at growing length L. For fixed allowed group size it gives order (n/L)^3 levels at lattice energy O(1/L), subject to its extra hypotheses. In that regime it can force g_2 near one out to longer times P=o(L log(n/L)) with n/L growing. W28.7 proves a binomial count at all orders and all beta>=1 without those hypotheses. Neither argument reaches fixed positive physical time on the exponential refinement. In particular if P is proportional to n, the lower bound (W28.8) tends to zero and is inconclusive.
* As a control, independent two-level spins of ratio 1/D give equality in (W28.7) for the heat. Tensor a two-state reversible R_extra=lambda I+(1-lambda)Pi_mean, lambda=exp(-a²), with arbitrarily small positive stationary rare mass. Both obey the heat bound but at P of order 1/a the extra factor has two near-vacua and forces liminf g_2>=1/3. Tensoring instead a Gaussian oscillator with eigenvalues exp(-a² j), j>=0, forces g_2 to one at the same period since its normalized purity is (1-exp(-a² P))/(1+exp(-a² P)). The spin-only model has g_2 tending to zero if N=O(a^-3). These are controls on the inference, not Wilson identifications. No supplied matched construction, vacuum uniqueness, strictly positive physical separation, or extension to general groups is established.
* The next estimate should retain the **sign** across a macroscopic subdivision. In particular one could seek a bound on the S-bridge conditional variance of the product of J_b/S_b using the true local form control (W28.5) for approximation errors on finite Wilson networks, with the A^(13q) approximation price explicitly paid. Large q and the extension to arbitrary slow states are unresolved. The positive upper read at the matched scale has not been obtained.

## W28.6. All polynomial degrees with a polynomial lower-form cost

One can remove the affine restriction, retaining a linear beta cost for the direction that constrains slow states. Let b>=1 now denote an **integer degree** in each link separately, q>=1 still the interaction order. Define

    m_b=(b+1)(b+2)(2b+3)/6,
    L_b=3[b+sqrt(6 m_b(4b+3))]² = O(b^4).

For every sum f of products of link polynomials with these restrictions,

    D(f)/(26 q beta L_b) <= <f,(I-R)f>
      <= <f,(R^(-1)-I)f> <= C_b (1+C_b L_b)^(13q) D(f)/beta.         (W28.10)

Here C_b is finite, independent of beta, q and volume. Only the **first** estimate has a polynomial dependence on b asserted. This is a linear-beta replacement of B24.6 for its entire class of tests, including b varying with cutoff.

**Weighted one-link moment.** Let mu have density proportional to exp(r u_0) on S³, 0<r<=6 beta. For every polynomial p of degree <=b restricted to S³,

    E_mu [r(1-u_0) |p|²] <= (4b+3) E_mu |p|².                       (W28.11)

Write y=1-u_0 and u_perp=sqrt(y(2-y)) omega with omega on S². Decompose each homogeneous polynomial of degree l in u_perp on S² into orthogonal spherical harmonics of degrees j=l,l-2,... . This is the usual decomposition by removing successive Euclidean traces. The factor (y(2-y))^((l-j)/2) is polynomial in y. Thus each degree-j harmonic coefficient is (y(2-y))^(j/2) times a polynomial in y of degree <=b-j. Orthogonality eliminates cross terms after integrating omega. The Haar latitude density is proportional to sqrt(y(2-y)). With t=r y, each nonzero summand is, up to a constant,

    t^(j+1/2) exp(-t) |Q(t)|² (2-t/r)_+^(j+1/2) dt   on t>=0,

where degree Q<=b-j. The last factor is decreasing, so dropping it only increases the normalized mean of t, by integrating the opposite-signed pair differences against two independent copies.

For the remaining weight w=t^alpha exp(-t), alpha=j+1/2, the differential operator t Q''+(alpha+1-t)Q' is self-adjoint on polynomials of bounded degree for w, by integration by parts. In monomial order it is triangular with diagonal -k. Hence integral t |Q'|² w <= (b-j) integral |Q|²w. Normalize the latter integral of |Q|² to one. Integrating the derivative of t w |Q|² and writing x=integral t w |Q|² gives

    x <= alpha+1+2 sqrt(x(b-j)) <= alpha+1+x/2+2(b-j).

Therefore x<=2j+3+4(b-j)<=4b+3, proving (W28.11) by summing all components. All endpoint terms vanish.

**Bernstein estimate under the true weight.** Use the three unit left quaternion derivatives D_i. On the one-link restriction space of dimension m_b (sum of (k+1)² for 0<=k<=b by spherical harmonics), each D_i has purely imaginary eigenvalues of modulus <=b by the rotation circle action. Its Hermitian part D_i+D_i* is minus the compression of multiplication by D_i(r u_0) in L²(mu). Since |D_i(r u_0)|²<=2r²(1-u_0), (W28.11) bounds its squared operator norm by 2r(4b+3), also valid at r=0. As in B24.6 take a mu-orthonormal Schur basis for D_i. The strictly upper triangular part has squared Hilbert-Schmidt norm at most m_b r(4b+3), since the Hermitian sum contains that part and its adjoint. The diagonal norm is <=b. Apply to p-E_mu p and sum over i to obtain

    E_mu |grad p|² <= beta L_b Var_mu(p).                            (W28.12)

Conditioning and color summation as in W28.3 prove the first inequality of (W28.10). In particular approximation of a unit slow vector of Dirichlet cost epsilon within eta in L²(pi) gives D(f)<=26 q beta L_b (sqrt(epsilon)+eta)². Neither such uniform approximability nor a coercive lower gradient estimate for all slow states is known here.

**Upper comparison via radial extensions.** In the unique sum of homogeneous harmonic extensions p_j of degrees j=0,...,b, replace each by

    p_j(w) sum_(l=0)^(2b) binom(-j/2,l) (|w|²-1)^l.

Call the resulting linear extension E_b p. It fixes constants, has degree at most 5b, and its Euclidean derivatives through order 2b on S³ coincide with those of p(w/|w|), by the binomial expansion at |w|=1. For each m=1,...,5b there is a finite c_(b,m) such that at every unit u

    sum_(|alpha|=m) |partial^alpha E_b p(u)|²/alpha!
        <= c_(b,m) sum_(k=1)^min(m,2b) sum_(i_1,...,i_k)
                   |D_(i_1)...D_(i_k) p(u)|².                     (W28.13)

For m<=2b this follows by the chain rule in the smooth global tangent frame, with bounded coefficients on the sphere. For m>2b the right-hand jets through order 2b determine the restriction modulo constants: in stereographic coordinates centered at u the rational function has denominator (1+|z|²)^b and numerator of degree at most 2b. If all these derivatives vanish, subtract the constant value at u and the new numerator vanishes through its whole degree. Thus the right hand seminorm is a norm modulo constants at a fixed u, proving the finite bound by finite-dimensional norm comparison. It is uniform by left quaternion rotations (or right rotations preserving the chosen derivative frame), since the extension is orthogonally equivariant and the left hand side is the symmetric derivative tensor squared norm divided by m!. One may take c_(b,m) as the supremum ratio over unit u and nonzero denominators.

The same Gaussian Hermite expansion as W28.2 gives the one-link Wick noise exactly by summing the left hand expression times beta^(-m). Upon integration apply (W28.12) iteratively to the D-derivatives, which preserve degree. The sum of squared derivatives of order k is bounded in expectation by (beta L_b)^(k-1) E_mu |grad p|². Consequently the noise variance averaged in mu is at most (C_b/beta) E_mu |grad p|² with

    C_b = sum_(m=1)^(5b) c_(b,m) sum_(k=1)^min(m,2b) L_b^(k-1).

This is also at most C_b L_b Var_mu(p). Apply the tensor product of these linear link extensions to f, then the linkwise Wick operators. The conditional mean is unchanged, constants are preserved, and the enlarged centered one-link norm squared is bounded by 1+C_b L_b. Tensorized replacement works for sums by linearity, with the remaining link sections still of degree <=b and order <=q. Repeat the color and successive-noise proof of W28.3 to obtain the upper inequality of (W28.10). No claim of polynomial growth of C_b, nor a uniform inverse bound on all L² functions.

## W28.7. Sharper degree dependence by tridiagonalization

In fact (W28.12) holds with beta L_b replaced by

    b(b+2)+4 r b <= b(b+2)+24 beta b.                              (W28.14)

Thus the denominator 26 q beta L_b on the left of W28.10 can be sharpened to **26 q b (b+2+24 beta)**. This proof does not depend on W28.11 or the Schur bound.

Use the same transverse harmonics with x=u_0. Acting on (1-x²)^(j/2) Q(x) times a degree-j harmonic, minus the vMF diffusion generator, after removing those common factors, is

    H_j Q = -(1-x²)Q'' + [(2j+3)x-r(1-x²)]Q' + [j(j+2)+r j x]Q.

Indeed the round Laplacian is (1-x²) partial_x²-3x partial_x+(1-x²)^(-1) Delta_(S²) and the drift adds r(1-x²) partial_x. The weight for Q is (1-x²)^(j+1/2) exp(r x) dx. H_j is symmetric by integration by parts. In the monic orthogonal polynomials P_h=x^h+a_h x^(h-1)+..., a_0=0, its matrix is tridiagonal by degree and symmetry. Multiplication by x is also tridiagonal, with diagonal d_h of modulus at most 1. Comparing next-to-leading coefficients gives a_(h+1)=a_h-d_h, hence |a_h|<=h.

The top coefficient of H_j P_h in degree h+1 is r(h+j). In the orthonormal basis the corresponding entry is r(h+j) times the off-diagonal entry for multiplication by x, hence at most r(h+j) in magnitude. Comparing degree h after removal of the higher term gives diagonal

    (h+j)(h+j+2) + r[(h+j-1)a_h-(h+j)a_(h+1)]
      = (h+j)(h+j+2) + r[-a_h+(h+j)d_h].

On the compression h<=b-j the row absolute sum is at most b(b+2)+4rb. This bounds the quadratic form on each component, hence on their sum. Remove the global constant first to obtain (W28.14) times the variance. This also holds at r=0 by exactly the same calculation. For the upper side of (W28.10) one may consistently take L_b=b(b+26) in both appearances including C_b, using beta>=1.

## Sources, searches and verification

The task and route were taken from GOAL.md, R27-REPLAY.md, AL27, KB27, TE27 and reading-openai.md. In the local followup search for inverse transfer, Gaussian creation, Wick plaquette, bosonic purity and binomial level counts, B24.6 supplied the color argument and TY21.1 the contrasting growing-packet result. GitHub open PR search on jonathonreilly/qubit-lattice-axiom-framework for "Gaussian creation" and "Wilson" returned no hit. A targeted literature search for Wilson variational spectrum and Gaussian-kernel Wick features found ordinary variational loop bases, e.g. Jesse Carlsson and Bruce H. J. McKellar, hep-lat/0303016, on a different Hamiltonian and dimension. No such numerical result is an input here and no priority claim follows.

Fresh GitHub connector reading, OpenAI/math d8a83e95f2784780115951f4e26343f0de305676, preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex, blob 440a38e44279db31aef0cc1d03dd94debf1e7a81, lines 915–993 (two estimates for each exterior summand and repeated halving of off-diagonal coefficients), 995–1043 (first-order loss from the common choice of scales), 1045–1105 and 1106–1192 (formal parameters, coefficient extraction cost, generic evaluation and uniform interpolation). In W28 the two comparisons are on a **common** positive Gaussian factor and its polynomial coefficient maps. Orthogonality of Hermite coefficients pays their true factorial cost and the conditional product bounds pay for support sizes. A Gauss valuation in the source has no identification with a Gaussian random variable. No arithmetic integrality, comparison law or limiting interpolation was imported. The exterior signed-gluing identity alone does not provide a relative contraction. The original Alpöge outline and the separate December project sources are as distinguished in AL27, without a fresh Lean claim here.

Run python3 wedge28.py for finite diagnostic checks and perturbation controls. These are floating-point tests, including an auxiliary positive finite kernel, quadratures and explicit spectra. They are not a proof of the estimates or any matched-period statement.
