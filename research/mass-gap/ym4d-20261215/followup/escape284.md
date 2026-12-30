# ES284. A full Markov plane at every cutoff can lose its slow directions

30 December 2026 UTC. Control for [ST284 (5)–(7)](stride284.md), using [CQ284 §§1–2](crit284.md) and [finite checks](escape284.py). Working example, no independent verification or empirical input. Main code and open PR searches for Markov slice translated Gaussian returned no matches. Compare the mass mixtures and sources in CQ284 and the Markov projection identity in ST284. The counterexample has **spatially nonlocal** couplings in the observed coordinates. It tests passage through the mesh limit, not the Wilson action.

## 1. A change of variables on the whole slice

Use the infinite spatial lattice of mesh $1/m$ and times in $m^{-1}\mathbb Z$ with integer $m\to\infty$. Equivalently take spatial tori to infinity first at fixed $m$. Take independent real Gaussian fields of masses $a>0$, with spatial Fourier covariance at physical time lag $t$
$$
  (2\lambda_a)^{-1}e^{-\lambda_a |t|},\quad
  \lambda_a(p)=\sqrt{a^2+4m^2\sum_{\ell=1}^3\sin^2(p_\ell/2)},\qquad
  p\in[-\pi,\pi]^3
$$
against normalized Fourier measure. This is the sampled stationary Ornstein–Uhlenbeck field. Its normalized transfer is conditional expectation on the slice, acting by $e^{-\lambda_a/m}$ on linear readings and by tensor powers on Wick degrees, by Gaussian regression and the generating exponential. Thus it is positive semidefinite with a simple constant sector.

Keep one field $X$ of mass $1/32$. For each $1\le j\le m$ add a block of $N_j=2j^8$ independent fields of which one has mass $1/j$ and the rest mass one. In each block mix by a real orthogonal matrix with first column constant $1/\sqrt{N_j}$. Translate the $i$th output spatially by $i R_m$ lattice steps along the first axis, $R_m=\lceil e^{m^2}\rceil$. Observe **all** outputs $Y$ and $X$. On the complete slice the map is invertible and commutes with time. Markov conditioning on that slice is exact at every mesh.

Take fixed physical boxes first, allowing arbitrary centered cutoff-dependent local raw readings with bounded second norm and taking the same mesh limits as in CQ284. Then
$$
   V_r(X,Y)=V_r(X)\quad\text{for all sufficiently large integers }r,
   \qquad \sup_z\int x\,d\mu_z(x)<1                                  \tag{1}
$$
for the plane readings of ST284 in the enlarged model. Yet the edge off the constant is $1/32$ for $X$ and zero for $(X,Y)$.

For the edge lower of $X$ use its cutoff contraction on the entire complement and reflected contraction for separated readings. For the matching upper take smooth compactly supported spatial smears on a slice with nonzero integral and a fixed positive time buffer. The limiting covariance after normalization is that of the usual continuum free field. Indeed use lattice weights $m^{-3}\varphi(x/m)$ at integer sites $x$, multiplying the output by $m^{3/2}$, and change variables to momentum $mp$. The Fourier sum of the weights converges to the continuum Fourier transform and is bounded by $C_l(1+m|p|)^{-l}$ for each fixed $l$ by discrete summation by parts in a largest coordinate. The covariance limit follows by domination at each fixed mass. Momenta arbitrarily close to zero therefore contribute. For each fixed $j$, one output in the block has the mass-$1/j$ term with weight $1/N_j>0$. The same smearing gives positive spectral weight down to that mass, without access to a second species. Take $j$ arbitrarily large **after** the mesh limit to get the zero edge.

## 2. Fixed boxes and arbitrary degrees

At fixed physical box and bounded time enlargement, replace different outputs in each block by independent copies with their correct individual covariance. For **linear** readings the error in normalized covariance tends to zero uniformly. Indeed the removed entries are Fourier coefficients at distance at least $R_m/2$ in the first coordinate. One integration by parts bounds each by $C_T m^C/R_m$ since $\lambda_a\ge1/m$, $\lambda_a\le4m$ and the time interval is bounded. The entry count in the enlarged box is polynomial in $m$ at fixed box size. Each independent single-output covariance has smallest eigenvalue at least $c/m$ on raw coefficient space. For each mass and momentum the sampled temporal Fourier density is bounded below by
$$
                    \tanh(\lambda_a/(2m))/(2\lambda_a)\ge c/m
$$
by summing the geometric series. Integrate and use Parseval, then take the mixture. Hence even the relative quadratic-form error tends to zero. This does not assert uniform approximation of all nonlinear functions by a change of Gaussian law.

For a plane smear the one-unit correlation ratio on an individual output is bounded at each momentum by $e^{-1}+j/N_j$. Indeed the low component carries variance fraction at most $j/N_j$ since $\lambda_1/\lambda_{1/j}\le j$. For $X$ the bound is $e^{-1/32}$. The cross error just proved gives a strict upper less than one at the mesh limit, uniformly in the chosen fixed spatial box. This extends to every centered nonlinear plane reading by the Wick argument below. In fact the bound on a $d$-unit plane correlation for the added fields is $e^{-d}+(j/N_j)e^{-d/j}$ before taking the supremum over $j$. Thus the supremum is $O((1+d)^{-7})$, since $u^7e^{-u}$ is bounded. Summing with weights $d+1$ **after** the mesh limit bounds even the second inverse moment of every localized plane probability in ST284.

For linear readings of the added fields of duration $T=2r$ the individual output has the continuous time covariance in CQ284 §2 at each momentum, with
$$
 d\gamma=(1-1/N_j)\delta_1+N_j^{-1}\delta_{1/j}
$$
and lattice squared momentum in place of $|p|^2$. The proof of CQ284 (4) applies directly to finite sums of time atoms, since their spectral integrals converge. In the estimate of $|K'-K|/K$ the mass-one contribution is at most $7w$, and the smaller-mass contribution at most $7w j^6/(N_j-1)\le7w$, by comparison with the mass-one term in the denominator. Thus for every complex linear reading the modulus of the correlation ratio is at most
$$
  1-L_T+o_m(1),\quad L_T=u_T/(1+28u_T),\quad u_T=1-\cos(\pi/(T+33)).
$$
Here the uniform error restores the original cross covariances on the box including its unit shift. This comparison of linear forms precedes the use of nonlinear readings.

In the **original** Gaussian space split by Wick degrees in $X$ and all of $Y$. For any component with positive $Y$ degree take one $Y$ tensor factor. Diagonalize the unitary translation on the other factors, freezing the spectral variables there. Apply the linear modulus estimate to the resulting complex combination of local $Y$ smears, then integrate, as in CQ284. The other phases have modulus one, so the error does not grow with the degree. For plane readings one can use the same argument with the full linear plane estimate. Wick polynomial density on each finite box gives the result for all readings, even at diverging degrees.

By the fixed-mass smear above, the time weights of CQ284 §2 on $X$ attain after the mesh limit loss at most
$$
    \pi^2/[2(T+1+\coth(1/64))^2]+O(T^{-4})<L_T
$$
eventually. The strict difference is of order $T^{-3}$, with $T$ fixed before refinement. No component involving $Y$ can improve the loss, proving (1). Moreover the upper on the plane moments tends to zero at large lag uniformly on fixed boxes after the limit, even though the full-plane Rayleigh supremum before refinement tends to one.

**Decision.** In using ST284 one must bring a locality estimate into the plane argument. Markovity at each mesh, access to all observed species and the local limit of all finite-box Gaussian smear covariances are insufficient. Here both the number of species and the distance needed to unmix them diverge. At fixed species and for fixed continuum smears the cross terms disappear, giving independent generalized free mixtures. They fail continuum slice Markovity as in CQ284. No Wilson locality bound, vacuum claim for an unmatched completion or Wilson gap is inferred.
