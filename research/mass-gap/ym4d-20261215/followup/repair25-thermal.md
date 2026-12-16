# Addendum: finite-period decoded vertical density with no 1/V entropy remainder

R25 same-lineage complement to DR25.8 in repair25.md. For actual finite periods P>=10 with p_P=(1-P epsilon)/8-P delta>0 as in MS21.5, we remove the additive log(1/p_P)/V term in the upper bound on the thermal decoded-root **vertical syndrome** probability. This is an actual uniform interior β/fugacity bound even in the regimes where p_P's entropy term dominates the rare activity. It does not remove the extensive physical cost or handle the general EC24 length-K tail.

At fixed n,P,beta,eta and G, write Z(s)=Z_(s,eta)(P) and Z_B(s)=Tr B_(s,eta)^P, treating spatial fugacity s as any nonnegative real. For s>1 this simply gives the bounded spatial multiplication weight s^|d_sb|; the time crossing is still the same PSD C_eta with eta<=1, so the actual B_s remains PSD. No four-axis reflection positivity is invoked at s>1. Both raw traces are positive finite polynomials in s by the actual bit/path expansions, and 0<=Z_B(s)-Z_B(0)<=Z(s)-Z(0) (G restricts the same positive extra path weights). From MS21.5, Z_B(0)/Z(0)>=p_P. For all s>=0,
    log[Z_B(s)/Z_B(0)]
        <= log[1+(Z(s)/Z(0)-1)/p_P]
        <= (1/p_P) log[Z(s)/Z(0)].                         (DR25.11)
The last follows from (1+x)^a>=1+ax for x>=0, a>=1. The important point is no additive constant from the baseline trace fraction.

As a positive polynomial, log Z_B(z) is convex in log z (second derivative is variance of the total spatial syndrome count at the finite-period actual G-conditioned law). For 0<z<=1 choose s=e z, including s>1 if needed. The derivative at z is bounded by the secant slope to s since log(s/z)=1, and thus by the LHS of DR25.11. If ez<=1 use DR25.3 directly. If ez>1, use the actual exact tilted partition ratio
    log[Z(ez)/Z(0)]
       = log[Z(1)/Z(0)] + log E_full,z=1 exp[log(ez) X],
where X is the total vertical syndrome count in the full actual P-period law. Since log(ez)<=1 and X>=0, the second term is bounded by DR25.7's moment at z=1. With z>1/e one has 1<=e² z² and e² v_L<=e³ z v_L, absorbing fixed constants. Thus in either case,
    Q_G,P(specified vertical edge bad)
       = (1/V) partial_(log z) log Z_B(z)
       <= (C/p_P) z² eta² b_L + (C/(P p_P))(e³ z v_L)^P.  (DR25.12)
We used actual full/decoded spatial translation and time invariance. At z=0 the probability is zero. At eta=0 the pure vertical winding term remains, as required by exact temporal conservation.

For n=exp(c beta+o(beta)), P=exp(d beta+o(beta)), c,d>0, p_P->1/8 and the pure-line term is superexponentially suppressed uniformly z,eta. DR25.9's lower bound holds too. This gives the same near-sharp exponential rate bracket [399/200,2] in the actual thermal decoded class for any fixed positive c,d,z,eta, even when 3c+d<=399/200. The stationary version still requires DR25.6--8 (one cannot use p_P at arbitrary P->infinity); its h_n/N leakage is superexponential on n's physical window. The corresponding mixed-component comparisons retain extensive Nu; neither signed thermal-minus-stationary cancellation nor continuum matching, vacuum uniqueness or physical mass gap follows. No fresh source reading; same distinct OpenAI arithmetic/Euclidean/adelic and Alpöge November/December source record and limitations as DR25. A sign-trivial gapless oscillator factor preserves all raw pressure ratios and syndrome laws. Independent full experiments pay separate reference normalizations, not obtained by taking the convex secant. The finite [diagnostic](repair25-thermal.py) checks positive trace polynomials with nontrivial restricted coefficients and the multiplicative log inequality. Same-lineage finite arithmetic only.
