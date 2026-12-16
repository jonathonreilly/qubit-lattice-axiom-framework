# Amplitude-weighted phase labels and the exact state-preparation price (TW24)

R24, 16 December 2026 UTC, OpenAI GPT-6.2, same-lineage extension of [TP24](tensor24.md). A bounded phase readout on the original stationary probability can lose arbitrarily rare large-amplitude slow states. Instead weight the two-endpoint law by the actual amplitude once, keeping its own normalization. This removes the B4 assumption from the **weighted** phase signal, but requires explicit state preparation. No continuum or spectral-gap proof.

Let f be any TP24 unit gauge-neutral translation-character vector of order q in the actual stationary L2(pi), d=1-<f,R^u f>, integer u>=1. Define r(x)=|f(x)|, the amplitude and f_k=L_k(f) as in TP24.1. The modulus inequality ||z|-|w||<=|z-w| and actual common-lag Dirichlet imply

    C=<r,R^u r> >=1-d,     0<C<=1.

Strict positivity of the actual pair kernel and ||r||_2=1 give strict positive C even at d=1. Define the **normalized weighted law**

    Jtilde(dx,dy)= r(x) r(y) J_u(dx,dy)/C.

It is invariant by simultaneous translations. Its marginal phase bins are uniform even conditional on invariant data in the weighted pair experiment, because r(x) and r(y) are invariant. Zero-amplitude endpoints have zero probability under Jtilde. For every nonzero k,

    E_Jtilde exp(i k(arg f(Y)-arg f(X))) = <f_k,R^u f_k>/C
                      >= (1-k^2 d)_+ .                  (TW24.1)

Equality on the first line uses the actual L2 phase lift and true normalization, not a new transfer with guessed top. PSD makes the RHS before the lower bound nonnegative, C<=1. In particular for fixed k and d->0 it tends to one; finite-lattice phase ties use half-open q bins as TP24.3. Rounding the two arguments to bin endpoints changes this expectation by at most 4 pi |k|/q. If independent fair noise replaces the phase label with probability 1-p (p in (0,1/2]), the Fourier pair signal is p² times the rounded phase correlation. Thus fixed p, d->0, q->infty gives a bounded *weighted* phase signal independent of E|f|^4. The physical Gram is precisely that of the unrounded f_k multiplied by 1/C; this weighting is not the original OS covariance of bounded plain phase labels.

For comparisons with another normalized stationary Wilson law invariant under the same translation, use the common same-slice f and separately its own norm and corresponding C (if finite and positive). The same optional fair noise gives Jtilde label pair distribution (1-p²)U+p² L with uniform marginals. Hence TP24.5 yields D2<=log[1+4p^4(q-1)/(1-p²)] in both directions. This does not transfer slow signal at the target or give a cheap simulation of the amplitude-weighted fields. For unweighted finite Wilson periods one may similarly define amplitude-weighted pairs using their own one-slice marginal and true finite-period pair kernel; no uniform stationary approximation is inferred. Only the stationary TP24 Dirichlet bound gives TW24.1.

## Exact sampling price

There is an elementary positive rejection sampler **given** an independent stationary amplitude-tilted slice sampler for pi_f(dx)=r(x)^2 pi(dx), normalized by ||f||_2=1, and actual forward R^u sampling. Draw X from pi_f then Y given X from R^u; swap X,Y with independent fair probability. By reversibility this gives proposal

    S(dx,dy) = (r(x)^2+r(y)^2) J_u(dx,dy)/2.

Accept a pair with probability 2 r(x)r(y)/(r(x)^2+r(y)^2), zero if denominator zero. It lies in [0,1] by the arithmetic-geometric mean; mean acceptance is C. The accepted normalized law is exactly Jtilde. Thus near-unit slow f needs expected 1/C<=1/(1-d) proposals (if d<1), each proposal already paying one prepared stationary tilted slice and a true lag of u steps. To produce k independent weighted pair records use independent such complete proposals and fresh optional label noise; no time-lag or orbit relabeling is treated as an independent experiment.

The load-bearing cost is the prepared law pi_f. With ordinary independent pi samples and the exact importance weight r² it has relative normalization-estimator variance (E_pi|f|^4-1)/k; if the fourth moment diverges the variance is infinite. At finite beta,n Wilson eigenfunctions are bounded, but no uniform bound is known. Moreover importance projection to this state keeps the amplitude's cost by design; the cheap q-label comparison applies only **after** this preparation. The rare-sector control of TP24.4 with pi(rare)=rho and r=rho^(-1/2) on rare states, zero otherwise, has E r^4=rho^(-1), so raw iid preparation costs order rho^(-1) for fixed relative RMS accuracy. In that control d=1-lambda^u, C is actually 1-(1-rho)(1-lambda^u), and weighted phase correlation lambda^u/C tends to one for slow modes even as rho->0. Thus this variant removes the signal loss, not the preparation cost; it cannot be advertised as a polynomial cost without a separate state-preparation estimate.

A massless complex Gaussian oscillator mode of TP24.4 has E|f|^4=2 and can be prepared by ordinary amplitude weighting with finite variance; it passes these phase-lift and cost bounds. A zero-momentum slow two-sector chain has no high-order character despite cheap preparation. Neither implies a Yang–Mills gap. The actual unresolved tasks are the independent true heat upper budget, control of translation-trivial collective slow states (IH24), and a physically matched nontrivial continuum construction and unique vacuum; general compact simple groups remain separate.

Source scope: same targeted OpenAI/Alpöge distinct readings as TP24. The common weighted label with explicit state preparation and rejection normalization is elementary; no arithmetic or automorphic result transferred. [Finite check](phase24-weighted.py) tests exact weighted pair, spectral response, rejection acceptance and rare state-prep price; no independent/formal proof verification.
