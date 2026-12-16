# Additional spatial shell for the actual fixed face-syndrome virtual block

R24, 16 December 2026 UTC, same-lineage working derivation using SR22.1, VT23.1--7, RP22.1 global tangents and TS24 local transport. Gives a new higher rate for the common-period virtual excursion tail and removes the ell>=2 restriction in TS24.7's normalized nonlinear collar sample-cost obstruction. Neither bound compares a thermal insertion with its ground-state insertion.

## SS24.1. Exact-syndrome exterior cube geometry

In the VT23.1 D_mu,f block, each spatial slice has syndrome d_s f, exactly the two spatial cubes A on opposite sides of central f. All other spatial cubes have even sign parity, not merely an unrestricted syndrome event. Take n>=10 to avoid periodic aliases. In integer coordinates with f in xy plane at z=0, the two cube bases are (0,0,-1), (0,0,0). Their boundary union consists of eleven faces: central, two parallel cap faces, eight side faces. Across each of the ten noncentral faces continue its cube outward in the same 3-dimensional spatial lattice, obtaining ten distinct exterior cubes B. Each meets the boundary union in exactly its original noncentral face. The fifty other face slots contain 42 faces of incidence one and four of incidence two: each of the latter separates the two z-adjacent outward continuations across the same side direction. In particular a cap continuation has all five other faces of incidence one; a side continuation has four of incidence one, one of incidence two. Total shell consists of 57 distinct faces, including the original eleven; verify exact enumeration in tube24-shell.py. This spatial shell is disjoint between different time slices. Its parity premise is automatic for the precise D_mu,f syndrome independently of magnetic class.

For each continuation cube all signed faces have ordered transported product identity (even parity). Write sqrt(h(t)) for the chordal distance to identity divided by sqrt(2), with angle t∈[0,pi], h(t)=1-cos t. The signed cube triangle inequality bounds sqrt(h(t)) of its original face by the sum of its other five sqrt(h)'s, **even for t>pi/2**, because the cube is even. Split exterior face actions according to occupancy among continuation cubes. Weighted Cauchy bounds the allocation to each cap continuation from below by h(t)/5, and to each side by h(t)/6. Thus each bad cube A has effective weights w=(6/5,7/6,7/6,7/6,7/6) on its five exclusive noncentral faces, plus the central counted once for the union. On each bad cube these five signed angles sum to at least s=pi-theta for the signed central angle theta, by the angular cube triangle inequality. There is no assumption on the signs of traces in the even cubes. It would be wrong to use the exterior chordal bound on an arbitrary odd neighbor with t near pi: take its one signed face -I, all others I; this is the parity control.

## SS24.2. Exact improved rate

Use RP22.1's tangent h(t)>=b t-Phi(b), Phi(b)<=b²/2+b⁴/12 for 0<=b<=.7, valid globally t∈[0,pi]. Recall the proof: the tangent at arcsin b is a global lower support for arcsin b<=pi/4 by convexity up to pi/2 and endpoint h(pi) comparison (the difference is concave on [pi/2,pi]); the integral of arcsin derivative correction bounds Phi by the stated quartic polynomial. Let

    K=sum 1/w_i=179/42,
    J=sum 1/w_i^3=229499/74088,
    b_i=s/(K w_i) <= pi/(K*(7/6)) < .7.

Applying the tangent to each of five angles on each of the two bad cubes gives lower weight cost s²/K-J s⁴/(6K⁴). Add central h(theta)=1+cos s and Taylor lower bound cos(s)>=1-s²/2+s⁴/24-s⁶/720 for s∈[0,pi]. With x=s²∈[0,10] this proves

    E_shell >= F(x)=2-A x+B x²-x³/720,
    A=95/358, B=988069849/24639016344.

Let x0=17/4. Exact polynomial Taylor identity gives
F(x)=F(x0)+F'(x0)(x-x0)+[B-x0/240-(x-x0)/720](x-x0)^2.
On [0,10] the square coefficient is >=B-x0/240-(10-x0)/720>0. Rational substitution F(x0)=70483855639927/47306911380480 and F'(x0)=318113077/1314080871680 yields
F(x)>=F(x0)-6|F'(x0)|=14083028643059/9461382276096>37/25.
Therefore the whole 57-face signed spatial shell at any slice with this exact syndrome costs

    E_shell >= rho = 37/25.                                (SS24.1)

No uniform >2 cost is claimed (the identity field with a single negative bit costs exactly 2 spatially); the compact upper trial TS24.2 gives the other strict rate limit <2 for long enough tubes. This lower bound concerns the precisely fixed adjacent-pair syndrome, not all other spatial syndromes containing the pair. The existing VT23 geometric lower 8/7 bound for arbitrary pair inclusion remains valid and is not replaced on that larger event.

Under the actual spatial-soft z=1, hard mixed temporal model used in VT23.4, the trace sum of all D_mu,f^P is contained in paths of this exact fixed syndrome on every spatial slice; retaining even exterior parity is automatic. Apply SR22.1 with all 57P shell faces and no cube fugacity marks. This gives

    sum_mu Tr D_mu,f^P /Z_(1,0)(P) <= v_shell,L^P,
    v_shell,L = C beta^(171/4+513/(2L)) exp[-(37/25)beta],
    L=min(n,P).                                            (SS24.2)

The p_u lower fraction and r_G lower bound VT23.5 stay unchanged. In VT23.6 substitute q_T=z² v_shell,L p_u^(-1/u), q_infty=z² v_shell,n/(1-2delta). The proof takes the same common-period trace Hölder and the fixed-cutoff true spectral-root limit, no independent time slices. Consequently VT23.7's tail after length M is o(1) on n=exp(c beta+o(beta)), u=exp(d beta+o(beta)) whenever (M+1)*(37/25)>3c+d (M integer fixed, c,d>0, z<=1); e.g. physical aspect d=c and hypothetical c near 2.7 needs M>=7 instead of M>=9. This is only the single-face virtual tail, not all higher-order fugacity coefficients or uniform finite-eta continuation. Earlier both-nonzero-syndrome/wrong-class error bounds are unchanged.

## SS24.3. The integrated nonlinear collar cost also holds at length one

By SS24.2 and TS24.3's RC23 replacement the actual normalized E C_ell now has upper exponential rate exp[-(37/25-o(1))beta ell] for each fixed ell>=1, in both actual compressed thermal and stationary path laws. At ell>=2 use TS24.6 to obtain log(E C_ell²/(E C_ell)^2) >= (19/25-o(1))beta ell.

For ell=1 modify the TS24.3 trial to cos t=4/5, with its one selected link optimized as before and no active temporal neighbors (r=0). The base energy including its two temporal ends is h(4t)+20h(t). For k=5, a=exp(-3it), S=k+a, S'=k-a and p=5cos(t)+cos(4t),

    E_base + B + p = 9,
    |S|²=562/25, |S'|²=738/25.

Use |S|<19/4 and |S'|>543/100 (verify by squares). The ordinary-energy optimized transport estimate and the conditional partition ratio square give total exponential cost <=9+19/4-2(543/100)=289/100. TS24.2's good-patch probability and logarithmic Z prefactor remain negligible on beta scale at fixed ell, so E C_1²>=exp[-(289/100+o(1))beta] under each true normalized law. Consequently for **every fixed tube length** ell>=1 the actual independent-sample relative cost of the exact alternating-link integrated collar satisfies

    log(E C_ell²/(E C_ell)^2) >=
        (7/100-o(1))beta       ell=1,
        (19/25-o(1))beta ell   ell>=2.                      (SS24.3)

This is also a D_2 lower bound for actual tilted path law vs its background. Sampling cost is exactly as TS24.7: k independent full-period samples divide relative variance by k, not independent repeated observables on one path. SS24.3 is a bound on each *diagonal* relative second moment, not on the variance of a cleverly correlated subtraction of thermal and stationary observables or on deterministic integrations. The same primary source and massless-control scope as TS24 applies. The decisive open input stays a bound on thermal-minus-Perron nonlinear collar means with true normalizations, or an alternative interacting dynamical estimate; no gap, matching or general compact group claim. Finite diagnostics not formal or independent proof verification.
