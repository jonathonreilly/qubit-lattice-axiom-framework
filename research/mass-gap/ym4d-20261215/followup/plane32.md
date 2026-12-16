# PW32. A conditional all-momentum Wilson packet bound on polynomial volumes

16 December 2026 UTC. Same-lineage working research on the supplied isotropic Wilson SU(2) model. This is conditional on the earlier unseeded rectangle and elementary-face moments, the signed W11 Ward calculus, and the cut-norm floor J31.2. It proves no matched construction, continuum vacuum statement, physical spectral edge, or result for other compact simple groups.

## 1. Statement

Use the growing smooth AR30 packet. Put \(\lambda=\sqrt\beta\), take dyadic \(m\to\infty\) with \(m\le\lambda^{1/2-\varepsilon}\), choose \(k\varepsilon/16>2\), and let \(16m\le R\le r\), where \(r\) is the dyadic floor of \(m\lambda^{\varepsilon/16}\). Let \(b=Dm\) for the fixed sufficiently large \(D\) in J31.2, \(n=bN\), and let \(f_x\) be the translated centered past-packet cut vectors with the private readout noise integrated out. Let \(\mathcal R\) be the positive stationary transfer divided by its Perron top.

For every \(t\ge7R\), every coefficient family \(a_x\), and
\(v=\sum_x a_xf_x\ne0\),

\[
 \frac{\|\mathcal R^t v\|^2}{\|v\|^2}
 \le C N^3
 \left[
 m^2(m/R)^k+
 \log^C(2\lambda)\frac{m^2R}{\lambda}
 \right]^2. \tag{PW32.1}
\]

The same right side multiplied by \(e^2\) bounds the relative squared spectral weight at lattice energies at most \(1/t\). The estimate covers every coarse grid momentum, including the constant character and the three coordinate planes omitted by J31.3.

One explicit nonempty range is

\[
 \varepsilon=\tfrac14,\qquad
 m\to\infty,\quad m\le\lambda^{1/10},\qquad
 1024\lceil\sqrt\lambda\rceil_{\rm dyadic}\le n\le\lambda^{17/32}.
\]

With \(R=r\), the right side of PW32.1 tends to zero. The slow term, after squaring and multiplying by \(N^3\), is at most a fixed logarithmic power times \(\lambda^{-3/40}\). The cutoff term tends to zero because \(k\varepsilon/16>2\).

## 2. One-packet conditional Ward estimate

Enclose one packet in a dyadic tree patch of side \(H\asymp R\), with a \(3R\) guard and the same intrinsic path suffix. Cut off the already convolved Green potentials at radius \(R\). The AR30 estimates give

\[
\sum w\le Cm^2R,\qquad
\sum ws_x\le Cm^2R\log^2(2\lambda),\qquad
\|f_{\rm test}-dh-d^*l\|_1\le Cm^2(m/R)^k.
\]

Let \(Z\) be the three rooted color readings. Repeat only the first W11 Ward and cube expansions with a smooth multiplier \(\psi(Z)\) and an arbitrary future-slice multiplier \(B\) at time \(t\ge7R\). None of the varied links meets that slice, so no derivative strikes \(B\). The retained principal derivative pairing is the Gaussian covariance \(v_m=\langle Pf_{\rm test},f_{\rm test}\rangle\).

The load-bearing norm upgrade needs no fourth moment of a growing rectangle. For an involved bounded path-word coefficient \(V_x\), W10.6 gives
\(\|V_x\|_2\le Cs_x/\lambda\). Put \(J=\log(2\lambda)\). Interpolation with its uniform bound gives

\[
\|V_x\|_{2J/(J-1)}
\le (Cs_x/\lambda)^{1-1/J}C^{1/J}
\le C s_x/\lambda
\]

because \(s_x\le CH\) is polynomial in \(\lambda\). Hölder with the elementary-face \(2J\)-moment bound then gives
\(\|V_xF_x\|_2\le C\sqrt J\,s_x/\lambda\). Real-part terms use the earlier fixed higher moments. Summing the weights yields

\[
\left|E\,B\,[Z_i\psi(Z)-v_m\partial_i\psi(Z)]\right|
\le C\|B\|_2(\|\psi\|_\infty+\|\nabla\psi\|_\infty)\,E_{m,R},
\tag{PW32.2}
\]

where

\[
E_{m,R}=m^2(m/R)^k+
\log^C(2\lambda)m^2R/\lambda .
\]

This is an \(L^2\) estimate on the actual finite-cutoff Wilson law. It uses no independent fields and no conditional typical-environment assertion. It also avoids the second Ward step, where two growing transport factors would require a stronger moment estimate not supplied by W10.6.

## 3. From one packet to every coherent sum

For \(p(z)=1/4+e^{-|z|^2}/2\), the Gaussian Ornstein-Uhlenbeck Stein solution has bounded first and second derivatives. Apply PW32.2 to its gradient times \(B\), subtract the stationary mean, and take the supremum over centered future multipliers with \(\|B\|_2\le1\). Markov duality gives

\[
\|\mathcal R^t f_x\|\le CE_{m,R}
\]

uniformly in \(x\). Hence

\[
\left\|\mathcal R^t\sum_xa_xf_x\right\|^2
\le N^3 C E_{m,R}^2\sum_x|a_x|^2
\]

by Cauchy. J31.2 gives
\(\|\sum_xa_xf_x\|^2\ge c\sum_x|a_x|^2\), proving PW32.1. The low-energy statement follows from
\(\mathcal R^{2t}\ge e^{-2}\) on that spectral band.

In simultaneous-tensor language, PW32.1 bounds the largest generalized eigenvalue of the pair \((G_0,G_t)\), where \(G_0=(\langle f_x,f_y\rangle)\) and \(G_t=(\langle\mathcal R^tf_x,\mathcal R^tf_y\rangle)\). A single propagated Gram tensor still loses this eigenvalue under unrestricted local equivalence.

## 4. Limits and check

The estimate loses the full factor \(N^3\). It therefore gives contraction only on a polynomial-volume window and does not approach the exponential physical boxes suggested by asymptotic freedom. The sparse packet span has no proved density in the continuum physical Hilbert space. Vacuum uniqueness and nontrivial matching remain separate.

A same-provider fresh-context check found the first proposed high-moment proof unsupported because W10.6 gives only a second moment for the growing path word. The one-Ward interpolation above repairs that step and avoids every use of the unsupported fourth moment. The check confirmed the exponent arithmetic, Ornstein-Uhlenbeck duality, and the \(N^3\) Gram normalization. This is an exploratory same-lineage check and grants no independent standing.

The next exact estimate is a spatially summable covariance bound for the conditional Ward remainder coefficients in PW32.2. Individual \(L^2\) bounds do not imply it. Such a bound would replace the \(N^3\) loss by a uniform Fourier multiplier estimate and must be checked against the CP31 slow-field and swap controls.

The finite diagnostic checks the exponent arithmetic, the Gram \(N^3\) inequality on random positive contractions, the spectral projection factor, and controls that fail when the square or the volume factor is removed. It does not verify the cited Wilson moment and Ward inputs.
