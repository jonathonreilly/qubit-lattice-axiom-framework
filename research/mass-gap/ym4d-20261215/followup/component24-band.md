# Reflected block mark bounds for actual finite-fugacity slow states

16 December 2026 UTC, R24 lead, same-lineage working argument conditional on SR22.2, RL21.2 and EC24.1–8. The bounded real-fugacity continuation of EC24 now admits an operator norm comparison for **asymmetric local component collars**, not just spatial multiplication or symmetric one-crossing marks. This controls their off-diagonal matrix elements and their occurrence in arbitrary slow end-state path laws without any physical heat budget. Does not prove connected equality with the vacuum.

## CL24.1. Common reflected period

Use actual augmented Wilson transfer T=T_(z,eta), z in (0,1], eta in (0,1], n>=4, or separately the spatial-hard constant true-zero transfer at z=0 (RL21). Probability Haar and fixed bit-reference normalization as in EC24. Top r>0 simple at fixed cutoff and P=T/r in the normalized stationary Markov coordinates, positive compact PSD as in the inherited construction. Let A be a fixed connected Eulerian dual component containing a horizontal edge, |A|=m<K, with s vertical and q horizontal edges. The local exact logistic mark g_A of EC24.2 is in [0,1]. Choose a contiguous time segment of length l=l(K) crossings, allowing a buffer on each end, such that the entire event neighborhoods B(A), all primal faces and bits of the filling a_A, and their observations are internal to the open interval. Fix geometry independent of cutoff, require n>=4K+10 and periods large enough to embed. Use the genuine segment kernel H_A obtained by integrating the actual path weights with g_A inserted. With no insertion it is T^l, pointwise 0<=H_A(x,y)<=T^l(x,y). Here hidden link, bit and gauge averages are retained exactly as in the true transfer. H_A is Hilbert-Schmidt at fixed cutoff by domination; it is not asserted symmetric, PSD or positive in operator order. Its adjoint kernel represents the time-reflected segment and mark. Orientation mod 2 and real trace keep s,q,m unchanged under reflection. Buffers ensure that consecutively concatenated segments carry disjoint component neighborhoods and disjoint filling supports (including at the periodic seam).

Let p0=z^s eta^q; for the z=0 true-zero route take z^s=1 for s=0 (only such shapes are possible). For even m0 alternating segments on a common actual period 2j l, EC24.4 and SR22.2 yield

    Tr[(H_A H_A^*)^j]/Tr(T^(2j l))
      = E_period [prod_(2j reflected segments) g_{A_i}]
      = Pr_period(all A_i are components)
      <= [p0 v_(min(n,2j l))^m]^(2j).

All 2j shape occurrences refer to the same normalized Wilson experiment. EC24.4 uses a common exact bit orbit in that experiment, not independent samples; SR22.2 uses simultaneous prescribed marks on the union of 2j m distinct bad cubes. For the constant true-zero model use RL21.2 (q=m, s=0). Sufficiently large j periods include the required buffers. Taking (2j)-th roots at fixed n,beta,z,eta, trace roots of HH^* and T give

    ||H_A|| / r^l <= p0 v_n^m.                            (CL24.1)

This is a non-self-adjoint block insertion norm inequality with no assumption of a gap or finite physical heat. The same argument works for a product of finitely many separated shape collars in one segment, with the sum of costs and marked sizes in the exponent, provided their neighborhoods and fillings are disjoint. For arbitrary bounded shape marks one can instead use an upper envelope by actual simultaneous marked probabilities; the equality here is special to EC24.4. Compression by a coordinate decoder G at every slice preserves orbit identities but yields at best the norm bound relative to r_G of (r/r_G)^l p0 v_n^m via positive kernel domination. No uniform bound for that ratio on the decoded interior has been derived; the constant true-zero comparison is separate as in EC24.8.

## CL24.2. Actual path mark seen from any low-energy end-state

Let f be a unit vector of the actual stationary L2(pi), gauge and flat invariant when the restriction is used (full positive top psi). On a stationary l-step path let Y=X_l and X=X_0. The exact density gives

    E[conj(f(X)) f(Y) g_A] = <f, H_A/r^l f>_pi,

where H_A/r^l on the RHS denotes its Doob-conjugate kernel. Thus for any two unit vectors (not only distinct spectral eigenstates) the insertion is bounded by p0 v_n^m. For a unit f set e=<f,(I-P)f>. Define I=E[|f(X)|^2 g_A], and b=min(1,z^s eta^q exp(2 beta |a_A|)) (uniform bound on g_A). Since g_A^2<=b g_A, Cauchy-Schwarz and PSD spectral calculus give

    I <= p0 v_n^m + sqrt( 2 l e b I ),
    I <= 2 p0 v_n^m + 2 l e b.                            (CL24.2)

Indeed E|f(X)-f(Y)|²=2<f,(I-P^l)f><=2l e. Apply sqrt(ab)<= (a+b)/2 with a=I,b=2 l e b (the second b is the displayed mark bound). The estimate holds identically for the occurrence indicator by replacing H_A with the component-event kernel (same reflected trace ratio); for the indicator use b=1. It applies uniformly to every low spectral band f in [rho,1], e<=1-rho. Both equations are true own-normalizer bounds, not moment estimates under a Haar eigenstate surrogate. They do not imply the low-vector insertion has the same diagonal value as the vacuum, and the volume times absolute bound can be huge at the physical scale.

The factor b in the logistic error preserves eta^q integrability near eta=0 but can cost exp(2 beta |a_A|). For z,eta bounded positive and fixed K, at lattice slow energy O(exp(-d beta)) this is an actual uniform low-state rarity of the full finite-time defect observation beyond the one-crossing version CP24.1. The stationary end-state tilt is a genuine probability on complete path segments by unit f; it does not make the hidden path samples independent. Independent whole-period replications pay multiplicative likelihood costs as in TC23, SS24, EC24; no claim of cheap sampling follows. AB24.8 two-state control with unequal rare mark probabilities already falsifies equality of low-band diagonals from rarity alone; adding independent massless neutral long waves preserves every marked comparison and can close the physical edge at large cutoff. Need volume-summed *connected* response of each component (actual thermal vs Perron, or low state vs ground), not a larger absolute bound. No construction, unique continuum vacuum, physical spectral gap or general group result.

Source scope: EC24/SR22/RL21, exact repeated common period used in VT23; fresh lead readings on OpenAI/math pin d8a83e95f2784780115951f4e26343f0de305676 Euclidean intro 12–118, arithmetic main 432–520, adelic main 368–459, simultaneous main 781–864, Dedekind main 5813–5876, from primary GitHub connector. Compatible joint placements and finite-prime comparison there depend on arithmetic inputs, not supplied here; reflected-block construction is direct Markov/transfer algebra. Separately original Alpöge remark.pdf p.1 and source/verification index of December collaborative release; further exact original p.3/p.4 and mirror module readings in L24, source caveats there. No imported arithmetic theorem. [Diagnostic](component24-band.py) tests positive non-symmetric marked blocks, trace-root normalization, the exact endpoint-end-state Cauchy bound and massless rare-mark distinction. Same-lineage finite check only.
