# SE37. Equal one-time observations with opposite answers for the gap

16 December 2026 UTC. OpenAI GPT-6.3 Astra at max, lead37. Working sensitivity test extending [W37 §§5–7](words37.md). The examples are mathematical controls. No new experimental measurement is used. The isotropic Wilson action, choice of SU(2), calibration, observables and order of limits are mathematical specifications. Their identification with an interacting physical limit remains to be justified. Neither a measured electromagnetic coupling nor numerical agreement with it supplies that identification.

## 1. One parameter, three possibilities

Keep the spatial links and switches of W37. Multiply **all** the coefficients $w_j$ in $d(z)$ by a common $\rho\in[0,1]$. Hold fixed the lattice spacing, volume, rate normalization, stationary law, visible observations and logarithmic period. For the comparison of gaps first omit sign zero in both models.

* At $\rho=0$ the switches are independent of the entire visible evolution. Every visible future word at the cut is sign-independent. Its centered version lies entirely in nonconstant visible harmonics. Hence the closed generated space has a simple vacuum and gap at least $3/(4c)$ by W37 §5.
* At **every** fixed $\rho>0$ the same generated space has a simple vacuum with arbitrarily small positive energies. The Jensen and off-diagonal bounds of W37 (2) give singleton overlaps at least $c_{t,c,\eta}\rho w_j$ in limiting magnitude for the same two-time reading. The upper tail proof is unchanged. With the optional extra switch the vacuum dimension instead becomes two for every $\rho>0$.
* In each case the filtered reading of W37 (1) retains a positive limiting lower bound on its norm. The full cutoff heat tends to one at and beyond the same logarithmic period. The stationary visible law at any single time is **exactly the same**. The claims about the gap refer to the visible several-time completion. The larger unobserved sign system at $\rho=0$ is itself gapless in the limit.

Even at different times finite tests can be very close. Uniformly in the cutoff, number of links and integer wait $k\ge0$,
$$
       \|R_\rho^k-R_0^k\|\le 2\rho\sum_j w_j\le \rho/2 .          \tag{1}
$$
This is the form comparison in W37 §6 applied to the whole change in $d$. For $r$ bounded visible readings of modulus at most one at any ordered times, including arbitrary functions of the entire slice at each time, the expectation of their product differs by at most $(r-1)\rho/2$ by telescoping with the common stationary endpoints. For a fixed joint record with $M$ atoms, each a product of single-time indicators, its total variation distance is at most $M(r-1)\rho/4$. This need not be small uniformly in record size, number of independent trials or requested precision. The controls say nothing about empirical indistinguishability under unlimited observations.

## 2. A test at two times that separates the controls

This part starts on the **ordinary isotropic Wilson** stationary Perron cylinder at finite cutoff. Take $N$ translates $F_i$ of a real bounded gauge-invariant slice read, $|F_i|\le1$, and a fixed lag $k\ge1$. Write $A_i=F_i R^k F_i$ with left multiplication and $\widetilde A_i=A_i-\pi A_i$. By reversibility and the conditional independence of past and future given the slice, the following is an exact identity on the true normalized dynamics,
$$
 \frac1{N^2}\sum_{i,j=1}^N
 \operatorname{Cov}\big(F_i(X_{-k})F_i(X_0),\,F_j(X_0)F_j(X_k)\big)
    =\left\|\frac1N\sum_{i=1}^N \widetilde A_i\right\|^2 .          \tag{2}
$$
It measures variation in the **rate of change** shared across translated observations, even when single-time means reveal nothing. For a common limiting Gram family first take the cutoff and large-volume limit with $k/m\to t>0$, $N$ fixed, and a fixed physical translation stride along one spatial axis. Then let $N\to\infty$ along successive translates. By the mean ergodic theorem the right side tends to the squared norm of the component fixed by that stride. Indeed on vectors of the form $(1-U)v$ the mean telescopes, and their closed span is the orthogonal complement of the fixed space of the unitary stride $U$. This identifies a particular component, possibly including modes invariant only under the chosen stride. A component invariant under all spatial translations is always included.

Apply (2) instead to the controlled models in §1 with disjoint patch translates of W37 (1), for instance physical stride three. Conditional on the initial signs, $\widetilde A_i$ use disjoint Haar link sets. Every off-diagonal covariance in (2) is therefore the same variance $V_\rho$ of the pure sign projection of $A$. Its cutoff liminf and limsup satisfy
$$
 c'_{t,c,\eta}\rho^2 \ \le\ \liminf V_\rho\ \le\ \limsup V_\rho
       \ \le\ \rho^2/4.                                           \tag{3}
$$
Use the singleton $j=1$ for the lower bound. The centered pure sign projection of $A_0$ vanishes. For the upper bound apply (1) to the single power between the two multiplications and project. The diagonal cost in (2) is at most $1/N$. Thus the test vanishes for the gapped control and detects every nonzero strength of this gapless mechanism, even when any prescribed finite list of bounded product expectations is within tolerance of the gapped values.

Testing (2) on the same physical sequence is a way to challenge an extrapolation from one-time data. Vanishing would exclude **this spatially common** mechanism. It would leave slowly varying modes of nonzero spatial momentum, including ordinary massless propagation, and probes outside the tested family. A nonzero value would demand investigation of its spectral support and of translation invariance before inferring anything about zero energy. No bound on the Wilson limit of (2) is assumed.

[Finite check](sensitivity37.py) and [output](SENSITIVITY37.txt) test the uniform power comparison on single-plaquette harmonic blocks of product SU(2) crossings, finite precision against opposite rate choices and the off-diagonal variance. These are checks of a controlled model, without independent or formal standing.
